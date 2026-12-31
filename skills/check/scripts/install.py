"""Create missing Agent Workflow files in a prepared project or its private sibling."""
import argparse
import subprocess
from pathlib import Path


# <package>/skills/check/scripts/install.py
SOURCE = Path(__file__).resolve().parents[3]
MAIN_TEMPLATE = SOURCE / "templates/project"
PRIVATE_TEMPLATE = SOURCE / "templates/project-internal"
PROJECT_FILES = ("AGENTS.md", "CLAUDE.md")
NOTES = ("AGENTS.md", "HANDOFF.md", "PROJECT_DECISIONS.md")


def require_root(path):
    if not path.is_dir() or path.resolve() != path:
        raise SystemExit(f"Expected a separate project directory: {path.name}")
    try:
        top = subprocess.check_output(
            ["git", "--no-optional-locks", "-C", str(path), "rev-parse", "--show-toplevel"],
            stderr=subprocess.DEVNULL,
        )
    except (FileNotFoundError, subprocess.CalledProcessError):
        raise SystemExit(f"Prepare the Git root for {path.name} first.") from None
    if Path(top.decode("utf-8").rstrip("\r\n")).resolve() != path:
        raise SystemExit(f"{path.name} must be its own Git root.")


def project_files():
    return {name: (MAIN_TEMPLATE / name).read_bytes() for name in PROJECT_FILES}


def private_files(project, chat, language):
    for value in (chat, language):
        if len(value.splitlines()) != 1 or value != value.strip():
            raise SystemExit("Provide two nonempty, single-line language names.")
    files = {}
    for name in NOTES:
        template = PRIVATE_TEMPLATE / name
        body = template.read_text(encoding="utf-8").replace("{{PROJECT}}", project.name)
        if name == "HANDOFF.md":
            body = body.replace("conversation_language =\n", f"conversation_language = {chat}\n")
            body = body.replace("project_language =\n", f"project_language = {language}\n")
        files[name] = body.encode("utf-8")
    return files


def create_missing(root, files):
    # Check every path before creating files so a collision leaves no partial setup.
    missing = []
    for name in files:
        path = root / name
        for parent in path.parents:
            if parent == root:
                break
            if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
                raise SystemExit(f"Review conflicting directory: {parent.relative_to(root)}")
        if path.is_symlink() or path.resolve() != path or (path.exists() and not path.is_file()):
            raise SystemExit(f"Review unsafe or conflicting destination: {name}")
        if path.is_file():
            print(f"Preserved {name}")
        else:
            missing.append(name)
    for name in missing:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as stream:
            stream.write(files[name])
        print(f"Created {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--private", nargs=2, metavar=("CHAT_LANGUAGE", "PROJECT_LANGUAGE"),
        help="create private notes in the already verified sibling Git root",
    )
    args = parser.parse_args()
    project = Path.cwd().resolve()
    if (
        project.name.casefold() == "agent-workflow"
        or project.name.casefold().endswith("-internal")
        or (
            (project / "templates/project/AGENTS.md").is_file()
            and (project / "skills/check/scripts/compare.py").is_file()
        )
        or project.is_relative_to(SOURCE)
        or SOURCE.is_relative_to(project)
    ):
        parser.error("Run setup from the intended main project, outside the workflow source.")
    require_root(project)
    if args.private:
        sibling = project.with_name(project.name + "-internal")
        require_root(sibling)
        create_missing(sibling, private_files(project, *args.private))
    else:
        create_missing(project, project_files())


if __name__ == "__main__":
    main()
