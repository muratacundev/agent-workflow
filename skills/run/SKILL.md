---
name: run
description: Set up, resume, compare or update Agent Workflow in a project. Check plugin releases and propose the next project task. Use for version comparisons and individual configuration changes. Ask separately before setup and each kind of update.
---

# Run Agent Workflow

Start with a read-only inspection. Running `agent-workflow:run` alone never authorizes a first installation or an update. Resume an already approved, interrupted setup from its first unfinished step. Never commit, push or publish as part of this skill.

## Identify the project

Resolve symlinks. Use the loaded plugin's `skills/run/` directory as `<skill>` and its plugin root as the read-only package. Read the [bundled project instructions](../../templates/project/AGENTS.md). Follow the target project's existing instructions.

- Start in the user's intended folder. Inspect the resolved path, files and enclosing Git root with `git rev-parse --show-toplevel`. Use the current working tree even when invoked in a subdirectory. If a new project would be inside another repository, clarify the target before writing. An empty folder outside Git is valid for installation.
- Never install or audit inside the workflow source, plugin cache, template folders, archive wrapper or a private `-internal` tree. Stop and identify the intended main project. Never select a target based on the plugin location or enumerate neighboring projects.
- Only access the matching private sibling when authorized. Follow its privacy instructions. Read `agent-workflow-settings.md` at the private root for workflow settings. Then read `project-memory/handoff.md`, check the Git state and read `project-memory/overview.md` for project context. Before migration, look for settings in the overview or the original `HANDOFF.md` if the private settings file is absent. A matching name grants no access. Report unavailable evidence separately. Leave the project README unchanged throughout installation, comparison and updates.
- Record each checkout's branch, short HEAD and working tree state with `git --no-optional-locks -C <root> status --short --branch` and `git -C <root> rev-parse --verify --quiet HEAD`. Inspect the files on disk including untracked files. An unborn branch can still contain a complete workflow. For the plugin, use the version in `.codex-plugin/plugin.json` or `.claude-plugin/plugin.json` and skip Git history checks on the package.

## Check the plugin version

Before choosing a project action, check once per normal invocation, even in an empty folder. Skip this step for questions, single settings, alternate references, local-only requests and intermediate verification. A report-only workflow check may look up the version but must never prompt, refresh the marketplace or change anything.

Confirm that `agent-workflow@agent-workflow` comes from the `muratacundev/agent-workflow` GitHub marketplace on its default `main` branch. Use the active tool's plugin details or these read-only commands. Inspect only the matching entries.

| Tool | Marketplace source | Installed plugin |
| --- | --- | --- |
| Codex | `codex plugin marketplace list --json` | `codex plugin list --marketplace agent-workflow --json` |
| Claude Code | `claude plugin marketplace list --json` | `claude plugin list --json` |

Stay local for custom sources, local development copies, pinned revisions and uncertain sources. For the standard source, run this lookup with the absolute path to the loaded skill.

```sh
python -I "<skill>/scripts/compare.py" --check-version
```

The only remote request reads the published plugin manifest. Never transmit project data. If the lookup is unavailable, give the local version and disclose that the published version was not verified. Continue locally. If installed manifests conflict or the loaded package is stale, resolve that discrepancy before writing. Never downgrade.

If the published version is newer, report both versions even when the project files match. For a normal run, ask once in the conversation language using the actual versions unless the user already approved that upgrade.

> Agent Workflow 2.3.0 is available. You have 2.2.0. Would you like me to update the plugin and check this project with the new version?

Wait for a clear answer. On refusal leave the plugin unchanged and continue with the installed version, identifying it in the report. On silence or ambiguity make no changes. Respect cancellation. Approval covers only the named plugin in this tool and a fresh inspection. It never authorizes project setup, resumption, edits or local rule removal.

### Update the approved plugin

1. Recheck the source, installed version and offered version. If the host already installed the requested version, skip installation. If the offer changed, report it and renew approval. If the source or offer cannot be verified, pause the upgrade. Never change sources or edit cache files directly.
2. Use only the active tool and existing installation scope. In Codex run `codex plugin marketplace upgrade agent-workflow --json` for the Git marketplace. Check the refreshed marketplace's plugin manifest against the approved version before running `codex plugin add agent-workflow@agent-workflow --json`. In Claude Code use `claude plugin update agent-workflow@agent-workflow --scope <existing-scope>`. Never refresh every marketplace or install in another scope.
3. Verify the installed identity, version and path through the host and the installed manifest. If the command fails, the version differs or a reload is required, report the actual state and pause before touching the project. Resume once the host loads the approved package. If necessary, ask the user to reload plugins or start a new session and invoke `agent-workflow:run` again.
4. Resolve `<skill>` again. Read the newly installed `SKILL.md` and bundled instructions. Discard earlier comparison results, inspect the same project afresh and [choose the next action](#choose-the-next-action) without another version prompt. Keep project approvals separate.

## Choose the next action

For every run using the installed plugin, record its selected path and version in the session. Recheck them before writing and use the same reference through verification. If the package changes or disappears, stop the affected edits, report the gap and compare again before proceeding. Refresh approval for changed scope. Never certify an earlier change against a different version.

Apply the first matching case. Use the private `agent-workflow-settings.md` for setup status. Before migration use the single verified legacy source. Conflicting sources require reconciliation before any change. When unavailable, look for Agent Workflow instructions, matching imports, legacy guides and relevant project history. A file named `AGENTS.md` or `CLAUDE.md` alone does not establish that Agent Workflow is installed. Preserve unrelated instructions even on first installation.

| Situation | Action |
| --- | --- |
| Question, review, explicit read-only request or comparison against a different checkout | Inspect only. For an audit, [compare](#compare-the-files-and-the-rules) and [report](#report-and-decide). If no workflow is present, report that and stop. Never initialize Git, install, resume, edit files or change settings. |
| One configuration check or change | Use only the relevant step below. Verify the current value, change only what was requested and check the result. Preserve the original setup date and stop. |
| Conflicting or inconclusive evidence | Inspect read-only, report the uncertainty and clarify before writing. Missing private access alone never triggers installation. |
| `setup = pending` or clear evidence of interrupted installation | [Verify approval to resume](#verify-approval-to-resume) before continuing. |
| `setup = ready` or evidence of prior installation, including an older or customized version | [Compare](#compare-the-files-and-the-rules) and [report](#report-and-decide). Missing or changed files in an installed workflow are possible update findings. Never reinstall or repeat setup questions. |
| Agent Workflow is absent, including in a project with unrelated local rules | [Ask before first installation](#ask-before-first-installation). Preserve all local rules. |

## Ask before first installation

Ask one question in the user's conversation language. If no preference is known, use the language of their message.

> Agent Workflow isn't installed in this project. Shall we start setup?

Wait for a clear yes for this project. If the user declines, gives no answer or replies ambiguously, leave everything unchanged. Do not ask for languages, check GitHub destinations, initialize Git, create files or folders, change settings or run the installer while waiting.

After approval, [start setup](#install-or-resume) in the same project. Ask again only if the target changes. Approval covers this installation only. It grants no permission to publish, change access or remove local rules.

## Verify approval to resume

An incomplete setup is evidence of progress only. Check for explicit approval of this installation in the conversation or an authorized private handoff that records the user's decision, project, scope and source. A pending status, existing files, saved languages or a suggested next step alone cannot establish approval.

- If the approval still covers this project and scope, resume at the first incomplete step without asking again. Reuse verified choices.
- If approval is missing, unverifiable or no longer covers the target, ask in the conversation language and wait. “Agent Workflow setup is incomplete in this project. Would you like to continue where it stopped?”
- Until a clear yes, keep both repositories unchanged and skip all setup steps. Respect any refusal or cancellation. Never request access to private records just to avoid asking the user.

## Compare the files and the rules

This phase is always read-only. Leave both repositories, settings, remotes and setup status unchanged. Use the installed plugin version for installation, updates and their verification. Never pick up a neighboring checkout automatically. If there is no Git root, report that limitation for an audit. During initial installation, prepare the Git root before running the helper.

Run the Python 3.10+ helper from the invocation directory. Substitute the absolute path of the loaded skill directory for `<skill>`.

```sh
python -I "<skill>/scripts/compare.py" --expect-version "<selected-version>"
```

Replace `--expect-version "<selected-version>"` with `--reference "<path>"` only for an explicitly requested read-only comparison with another package. Neither option contacts GitHub or changes the target. The helper lists file differences, legacy names and unresolved simple local link paths. Its counts measure file equality, never rule coverage. Inspect unreadable files, anchors, imports and custom guide locations separately. If Python is unavailable, a standalone audit can compare the files directly.

1. Compare the main project's `AGENTS.md` and `CLAUDE.md` with `templates/project/` in the selected package. Older references may store them at the package root with linked guides. Check recent relevant Git diffs when available. A missing README is never an installation gap.
   - Verify that **Define the first workflow**, verification, decision records and **Publish approved work** cover the rules formerly in `decisions.md` and `push.md`. Review any older `agent-workflow/` or `agents-workflow/` files for local rules, exceptions and inbound links. Report them separately. Their presence alone does not imply an outdated installation.
2. Follow the project's actual links and compare changed passages in both directions. Include rules embedded directly in a project guide or contributor document. For each material rule compare trigger, required action, exceptions, approval scope and verification. Test a concrete case mentally when two versions sound similar, such as a candidate commit changing after approval. Mark an old rule as removed only with history or other evidence. Otherwise describe it as a local addition.
3. Check renamed paths. Verify that Codex can read the root `AGENTS.md` and Claude Code imports it through `CLAUDE.md`. For each project skill, verify that its relative link in `.claude/skills/` opens the same `SKILL.md` as the original in `.agents/skills/`. Flag mixed versions and check inbound links before recommending renames. Distinguish missing tool support from a missing behavioral rule.
4. Where authorized, use `templates/project-internal/` to compare the private guide after substituting the project name. Older packages used `agent-workflow/templates/*.template`. Check the four workflow settings in the private root against `templates/project-internal/agent-workflow-settings.md`. Compare the handoff revision, test evidence and next step with the checkout. For a stale revision inspect the intervening file list before judging which results are affected. Recognize translated equivalents. [Check project memory](#check-project-memory) without reviewing unrelated product details. Never print raw notes, private URLs, credentials or diffs of private records.
5. Separate documented requirements from evidence of execution. Do not infer that a missing instruction proves a skipped action. Preserve useful project safeguards and approved exceptions. Identify contradictions in the reference separately from project differences.

## Report and decide

Report in the conversation language. For all checks, installations and updates, omit empty categories, zero counts and routine success lists. Always disclose blockers, failed checks and material gaps, including unavailable evidence. Lead with the most important result. For actionable findings, identify the affected file and line, practical consequence and smallest useful change. Distinguish shared rule changes from local additions and approved exceptions.

- **Current.** If shared behavior is covered and all required checks passed, give one short result against the selected version or requested reference. For example, “Your project matches Agent Workflow 2.2.0.” Report any outstanding plugin update or unverified release separately. Different wording or file counts alone never justify an update. For a normal invocation, [resume the conversation](#resume-the-conversation).
- **Update needed.** Identify the selected version, confirmed missing, outdated or weaker shared rules, affected files and proposed changes. For a normal check without prior project approval, ask once whether to apply them and wait. Silence, refusal or unclear approval leaves both repositories unchanged. With approval, [apply the update](#apply-an-approved-update) in this session. Removing duplicate local rules requires separate approval.
- **Uncertain.** Report failures, conflicting evidence or unknown direction of change. Stop without guessing or downgrading.

For a read-only request or alternate reference, report findings without proposing edits for approval. For installation and verification comparisons, return the findings to the current step without restarting the skill, requesting another update or offering intermediate reviews. Keep maintenance in `agent-workflow:check`. A normal run checks structure and preserves rules without a maintenance audit. For an explicit review request, respect its scope and use the audit skill directly.

## Check project memory

Inspect only the authorized, verified private sibling after following its privacy rules and checking the settings and handoff. If unavailable, report the gap and continue the public checks. Never infer empty memory from missing access. For an alternate reference, use its own layout and report differences only.

From the main Git root, this optional read-only helper checks the current and legacy paths without reading their contents.

```sh
python -I "<skill>/scripts/install.py" --check-memory
```

| Private records | Action |
| --- | --- |
| Private root [agent-workflow-settings.md](../../templates/project-internal/agent-workflow-settings.md) | Verify the four keys and saved preferences, status and verification date. Only this file holds workflow settings after migration. |
| Settings in `project-memory/overview.md` | Propose [moving the settings](#migrate-project-memory) to the private root. Preserve the project content and all topic files. |
| `project-memory/` | Verify [handoff.md](../../templates/project-internal/project-memory/handoff.md) and [overview.md](../../templates/project-internal/project-memory/overview.md). Verify that all nine topic files from the private guide also exist. Empty topics are valid. Check project context in the overview, current work and evidence in the handoff, and links between existing records. |
| Root `HANDOFF.md`, `PROJECT_MEMORY.md` or `PROJECT_DECISIONS.md` | Propose [migration](#migrate-project-memory) as part of the project update. Keep using existing records until verified. Check history for missing or moved sources. |
| Both long-term files, multiple settings sources or mixed layouts | Stop automatic migration. Preserve all sources and reconcile privately under an approved plan. Verify every inventory and clarify conflicts before retiring any explicitly approved copy. |
| No records | For a new setup install the private guide, settings file and all eleven memory templates. Otherwise check history, local deletions and moved files before proposing recovery or creation. Never hide missing history with a blank file. |

The [private guide](../../templates/project-internal/AGENTS.md#project-memory-files) maps the eleven [bundled templates](../../templates/project-internal/project-memory/). Report missing files separately from empty topics. Before restoring a missing file, check history, deletions and moved records. When only topic files are missing and no records need recovery, an approved `--migrate-memory` run adds just the missing templates. Never replace existing records with templates.

Normal checks inspect structure and references only. Flag unsafe paths or broken links. A matching template alone cannot prove that earlier records survived. Never initiate migration, cleanup or setup during a read-only check.

### Migrate project memory

For an existing nine-file layout, inventory the two new destinations `architecture.md` and `planned-work.md`. Verify any missing topic was never created or moved before adding it. Preserve existing topics, including custom files at these paths. Introduce the new fields in populated notes only where needed and approved. Never infer an agreed plan from an idea or turn a risk into a confirmed issue.

Only migrate within an approved project change covering this transfer. If already covered, do not ask again. On setup or resume with existing records, establish that scope before creating private files. If declined or uncertain, leave the source and its references intact and report the pending step.

1. Verify the separate private Git root, access and current state. Capture an in-session inventory of all working sources, including any older `memory/` topics, uncommitted edits, custom sections, comments, attachments and links. Check for unresolved merges, an ignored destination and incoming references. Stop on unsafe paths or conflicting edits. Never use the committed revision as a substitute for local changes.
2. Run the following command from the main Git root. The helper writes and verifies `agent-workflow-settings.md` before removing settings from an existing overview. For root-level legacy records it verifies the settings file and eleven memory files and rechecks the originals before retiring old paths. If no settings can be identified, check history and clarify missing values instead of resetting them. It never stages changes. If interrupted, inspect the current state again before continuing.

   ```sh
   python -I "<skill>/scripts/install.py" --migrate-memory
   ```

3. Verify `setup`, `setup_verified_on`, `conversation_language` and `project_language` against the original overview or handoff, including blank values. Keep them only in the private root `agent-workflow-settings.md`. Keep purpose, users and the first testable version in `project-memory/overview.md`. Keep current work, approval evidence, tests and next steps in `project-memory/handoff.md`. Never reset dates, invent missing settings or infer approval.
4. The helper routes recognized sections to topic files. Review custom or translated sections retained in the overview and mixed **Current decisions** initially grouped with product decisions. Move only clearly classified entries to the proper topic. Keep ambiguous sections intact. Preserve all open questions, wording, dates, sources, examples, acceptance criteria, exceptions, history, links and untranslated user text. Never summarize or deduplicate during migration.
5. Repair active paths and anchors in the guides, handoff, overview, topics and other authorized files. Rebase relative links to attachments and older split topics for the extra directory level. Preserve historical references. Never expose private content in public files.
6. Compare the result with the original inventory entry by entry, including untracked changes. Verify links and the new structure, then repeat the read-only check. Report only counts, verification and gaps. If any detail is unaccounted for, stop, preserve recoverable originals and leave migration incomplete. Never claim a verified transfer based on filenames or counts alone.

## Install or resume

Enter this phase only after first-installation approval or when resuming an approved setup. Use only the installed plugin. Before writing, verify Git, Python 3.10+ and the bundled installer are available. If a prerequisite is missing, report it and stop installation without copying files by hand. Follow [Before editing](#before-editing), including for projects with no previous installation. On resume, distinguish prior setup changes from local work.

### 1. Choose two languages

Show the name of the target project folder, even if it is empty. Use it as the project name without asking again. Do not start setup in the workflow repository, the outer archive folder or an unrelated project.

Ask for missing preferences together in the language of the user's message. You can open with this question.

> I'm setting up “notebook”. Which language should we use for chat? Which language should the project use for its interface, code, private notes, documentation and GitHub messages?

Once the choices are clear, check GitHub unless the user chose local-only work. Never publish, change access or replace a remote as part of setup. Keep the preferences in the conversation until you have verified where the private notes belong. Reuse preferences from the conversation or private `agent-workflow-settings.md`. Before migration consult the original settings source.

### 2. Verify both destinations

The main project and its sibling `<project-name>-internal` must have separate Git roots. Check resolved paths, current branches, local changes and remotes. Keep private files outside the application and any unrelated repository. A matching name does not establish permission.

Check each repository through the authorized GitHub connection, the GitHub interface or GitHub CLI. If several destinations match, ask only for the missing account or organization. Replace `OWNER/REPO` with the intended destination.

```sh
gh repo view OWNER/REPO --json nameWithOwner,visibility,viewerPermission,defaultBranchRef,isEmpty
```

- The user chooses the main repository's visibility. The private repository must have `PRIVATE` visibility. GitHub's `INTERNAL` setting is insufficient. Review individual and team access where authorized.
- If a repository is missing from the results, it may be inaccessible. Report all gaps together. Ask the user to grant access or create the missing repository. If work already exists locally, recommend creating an empty remote. Never request a key, password or token.
- Repeat the missing check when the user is ready. Pause only the operation that needs access. Never change destinations, visibility or permissions on your own or push just to test connectivity.
- If the user chooses local-only work, defer remote setup and record that choice in the private handoff. Verify the destinations before a future push.

### 3. Prepare the local copies

| Situation | Action |
| --- | --- |
| New, empty destination | Create the missing folder. If it has no Git root, use `git init -b main` or the selected branch. Preserve existing branches. |
| Remote has history | Clone into an empty directory. If the local folder contains work, compare it with a separate checkout. Report conflicts and preserve user files. |
| Missing remote | If the correct destination is absent under all names, use `git remote add origin <verified-url>`. |
| Divergent history, old template remote or unexpected destination | Report the difference. Do not reset history, force a merge or silently replace a remote. |

Check `git rev-parse --show-toplevel` and `git status --short --branch` in both directories. Review Git identity settings, ignore rules, secret scanning and any Git hooks. Report missing safeguards.

For GitHub, inspect `git remote get-url --all origin` and `git remote get-url --push --all origin` using the actual remote name. Compare the host, owner and repository. Keep raw URLs out of reports. Stop the transfer if both repositories point to the same destination or any push URL is unexpected. Test read access to the verified destination with `git ls-remote origin HEAD`. An empty repository may return no output. Check the exit code and verify write permission separately.

#### Shared skills on Windows

For projects with shared skills, check that Windows allows [symbolic links](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/new-item) and that Git preserves them. Developer Mode allows standard users to create links on supported Windows versions. With [`core.symlinks=false`](https://git-scm.com/docs/git-config), Git checks out links as plain text. For a fresh clone with link support, use `git clone -c core.symlinks=true <verified-url>`.

Verify that `.claude/skills/<name>/SKILL.md` opens the original skill. If the link is broken or was checked out as text, preserve existing files and report the affected skill. Avoid duplicate copies. Leave system permissions and Git settings unchanged unless authorized.

### 4. Install the project instructions

Once the main Git root is prepared, run the [read-only comparison](#compare-the-files-and-the-rules) before installing or merging any workflow files. Include files brought in by a clone. Record the [starting state](#before-editing) in the session. Skip the initial comparison only for a verified empty working tree apart from Git metadata, recording an empty baseline. On resume, account for earlier setup edits using available evidence. Flag any gaps in reconstructing the original state. Check the authorized private sibling even if the main tree is empty. Resolve any [pending migration](#migrate-project-memory) before switching references.

From the verified main project root, run the following command only for a new or incomplete installation. Use the resolved directory of this skill for `<skill>`.

```sh
python "<skill>/scripts/install.py"
```

The helper creates missing files only. Follow [Merge shared changes](#merge-shared-changes) to integrate any missing instructions into existing files. Preserve the user's README, local rules and exceptions. Resolve blocking conflicts before declaring setup complete. Read the resulting project instructions.

### 5. Create the private notes

Verify the separate private Git root and authorization first. Skip this step if the destination is unavailable or unverified. [Check project memory](#check-project-memory) and handle any approved migration first. Run the installer from the **main project root** with the chosen languages.

```sh
python "<skill>/scripts/install.py" --private "<chat language>" "<project language>"
```

The installer creates `AGENTS.md` and `agent-workflow-settings.md` in the private root and all eleven files in `project-memory/`. It creates only missing files and substitutes the main folder name for `{{PROJECT}}`. Verify the privacy instructions and preserve existing records. Keep private files out of the main project and never write project information into the plugin templates.

- In `AGENTS.md`, verify the relative path to the main guide. Avoid loading either guide twice.
- In the private root `agent-workflow-settings.md`, fill missing `conversation_language` and `project_language` preferences and keep `setup = pending` until verification. In `project-memory/handoff.md` record current work, deferred remote checks and the next action. While setup is incomplete, record the actual setup approval, project, scope, date and source under **Current work** if verified. Never infer approval or prefill it in a template.
- Confirm both private root files and all eleven memory files exist. Use the overview and relevant topic files. Follow [Project memory](../../templates/project/AGENTS.md#project-memory) during everyday work. Never invent decisions before the first conversation.

Keep workflow instructions, filenames and blank templates in English. Use the chosen project language for project-specific content, including entries in the private notes. Preserve technical keys, status values, links, template placeholders and the `@AGENTS.md` import in `CLAUDE.md`. Confirm the scope before translating or renaming existing project content in bulk.

### 6. Verify completion

After installation and each subsequent merge or correction, [verify the changes](#verify-the-changes) against the starting state. Verify each repository's location, destination, visibility, access, files and settings. Confirm that shared instructions load and local rules remain effective. Resolve setup gaps outside the read-only comparison.

Summarize changes, checks and gaps. Keep setup pending if required checks fail or remain unverified. Once the agreed setup requirements are met, complete these steps in order. Setup alone does not authorize a commit or push.

1. Verify both language preferences in the private root `agent-workflow-settings.md`. Set `setup_verified_on` to the actual date in `YYYY-MM-DD` format and `setup = ready` there. Record the next step in `project-memory/handoff.md`.
2. Reread `agent-workflow-settings.md` and the handoff to verify the saved settings and next step. Report any gaps. A project README is optional at this stage.
3. For a new project, follow [Define the first workflow](../../templates/project/AGENTS.md#define-the-first-workflow) in the project's `AGENTS.md` in the same session. For an existing project, [resume the conversation](#resume-the-conversation). Leave README creation to the first verified working version.

## Apply an approved update

Proceed only with explicit approval covering the proposed update. Honor an existing request for that scope. Recheck the target, installed plugin version, working tree and proposed changes. If scope shifted, refresh the report and obtain approval for the changed scope. If the comparison failed or the package is incomplete, stop. Do not initialize repositories, reinstall or change setting values. An approved migration may move the settings intact. Follow [Before editing](#before-editing) and account for prior workflow paths and project additions inside shared files.

- Before switching any references, [migrate project memory](#migrate-project-memory) if required and approved. If blocked, defer dependent changes and keep the current records reachable.
- Apply [Merge shared changes](#merge-shared-changes) with targeted edits. Use the plugin's `templates/project/` for the main project's `AGENTS.md` and `CLAUDE.md`. Add missing instructions and imports. Leave the project README untouched. Preserve existing licenses, unrelated files, custom skills, product documentation and user edits. Never follow a write path outside the target or copy the marketplace, package license or Git metadata into the project.
- When migrating from separate guides, compare `decisions.md` and `push.md` with the consolidated rules in `AGENTS.md`. Before replacing a link, verify that every local rule and exception stays reachable with its original scope and precedence. Repair affected references. Report older `agent-workflow/` or `agents-workflow/` files and leave them in place. Do not recreate those directories.
- Keep private templates out of the main project. Use `templates/project-internal/` only as a reference for the private sibling.
- Respect private boundaries. Only reconcile private workflow instructions within an authorized, verified private checkout. Preserve language settings, setup status, dates, decisions, handoff content and history. Never replace populated notes with templates. Report unavailable checks separately. Do not stage, commit, push or change remotes.
- [Verify the changes](#verify-the-changes) before reporting completion. Summarize the reference, changes, verification and any gaps. After successful verification, [resume the conversation](#resume-the-conversation) without returning to installation.

## Preserve project rules

Always protect existing rules, even when the user skips the optional detailed review. A read-only comparison never edits rules.

### Before editing

1. Identify the target and the exact reference being applied. Record the starting Git state and inspect relevant staged, unstaged and untracked content. Keep the original passages available for comparison without writing copies into the project.
2. Follow actual instruction paths. Include root and nested `AGENTS.md` files, tool instructions, linked guides, contributor or README rules and custom workflow locations. Account for directory scope, tool, precedence, language and inbound links. Follow privacy and access rules for private guides. Keep private evidence private.
3. Separate shared instructions from project additions using history, prior templates and approved decisions where available. Treat uncertain origins as local. Track each local rule's location, effect, exceptions and any wording that must remain exact. Include pre-existing duplicates even if they match the incoming text verbatim.

### Merge shared changes

Install each shared passage once in its intended location. Update proven shared passages in place. Do not omit part of a shared passage because a separately authored local rule says the same thing. Keep both available for review. On subsequent runs, reuse the installed shared passage. Retire superseded shared wording only with evidence of its origin and removal.

Preserve every local rule, including apparent duplicates, until a separately approved cleanup. Do not silently deduplicate by replacing a file or collapsing two clauses.

Keep local restrictions, commands, examples and approved exceptions effective in their original scope. Preserve custom imports and links. Before reducing a tool file to a one-line import, verify that every local instruction remains reachable with the same scope and precedence. Do not promote a tool-specific or nested rule to the entire project. When requirements conflict, leave the affected passage intact, explain the practical difference and ask for the unresolved decision. Complete independent work.

### Verify the changes

Reread the changed files and repeat the [read-only comparison](#compare-the-files-and-the-rules). Compare the findings and working-tree changes directly with the pre-edit inventory, including untracked files and pre-existing edits. Account for every rule as added, modified, preserved or removed. Verify each change against the approved scope, including each approved removal. Check that retained rules still load with the same triggers, scope, precedence and exceptions. Test links, imports, skill links and affected behavior.

If a rule disappeared unexpectedly, lost effect or cannot be accounted for, stop the affected change. Correct only your own unintended edits when safe, preserve user edits and repeat verification. Report unresolved discrepancies and keep installation pending or the update incomplete. A match with the plugin alone cannot prove that local rules survived.

Report only nonempty change categories concisely, using counts for preserved rules when useful. Keep private evidence private. Keep the full inventory available for a separate detailed assessment.

## Resume the conversation

After a current result or verified setup or update, keep the response short. Respect a narrower request and stop after questions, single settings, report-only comparisons, declined changes or unresolved setup. For a specific authorized task already in progress, follow that request without asking for the same approval again.

1. Reuse the verified settings, handoff, Git state and overview. With authorized access also read `project-memory/planned-work.md`. Follow relevant tracker links only within scope. Look up open questions, known issues, architecture, decisions and lessons only as needed. Never assume missing private access means there is no work.
2. Check the recorded revision, tests and working changes against the actual checkout. Distinguish pending local changes, unverified tests and unconfirmed remote state. Prefer unfinished work, then a blocker that needs a decision, then the next agreed unblocked outcome. Respect dependencies and explicit priorities.
3. For a bare run, briefly say where work stopped, mention any material gap and ask one specific question in the conversation language. For example, “We finished sign-in and verified it locally. Shall we add password reset next?” If no next step is supported, ask for the user's priority. For a new project follow [Define the first workflow](../../templates/project/AGENTS.md#define-the-first-workflow). Never start implementation or publish solely from a saved plan, handoff or suggestion.
4. If local rules or populated memory warrant a separate review, mention `agent-workflow:check` once as an optional follow-up, without delaying work or repeating a choice. Skip this for empty records, intermediate results and read-only requests. Both reviews can be requested independently.
