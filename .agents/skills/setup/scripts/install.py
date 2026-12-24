"""Create missing Agent Workflow files in a prepared project or its private sibling."""
import argparse
import subprocess
from pathlib import Path


# <source>/.agents/skills/setup/scripts/install.py
SOURCE = Path(__file__).resolve().parents[4]
GUIDES = ("setup.md", "decisions.md", "push.md", "project-rules.md")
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


def starter_files():
    names = ["AGENTS.md", "CLAUDE.md", "README.md"]
    names.extend(f"agent-workflow/{name}" for name in GUIDES)
    names.extend(f"agent-workflow/templates/{name}.template" for name in NOTES)
    return {name: (SOURCE / name).read_bytes() for name in names}


def private_files(project, chat, language):
    for value in (chat, language):
        if len(value.splitlines()) != 1 or value != value.strip():
            raise SystemExit("Provide two nonempty, single-line language names.")
    files = {}
    for name in NOTES:
        template = SOURCE / "agent-workflow/templates" / f"{name}.template"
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
        create_missing(project, starter_files())


if __name__ == "__main__":
    main()
