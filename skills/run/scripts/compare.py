"""Compare the current Git working tree with the installed Agent Workflow plugin."""
import argparse
import json
import re
import subprocess
from http.client import HTTPException
from pathlib import Path
from urllib.request import urlopen

ROOT_FILES = ("AGENTS.md", "CLAUDE.md")
GUIDES = "agent-workflow"
OLD_GUIDES = "agents-workflow"
PACKAGE = Path(__file__).resolve().parents[3]
UPSTREAM = "https://raw.githubusercontent.com/muratacundev/agent-workflow/main"
LINK = re.compile(r"\]\(([^()\s]+)\)")


def read(path):
    return path.read_text(encoding="utf-8-sig").rstrip("\n")


def manifest_version(data):
    manifest = json.loads(data)
    if not isinstance(manifest, dict) or manifest.get("name") != "agent-workflow":
        raise ValueError("Unexpected plugin.")
    version = manifest.get("version")
    if not isinstance(version, str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Expected a stable major.minor.patch version.")
    if any(str(int(part)) != part for part in version.split(".")):
        raise ValueError("Version numbers cannot have leading zeros.")
    return version


def installed_version():
    manifests = [".codex-plugin/plugin.json", ".claude-plugin/plugin.json"]
    versions = {
        path: manifest_version(read(PACKAGE / path))
        for path in manifests if (PACKAGE / path).is_file()
    }
    if len(set(versions.values())) != 1:
        raise ValueError("Missing or inconsistent plugin versions.")
    return next(iter(versions.items()))


def check_version(path, installed):
    # Only this explicit mode contacts GitHub. Never send project or installation data.
    print(f"Installed: {installed}")
    try:
        with urlopen(f"{UPSTREAM}/{path}", timeout=5) as response:
            published = manifest_version(response.read(65536))
    except (OSError, HTTPException, ValueError, RecursionError):
        raise SystemExit("Published version unknown. Continue with the installed plugin.") from None
    print(f"Published: {published}")
    current = tuple(map(int, installed.split(".")))
    latest = tuple(map(int, published.split(".")))
    if latest > current:
        print("Plugin update available.")
    elif latest < current:
        print("Installed version is newer. Do not downgrade.")
    else:
        print("Plugin versions match.")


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
        normalized = value.replace(OLD_GUIDES + "/", GUIDES + "/")
        label = "path only" if normalized == expected else "review content"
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--reference", type=Path, help="optional package root for a read-only audit")
    mode.add_argument("--check-version", action="store_true", help="check the published plugin version on GitHub only")
    mode.add_argument("--expect-version", help="require this installed version for a local comparison")
    args = parser.parse_args()
    if args.check_version or args.expect_version is not None:
        try:
            path, version = installed_version()
        except (OSError, ValueError, RecursionError):
            parser.error("Cannot verify installed Agent Workflow version. Check the plugin manifests.")
        if args.check_version:
            check_version(path, version)
            return
        if version != args.expect_version:
            parser.error(f"Expected Agent Workflow {args.expect_version}, found {version}. Recheck the proposed changes.")
        print(f"Installed: {version}")
    project = current_project()
    if project.name.casefold().endswith("-internal"):
        parser.error("Run the check from the main project, outside its private notes.")
    root = (args.reference or PACKAGE).resolve()
    reference = root / "templates/project"
    # Explicit audits can compare against older releases with root-level guides.
    if args.reference and not reference.is_dir() and (root / GUIDES).is_dir():
        reference = root
    if (
        project.name.casefold() == GUIDES
        or project == PACKAGE
        or project == root
        or project == reference
        or (
            (project / "templates/project/AGENTS.md").is_file()
            and any((project / "skills" / skill / "scripts/compare.py").is_file() for skill in ("run", "check"))
        )
    ):
        print("This is the reference repository. Run the check from the project you want to review.")
        return
    if (
        root.name.casefold().endswith("-internal")
        or not reference.resolve().is_relative_to(root)
        or not all((reference / name).is_file() for name in ROOT_FILES)
    ):
        parser.error("Agent Workflow templates unavailable. Check the selected package.")
    print(f"Reference: {reference}")
    source = inspect(reference)
    if not source.get("AGENTS.md") or source.get("CLAUDE.md") != "@AGENTS.md":
        parser.error("Incomplete reference. Check the workflow layout before comparing.")
    compare(source, project)


if __name__ == "__main__":
    main()
