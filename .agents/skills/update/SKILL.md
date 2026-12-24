---
name: update
description: Bring an existing project's Agent Workflow rules up to date while preserving local requirements. Report which project rules are still needed and request approval before removing fully covered duplicates. Use for workflow migrations, not plugin installation or read-only checks.
---

# Update Agent Workflow

Work in the Git project where the user invoked this skill. For a check or explanation only, leave files unchanged. Resolve this skill's real directory first. The package root is the folder containing `.agents/skills/update/`. Read its `agent-workflow/project-rules.md` before editing and follow it throughout the update.

## Establish the comparison

1. Follow the project's instructions and authorized private handoff procedure. Resolve the working tree with `git rev-parse --show-toplevel`. Stop outside Git, in the reference repository, in a plugin cache or in a private `-internal` repository. If no workflow has been installed, recommend `setup`. Do not initialize repositories, rerun setup, or change user settings during an update.
2. Use the read-only comparison procedure in the package's `.agents/skills/check/SKILL.md`. From the invocation directory run the following command, replacing `<package>` with the absolute package root. If Python is unavailable, perform the same comparison manually.

   ```sh
   python "<package>/.agents/skills/check/scripts/compare.py"
   ```

   Pass `--reference "<path>"` for a user-selected reference. Otherwise prefer the sibling `agent-workflow` checkout, then the bundled rules. Verify the selected source is complete, distinct from the project and appropriate before applying it. Stop on an invalid source. Identify the revision and local changes or the installed version. Never claim a snapshot is the latest upstream without verification. Use the same reference for verification.
3. Inventory existing project rules using **Before editing** in the shared guide. Include prior workflow paths and genuine local changes inside otherwise shared files. Use an earlier shared version as a baseline when available. Never infer ownership from a filename alone.

## Apply and verify

- Apply the shared guide's **Merge shared changes** procedure with targeted edits. Update the root instructions, linked workflow guides, blank templates and tool imports. Add missing shared files. Migrate legacy paths after checking callers and collisions, and repair affected links. Keep unrelated files, custom skills, product documentation and user edits intact. Never follow a write path outside the target or copy the marketplace, starter README or Git metadata into the project.
- Respect private boundaries. Only reconcile private workflow instructions within an authorized, verified private checkout. Preserve language settings, setup status, dates, decisions, handoff content and history. Never replace populated notes with templates. Report unavailable checks separately. Do not stage, commit, push or change remotes.
- Reread the changed files and diff against the starting state. Repeat the comparison and check links, imports, skill links and affected behavior. Account for every local rule and explain intentional differences. File equality is not the goal. Report incomplete work when conflicts or missing evidence prevent verification.
- Summarize the reference, changes and checks. Follow **Report before removal** and **Optional cleanup** in the shared guide even on a no-change update. Present all retained rules with necessity judgments before asking for any removal. Keep every candidate until the user explicitly chooses. After approved cleanup, repeat verification and report exactly what remains.
