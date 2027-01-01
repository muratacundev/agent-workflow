"""Install missing workflow files or inspect and migrate approved private memory."""
import argparse
import os
import subprocess
from pathlib import Path


# <package>/skills/check/scripts/install.py
SOURCE = Path(__file__).resolve().parents[3]
MAIN_TEMPLATE = SOURCE / "templates/project"
PRIVATE_TEMPLATE = SOURCE / "templates/project-internal"
PROJECT_FILES = ("AGENTS.md", "CLAUDE.md")
MEMORY = "PROJECT_MEMORY.md"
LEGACY = "PROJECT_DECISIONS.md"
NOTES = ("AGENTS.md", "HANDOFF.md", MEMORY)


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


def memory_state(root):
    # Check only the two known names. Never follow a link outside the private root.
    for name in (LEGACY, MEMORY):
        path = root / name
        if path.is_symlink() or path.resolve() != path or (path.exists() and not path.is_file()):
            raise SystemExit(f"Unsafe private record: {name}")
    if (root / LEGACY).is_file():
        if (root / MEMORY).is_file():
            raise SystemExit("Both private records exist. Preserve both and reconcile before proceeding.")
        return LEGACY
    return MEMORY if (root / MEMORY).is_file() else None


def check_memory_destination(root):
    # A missing working file may be a pending deletion or a Git conflict.
    git = ["git", "--no-optional-locks", "-C", str(root)]
    pending = subprocess.check_output(
        [*git, "status", "--porcelain=v1", "--no-renames", "--", LEGACY, MEMORY],
    )
    for entry in pending.splitlines():
        if b"U" in entry[:2] or entry[:2] in (b"AA", b"DD") or b"D" in entry[:2]:
            raise SystemExit("Review pending deletions or merge conflicts before writing memory.")
    ignored = subprocess.run([*git, "check-ignore", "-q", "--", MEMORY])
    if ignored.returncode != 1:
        raise SystemExit("Cannot verify that Git can track the new private memory file.")


def migrate_memory(root, state):
    if state == MEMORY:
        print(f"Preserved {MEMORY}. Verify the layout and links.")
        return
    if state != LEGACY:
        raise SystemExit("No decision file found. Check private history before creating memory.")

    check_memory_destination(root)
    # Move the original file without parsing, translating or rewriting any of its bytes.
    source, target = root / LEGACY, root / MEMORY
    original = source.read_bytes()
    if os.name == "nt":
        # Windows rename refuses an existing destination. POSIX rename replaces it.
        source.rename(target)
    else:
        os.link(source, target, follow_symlinks=False)
        if not source.samefile(target) or target.read_bytes() != original:
            raise SystemExit("Private record changed. Keep both paths and review.")
        source.unlink()
    if target.read_bytes() != original:
        raise SystemExit("Memory changed during migration. Stop and review private history.")
    print(f"Verified exact transfer to {MEMORY}. Reconcile headings and update links.")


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
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--private", nargs=2, metavar=("CHAT_LANGUAGE", "PROJECT_LANGUAGE"),
        help="create private notes in the already verified sibling Git root",
    )
    mode.add_argument(
        "--check-memory", action="store_true",
        help="inspect only private record names in the authorized sibling",
    )
    mode.add_argument(
        "--migrate-memory", action="store_true",
        help="rename the private decision file after migration approval",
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
    if args.private or args.check_memory or args.migrate_memory:
        sibling = project.with_name(project.name + "-internal")
        require_root(sibling)
        state = memory_state(sibling)
        if args.check_memory:
            print(f"Private record: {state or 'missing'}")
            return
        if args.migrate_memory:
            migrate_memory(sibling, state)
            return
        if state == LEGACY:
            parser.error("Existing decisions found. Obtain migration approval before creating memory.")
        if state is None:
            check_memory_destination(sibling)
        create_missing(sibling, private_files(project, *args.private))
    else:
        create_missing(project, project_files())


if __name__ == "__main__":
    main()
