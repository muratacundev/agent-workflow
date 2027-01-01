"""Install missing workflow files or inspect and migrate approved private memory."""
import argparse
import re
import subprocess
import tempfile
from pathlib import Path


# <package>/skills/run/scripts/install.py
SOURCE = Path(__file__).resolve().parents[3]
MAIN_TEMPLATE = SOURCE / "templates/project"
PRIVATE_TEMPLATE = SOURCE / "templates/project-internal"
PROJECT_FILES = ("AGENTS.md", "CLAUDE.md")
CONFIG = "agent-workflow-settings.md"
MEMORY = "project-memory"
HANDOFF = f"{MEMORY}/handoff.md"
OVERVIEW = f"{MEMORY}/overview.md"
LEGACY = ("HANDOFF.md", "PROJECT_MEMORY.md", "PROJECT_DECISIONS.md")
TOPICS = {
    "architecture": f"{MEMORY}/architecture.md",
    "project architecture": f"{MEMORY}/architecture.md",
    "planned work": f"{MEMORY}/planned-work.md",
    "known issues, risks and technical debt": f"{MEMORY}/known-issues.md",
    "product decisions": f"{MEMORY}/product-decisions.md",
    "current decisions": f"{MEMORY}/product-decisions.md",
    "technical decisions": f"{MEMORY}/technical-decisions.md",
    "preferences and conventions": f"{MEMORY}/preferences.md",
    "knowledge and lessons learned": f"{MEMORY}/lessons-learned.md",
    "known issues and limitations": f"{MEMORY}/known-issues.md",
    "future ideas": f"{MEMORY}/future-ideas.md",
    "open questions": f"{MEMORY}/open-questions.md",
}
MEMORY_FILES = (HANDOFF, OVERVIEW, *dict.fromkeys(TOPICS.values()))
NOTES = ("AGENTS.md", CONFIG, *MEMORY_FILES)
SETTING = re.compile(
    rb"(?m)^(?:\xef\xbb\xbf)?[ \t]*(setup|setup_verified_on|conversation_language|project_language)[ \t]*="
)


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
        if name == CONFIG:
            body = body.replace("conversation_language =\n", f"conversation_language = {chat}\n")
            body = body.replace("project_language =\n", f"project_language = {language}\n")
        files[name] = body.encode("utf-8")
    return files


def validate_record(root, name):
    path = root / name
    if path.is_symlink() or path.resolve() != path or (path.exists() and not path.is_file()):
        raise SystemExit(f"Unsafe private record: {name}")
    return path.is_file()


def memory_state(root):
    folder = root / MEMORY
    if folder.is_symlink() or folder.resolve() != folder or (folder.exists() and not folder.is_dir()):
        raise SystemExit("Unsafe project-memory directory.")
    old = [name for name in LEGACY if validate_record(root, name)]
    current = [name for name in (CONFIG, *MEMORY_FILES) if validate_record(root, name)]
    if all(name in old for name in LEGACY[1:]) or (old and (folder.exists() or CONFIG in current)):
        raise SystemExit("Conflicting memory sources. Preserve all files and reconcile before proceeding.")
    return old, current


def check_memory_destination(root, names):
    # Refuse to mask deletions, unresolved merges or ignored output paths.
    git = ["git", "--no-optional-locks", "-C", str(root)]
    pending = subprocess.check_output(
        [*git, "status", "--porcelain=v1", "--no-renames", "--", *LEGACY, CONFIG, MEMORY],
    )
    for entry in pending.splitlines():
        if b"U" in entry[:2] or entry[:2] in (b"AA", b"DD") or b"D" in entry[:2]:
            raise SystemExit("Review pending deletions or merge conflicts before writing memory.")
    ignored = subprocess.run([*git, "check-ignore", "--", *names], stdout=subprocess.DEVNULL)
    if ignored.returncode != 1:
        raise SystemExit("Cannot verify that Git can track the new private memory files.")


def sections(data):
    """Yield exact level-two Markdown sections, ignoring examples and comments."""
    start, title = 0, ""
    fence = None
    comment = False
    for match in re.finditer(rb"(?m)^.+$", data):
        line = match[0].removeprefix(b"\xef\xbb\xbf").rstrip()
        if fence:
            if line.lstrip().startswith(fence) and not line.strip().strip(fence[:1]):
                fence = None
            continue
        if comment or line.lstrip().startswith(b"<!--"):
            comment = b"-->" not in line
            continue
        opening = re.match(rb" {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = opening[1]
        elif line.startswith(b"## "):
            yield title, data[start:match.start()]
            start = match.start()
            title = line[3:].strip().decode("utf-8").casefold()
    if fence or comment:
        raise SystemExit("Unclosed Markdown block. Review the private source before migration.")
    yield title, data[start:]


def split_settings(data):
    """Move the settings section or standalone legacy assignments without parsing values."""
    work, settings = [], []
    for title, block in sections(data):
        if title == "project settings":
            # The previous overview has project notes after the INI fence, before
            # the next heading. Only the configuration and its own hint move.
            end = re.search(rb"(?m)^```[ \t]*\r?$(?:\n|\r\n)*", block)
            if end and SETTING.search(block[:end.end()]):
                rest = block[end.end():]
                hint = re.match(
                    rb"<!-- Keep this block in the private repository\. "
                    rb"Preserve the keys and the values pending and ready\.(?:\r?\n"
                    rb"Keep only the latest state below\. Replace stale information and remove unused lines\.)? -->(?:\r?\n)*",
                    rest,
                )
                boundary = end.end() + (hint.end() if hint else 0)
                settings.append(block[:boundary])
                work.append(block[boundary:])
            else:
                settings.append(block)
        else:
            work.append(block)
    if len(settings) > 1:
        raise SystemExit("Multiple settings sections. Review the original file.")
    if not settings:
        # A customized handoff can use a bare INI block or plain assignments.
        work.clear()
        for line in data.splitlines(keepends=True):
            (settings if SETTING.match(line) else work).append(line)
    state, config = b"".join(work), b"".join(settings)
    if len(state) + len(config) != len(data):
        raise SystemExit("Ambiguous private settings. Review the original file.")
    keys = [m[1] for m in SETTING.finditer(config)]
    if len(keys) != len(set(keys)) or SETTING.search(state) or (config and not keys):
        raise SystemExit("Conflicting or unclear settings. Review the original file.")
    return state, config


def split_handoff(data):
    state, config = split_settings(data)
    # Only the old template's own hints change. Leave user links for the agent to verify.
    keep_private = b"<!-- Keep this block in the private repository. Preserve the keys and the values pending and ready."
    keep_current = b"Keep only the latest state below. Replace stale information and remove unused lines. -->"
    for newline in (b"\r\n", b"\n"):
        hint = keep_private + newline + keep_current
        if hint in config and b"## Current work" in state:
            config = config.replace(hint, keep_private + b" -->", 1)
            state = state.replace(b"## Current work", b"<!-- " + keep_current + newline * 2 + b"## Current work", 1)
            break
    for old_hint in (
        b"Link to the matching heading in PROJECT_DECISIONS.md.",
        b"Link to the matching heading in PROJECT_MEMORY.md instead of copying the entry.",
    ):
        state = state.replace(
            b"<!-- " + old_hint + b" -->",
            b"<!-- Link to the matching heading in the relevant topic file instead of copying the entry. -->",
        )
    return state, config


def settings_file(settings):
    if not settings:
        raise SystemExit("No saved settings found. Check private history before migration.")
    return b"# Agent Workflow settings\n\n" + settings


def split_memory(data):
    """Keep unfamiliar sections intact in the overview, including translated headings."""
    outputs = {}
    blocks = list(sections(data))
    if b"".join(block for _, block in blocks) != data:
        raise SystemExit("Incomplete source inventory.")
    for title, block in blocks:
        name = TOPICS.get(title, OVERVIEW)
        outputs.setdefault(name, []).append(block)
    return {name: b"".join(parts) for name, parts in outputs.items()}


def migration_files(originals):
    handoff = originals.get(LEGACY[0], b"")
    memory = originals.get(LEGACY[1], originals.get(LEGACY[2], b""))
    try:
        for data in originals.values():
            data.decode("utf-8-sig")
    except UnicodeError:
        raise SystemExit("Review the private file encoding before migration.") from None
    state, settings = split_handoff(handoff)
    files = split_memory(memory)
    overview = files.get(OVERVIEW, b"")
    if SETTING.search(overview):
        raise SystemExit("Review settings already present in the old overview.")
    if not overview.strip():
        overview += b"# Project overview\n"
    files[CONFIG] = settings_file(settings)
    files[OVERVIEW] = overview
    files[HANDOFF] = state if state.strip() else state + (PRIVATE_TEMPLATE / HANDOFF).read_bytes()
    for name in MEMORY_FILES:
        if name not in files:
            files[name] = (PRIVATE_TEMPLATE / name).read_bytes()
    return files


def migrate_overview(root, current):
    path = root / OVERVIEW
    original = path.read_bytes()
    try:
        original.decode("utf-8-sig")
    except UnicodeError:
        raise SystemExit("Review the overview encoding before migration.") from None
    overview, settings = split_settings(original)
    if CONFIG in current and settings:
        raise SystemExit("Settings in both files. Preserve both and reconcile before proceeding.")
    missing = [name for name in MEMORY_FILES if name not in current]
    additions = {name: (PRIVATE_TEMPLATE / name).read_bytes() for name in missing}
    if CONFIG not in current:
        additions[CONFIG] = settings_file(settings)
    if not additions:
        return
    check_memory_destination(root, additions)
    if memory_state(root) != ([], current) or path.read_bytes() != original:
        raise SystemExit("Private records changed. Recheck before migration.")
    create_missing(root, additions)
    if not settings:
        return
    # Keep the source intact until the new settings file has been verified on disk.
    with tempfile.TemporaryDirectory(dir=root, prefix=".settings-") as tmp:
        staged = Path(tmp) / "overview.md"
        staged.write_bytes(overview)
        if (not validate_record(root, CONFIG) or (root / CONFIG).read_bytes() != additions[CONFIG]
                or not validate_record(root, OVERVIEW) or path.read_bytes() != original
                or staged.read_bytes() != overview):
            raise SystemExit("Private records changed. Preserve both copies for review.")
        staged.replace(path)
    if path.read_bytes() != overview:
        raise SystemExit("Verify the migrated overview before continuing.")


def migrate_memory(root, old, current):
    if not old:
        if HANDOFF in current and OVERVIEW in current:
            migrate_overview(root, current)
            print("Verified the private layout. Review settings, topics and links.")
            return
        raise SystemExit("Incomplete memory. Review private history before migration.")

    originals = {name: (root / name).read_bytes() for name in old}
    files = migration_files(originals)
    check_memory_destination(root, files)
    # Stage beside the target, inside the private repository, then publish the whole folder.
    with tempfile.TemporaryDirectory(dir=root, prefix=".memory-") as tmp:
        staged = Path(tmp) / MEMORY
        staged.mkdir()
        for name, data in files.items():
            if name != CONFIG:
                (Path(tmp) / name).write_bytes(data)
        if memory_state(root) != (old, current) or any(
            (root / name).read_bytes() != data for name, data in originals.items()
        ):
            raise SystemExit("Private records changed. Recheck before migration.")
        with (root / CONFIG).open("xb") as stream:
            stream.write(files[CONFIG])
        staged.rename(root / MEMORY)

    # Do not retire either source until every destination and both originals match.
    for name, data in {**files, **originals}.items():
        if not validate_record(root, name) or (root / name).read_bytes() != data:
            raise SystemExit("Memory changed. Preserve both layouts for review.")
    for name in old:
        (root / name).unlink()
    print("Verified settings and eleven memory files. Check custom sections and references.")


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
        help="split legacy private records after migration approval",
    )
    args = parser.parse_args()
    project = Path.cwd().resolve()
    if (
        project.name.casefold() == "agent-workflow"
        or project.name.casefold().endswith("-internal")
        or (
            (project / "templates/project/AGENTS.md").is_file()
            and any((project / "skills" / skill / "scripts/compare.py").is_file() for skill in ("run", "check"))
        )
        or project.is_relative_to(SOURCE)
        or SOURCE.is_relative_to(project)
    ):
        parser.error("Run setup from the intended main project, outside the workflow source.")
    require_root(project)
    if args.private or args.check_memory or args.migrate_memory:
        sibling = project.with_name(project.name + "-internal")
        require_root(sibling)
        old, current = memory_state(sibling)
        missing = [name for name in (CONFIG, *MEMORY_FILES) if name not in current]
        if args.check_memory:
            if old:
                print("Migration needed:", ", ".join(old))
            elif OVERVIEW in current and CONFIG not in current:
                print("Check for migration of overview settings to", CONFIG)
                if len(missing) > 1:
                    print("Missing:", ", ".join(missing[1:]))
            elif missing:
                print("Missing:", ", ".join(missing))
            else:
                print("All eleven memory files present. Settings file present.")
            return
        if args.migrate_memory:
            migrate_memory(sibling, old, current)
            return
        if old or (OVERVIEW in current and CONFIG not in current):
            parser.error("Existing private notes found. Obtain migration approval before setup.")
        if missing:
            check_memory_destination(sibling, missing)
        create_missing(sibling, private_files(project, *args.private))
    else:
        create_missing(project, project_files())


if __name__ == "__main__":
    main()
