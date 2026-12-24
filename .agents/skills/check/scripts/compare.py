"""Compare the current Git working tree with the local agent-workflow reference."""
import argparse
import re
import subprocess
from pathlib import Path

ROOT_FILES = ("AGENTS.md", "CLAUDE.md")
GUIDES = "agent-workflow"
OLD_GUIDES = "agents-workflow"
MARKER = re.compile(r"<!--\s*[\w.-]+:starter-readme\s*-->")
LINK = re.compile(r"\]\(([^()\s]+)\)")


def read(path):
    return path.read_text(encoding="utf-8-sig").rstrip("\n")


def inventory(root):
    files = {name: root / name for name in ROOT_FILES if (root / name).is_file()}
    for name in (GUIDES, OLD_GUIDES):
        folder = root / name
        if folder.is_dir():
            for path in folder.rglob("*"):
                if path.is_file() and path.suffix in (".md", ".template"):
                    files[path.relative_to(root).as_posix()] = path
    return files


def check_links(root, path, body):
    for n, line in enumerate(body.splitlines(), 1):
        for target in LINK.findall(line):
            local = re.split("[?#]", target)[0]
            if not local or ":" in local or local.startswith(("/", "\\")):
                continue
            dest = (path.parent / local).resolve()
            if not dest.is_relative_to(root):
                print(f"  review external path at {path.relative_to(root)}:{n}")
            elif not dest.exists():
                print(f"  broken local path at {path.relative_to(root)}:{n}")


def inspect(root):
    contents = {}
    for name, path in sorted(inventory(root).items()):
        if not path.resolve().is_relative_to(root):
            print(f"  skipped link outside root: {name}")
            continue
        try:
            contents[name] = read(path)
        except (OSError, UnicodeError):
            print(f"  unreadable: {name}")
            continue
        check_links(root, path, contents[name])
    readme = root / "README.md"
    if readme.is_file() and readme.resolve().is_relative_to(root):
        with readme.open(encoding="utf-8-sig") as stream:
            found = MARKER.fullmatch(stream.readline().rstrip("\n"))
            print("  README first line:", found[0] if found else "no starter marker")
    else:
        print("  README unavailable")
    return contents


def compare(source, project):
    print(f"\nProject: {project.name}")
    actual = inspect(project)
    missing, same = [], 0
    for name, expected in source.items():
        alternate = name.replace(GUIDES + "/", OLD_GUIDES + "/", 1)
        key = name if name in actual else alternate
        if key not in actual:
            missing.append(name)
            continue
        value = actual.pop(key)
        if value == expected and key == name:
            same += 1
            continue
        normalized = value.replace(OLD_GUIDES + "/", GUIDES + "/").replace(
            "my-agents-workflow:starter-readme", "agent-workflow:starter-readme"
        )
        label = "path/marker only" if normalized == expected else "review content"
        print(f"  {label}: {key}")
    print(f"  matching files: {same}/{len(source)}")
    if missing:
        print("  missing files:", ", ".join(missing))
    for name in sorted(actual):
        print(f"  extra file: {name}")


def current_project():
    try:
        root = subprocess.check_output(
            ["git", "--no-optional-locks", "rev-parse", "--show-toplevel"],
            stderr=subprocess.DEVNULL,
        )
    except FileNotFoundError:
        raise SystemExit("Git is required to locate the current repository.") from None
    except subprocess.CalledProcessError:
        raise SystemExit("Run the check inside a Git working tree.") from None
    return Path(root.decode("utf-8").rstrip("\r\n")).resolve()


def default_reference(project):
    sibling = project.parent / GUIDES
    if sibling.is_dir():
        return sibling
    # Installed plugins live in versioned directories. Find the root that
    # owns this skill, without treating the surrounding cache as a checkout.
    for parent in Path(__file__).resolve().parents:
        if parent.name == ".agents":
            root = parent.parent
            if root.name.casefold() == GUIDES or (parent / "plugins/marketplace.json").is_file():
                return root
            break
    return sibling


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, help="path to the agent-workflow checkout")
    args = parser.parse_args()
    project = current_project()
    if project.name.casefold().endswith("-internal"):
        parser.error("Run the check from the main project, outside its private notes.")
    root = (args.reference or default_reference(project)).resolve()
    if project.name.casefold() == GUIDES or project == root:
        print("This is the reference repository. Run the check from the project you want to review.")
        return
    if (
        root.name.casefold().endswith("-internal")
        or not (root / "AGENTS.md").is_file()
        or not (root / GUIDES).is_dir()
    ):
        parser.error("Reference unavailable. Pass --reference with the agent-workflow root.")
    print(f"Reference: {root}")
    source = inspect(root)
    if not source.get("AGENTS.md") or not any(k.startswith(GUIDES + "/") for k in source):
        parser.error("Incomplete reference. Check the workflow layout before comparing.")
    compare(source, project)


if __name__ == "__main__":
    main()
