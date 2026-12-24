---
name: setup
description: Install or resume Agent Workflow when the user requests setup. For an installed workflow, check it first and offer an update only if needed. Preserve project rules. Use check for audits and update for direct migration requests.
---

# Set up Agent Workflow

Use the root containing this skill's `.agents/skills/setup/` directory as the read-only source. Resolve symlinks first. Read its `AGENTS.md`, `agent-workflow/setup.md` and `agent-workflow/project-rules.md`. Follow the setup steps in order and use the project rules guide for the inventory, merge and removal decision.

## Identify the project

Work in the user's intended project folder. An empty folder is valid. Check its resolved path, contents and enclosing Git root before initializing anything. If the folder is inside a different repository, clarify the target before writing. Never install into the workflow source, a plugin cache, an archive wrapper or a private `-internal` folder. A request to explain or check setup is read-only.

Follow existing project instructions. For an authorized private sibling, follow its privacy rules and read `HANDOFF.md` first. A matching folder name alone grants no access. Resolve symlinks and use the absolute source root as `<package>` below.

- `setup = ready` takes precedence over a leftover README marker. Follow **Installed workflow** and stop there.
- For `setup = pending`, resume **Initial or interrupted setup** at the first unfinished step.
- If status is unavailable, use **Installed workflow** when existing guides, imports and project history show prior use. Report unavailable evidence. If a starter copy and an installation cannot be distinguished, check read-only and clarify before writing. A fresh project or unused starter follows **Initial or interrupted setup**.

## Installed workflow

1. Run the read-only procedure in `<package>/.agents/skills/check/SKILL.md` with its normal reference selection (explicit path, sibling checkout, then bundled rules). Record the actual reference path and revision or plugin version. Do not run the installer, repeat setup questions, change settings or edit either repository during this check.
2. If the workflow is current, report that result against the checked reference and stop. Local additions, approved exceptions and file differences alone do not imply an outdated workflow. If the check fails or the direction of a change is uncertain, report the gap and stop without guessing or downgrading.
3. For confirmed missing or outdated shared rules, summarize the findings, affected files and proposed changes. Ask whether to apply these changes with `update`. The setup request itself grants no update approval. On refusal, silence or an unclear answer, leave everything unchanged.
4. After explicit approval, follow `<package>/.agents/skills/update/SKILL.md` in the same project and session. Pass the checked root as `--reference "<path>"` to its comparison. If the target, reference or proposed changes have shifted, refresh the report and obtain approval for the changed scope before editing. Complete the update's verification and local rule review. Removing duplicates requires separate approval. End here without returning to installation.

## Initial or interrupted setup

Before any writes, follow **Before editing** in the project rules guide. Include existing instructions even when the project has never used Agent Workflow. On resume, account for earlier setup changes when distinguishing local and shared rules.

For each installation check, follow the read-only procedure in `<package>/.agents/skills/check/SKILL.md`, including its rule and link review. Run the shared helper from the main project root against the exact files being installed.

```sh
python "<package>/.agents/skills/check/scripts/compare.py" --reference "<package>"
```

If Python is unavailable, follow the manual comparison in `check`. Keep each check read-only and return to setup for edits. Compare findings across runs. Inspect intentional differences instead of requiring identical files.

### Follow the setup guide

1. Show the project folder name. Ask for missing chat and project languages together in the user's language. Reuse known choices. Follow steps 2 and 3 of the guide for GitHub and local Git preparation, including the user's local-only option. An empty local project can start with `git init -b main`. Keep a separate sibling Git root for private notes. Never publish, change access or replace a remote as part of setup.
2. For an existing project or resumed setup, run `check` before installing or merging any workflow files. If Git was missing, do this as soon as the main Git root is prepared. Include files brought in by a clone. Use the findings as the baseline for preserving local rules. Missing starter files are expected on first install. Skip this initial check only for a new project with an empty working tree apart from Git metadata.
3. From the verified **main project root**, run the command below with the absolute directory of this skill substituted for `<skill>`. Run it only for a new or incomplete installation.

   ```sh
   python "<skill>/scripts/install.py"
   ```

   The helper only creates missing files. Apply **Merge shared changes** to preserved guides yourself. Integrate the missing workflow instructions into existing files while keeping the user's README, local rules and exceptions effective. Resolve blocking conflicts before declaring setup complete. Read the resulting project instructions.
4. For guide step 4, verify the separate private root and authorization first. From the **main project root**, substitute the chosen languages and run the following command. Skip it if the private destination is unavailable or unverified.

   ```sh
   python "<skill>/scripts/install.py" --private "<chat language>" "<project language>"
   ```

   The helper creates missing files only. Verify the privacy guide, fill missing settings in an existing handoff, and record the current state, deferred remote checks and next action in the project language. Preserve existing records. Leave setup pending while required checks remain. Never put private files in the main project.
5. Run `check` after every installation or merge, including new projects. Verify both repositories and settings against the setup guide. Confirm that shared instructions load and all local rules remain effective. Resolve setup gaps outside the check and repeat it after corrections.
6. Follow **Report before removal** and **Optional cleanup** in the project rules guide. Report every remaining local rule and whether it is needed. If there were none, say so briefly. Remove only explicitly approved duplicates. After any removal, run `check` again to verify the surviving shared instructions and every retained rule.
7. Complete step 5 of the setup guide independently of optional cleanup. Keep setup pending if required checks fail or remain unverified. Only after saving and rereading the verified handoff may you remove the exact starter marker from the project README. Summarize the checks, changes and remaining gaps. Start the first product conversation using `agent-workflow/decisions.md` or resume the user's known task. Setup alone does not authorize a commit or push.

The helper requires Git and Python 3.10+. If Python is unavailable, perform the same create-only steps manually. Copy only the three starter Markdown files and the guides and blank templates under `agent-workflow/`. Never copy hidden directories. Apply the setup guide's template substitutions only in the verified private sibling.
