# Agent Workflow

Agent Workflow is a plugin for Codex and Claude Code. You make the product decisions. The agent builds a working version, verifies it and opens it for you to try. Both tools use the same instructions, a private handoff for the current task and [project memory](#project-memory) for decisions and lessons that should survive across sessions.

Choose the skill for your goal.

| Skill | Use it to |
| --- | --- |
| [`agent-workflow:run`](skills/run/SKILL.md) | Install or update the workflow with approval, review progress and suggest where to resume. |
| [`agent-workflow:check`](skills/check/SKILL.md) | Audit an existing project's configuration, rules, memory and context usage. Review proposed fixes before approving any edits. |

## Requirements

- Codex or Claude Code with plugin support
- Git and Python 3.10 or later for setup and the helper scripts
- Internet access to install the plugin from GitHub. You can set up the project locally and connect its repositories to GitHub later.

## Installation

Install the plugin once in each tool you use. This adds both skills to the tool and leaves your projects unchanged.

### Codex

If your **Plugins** menu includes **Add marketplace**, enter `muratacundev/agent-workflow` there and install **Agent Workflow**. You can also run these commands in a terminal with Codex CLI installed.

```sh
codex plugin marketplace add muratacundev/agent-workflow
codex plugin add agent-workflow@agent-workflow
```

### Claude Code

Run these commands one at a time in a Claude Code terminal session.

```text
/plugin marketplace add muratacundev/agent-workflow
/plugin install agent-workflow@agent-workflow
```

In Claude Code 2.1.339 and later, the second command installs the plugin at [user scope](https://code.claude.com/docs/en/plugins/install). If your version prompts for a scope, choose **User** to use the plugin across projects.

## Usage

Start a new session in your project folder. An empty folder works even before you initialize Git.

- **Codex** — Type `$` and select `agent-workflow:run` or `agent-workflow:check`.
- **Claude Code** — Run `/agent-workflow:run` or `/agent-workflow:check`.

Start with `run` in a new project. For a maintenance review use `check`. If the structure is absent or incompatible, `check` points you to `run` without starting it. Only `run` compares releases and workflow templates.

**Plugin updates, project setup and project updates each need separate approval.** The `run` skill may offer a [plugin update](#updates) even in an empty folder.

For a read-only check, add “Report only. Do not install or edit anything.” The agent reports its findings without starting or resuming setup, applying updates or prompting for changes.

### First installation

If the project has no Agent Workflow setup, `run` [asks in your language](skills/run/SKILL.md#ask-before-first-installation) whether to begin. It waits for approval before asking about languages or changing project files.

1. Choose the conversation and project languages. For example, “Chat with me in Spanish and use English for the project.” Shared workflow instructions and blank templates stay in English.
2. Tell the agent if you want to start locally. Otherwise it checks both GitHub destinations and asks you to create missing repositories or grant access if needed. Never share passwords or keys in chat.
3. The agent records the existing rules, creates missing files and merges shared instructions into existing files. It [verifies the changes](skills/run/SKILL.md#verify-the-changes) and both repositories before marking setup complete.

For a **new project**, [describe one task](templates/project/AGENTS.md#define-the-first-workflow) for the first user. For example, “I want to save a note and find it when I reopen the app.” For an **existing project**, the agent suggests where to resume or follows your explicit task.

If setup stops early, invoke `run` again. The agent [resumes at the first unfinished step](skills/run/SKILL.md#verify-approval-to-resume) if it can verify your approval for this project and scope. Otherwise it asks whether to continue.

### Run an existing project

For a standard GitHub installation, the agent first [compares the installed version](skills/run/SKILL.md#check-the-plugin-version) with the public plugin manifest on `main`. This lookup sends no project data. If it fails or you request a local-only check, the agent uses the installed version and reports that the published version is unverified.

The agent compares the current Git working tree with the selected plugin, even from a subdirectory. It reports missing or outdated rules separately from project-specific additions. Different wording alone does not require an update. If the rules match, the agent [checks where work stopped](skills/run/SKILL.md#resume-the-conversation) and proposes one next step. A saved plan alone never authorizes work. If the evidence is unclear, the agent explains the gap before making changes.

To compare against a different checkout, provide its path and request a read-only comparison. Setup and updates always use the installed plugin.

### Updates

1. **Plugin update.** If a newer version is available, the agent shows both versions and asks whether to update the plugin in the current tool. Decline to continue with the installed version. If you approve, the agent verifies the new version and checks the project again. If the tool requires a reload, invoke `run` after reloading.
2. **Project update.** The agent lists the affected files and asks before [applying the proposed changes](skills/run/SKILL.md#apply-an-approved-update). It verifies the result against the same version you reviewed. If the reference changes, it pauses and compares again.

Setup and updates preserve your project README, local rules, private records and unrelated changes. The agent leaves older workflow guides in place. Neither skill commits or pushes.

### Upgrade existing project memory

For older projects, `run` proposes [migrating private records](skills/run/SKILL.md#migrate-project-memory) as part of the project update. With approval, the helper moves existing settings from `project-memory/overview.md` or the older `HANDOFF.md` into `agent-workflow-settings.md` at the private repository root. It also splits a legacy `PROJECT_MEMORY.md` or `PROJECT_DECISIONS.md` by topic when present. It checks the new files and rechecks the original content before removing the former paths. If both long-term files exist, settings conflict or layouts overlap, it stops without overwriting anything. The agent verifies the settings, custom sections, entries and links against the original records.

When upgrading from nine memory files, `run` checks for previous or moved records and adds missing `architecture.md` and `planned-work.md` templates with approval. Existing files retain their content, including custom topics.

### Audit an existing project

`check` inspects the working environment, Git and GitHub configuration, project-specific rules and all accessible memory topics. It respects local-only work and reports unavailable evidence separately. It performs no plugin version lookup or migration. Ask for a narrower review to inspect just one area.

The [context review](skills/check/SKILL.md#review-token-use) identifies repeated text, stale handoffs, large logs and unnecessary reads. The agent explains how often each passage loads and proposes safe reductions. It uses lines or characters when exact model-specific token counts are unavailable. The report highlights actionable findings and gaps. Memory fixes require approval of the proposed changes.

### Review project rules

`run` checks which rules were added, changed, preserved or removed and flags any unexpected loss. `check` assesses local rules during the audit. Ask for a [detailed review](skills/check/SKILL.md#detailed-review) for the full inventory. The agent also shows it before proposing duplicate rule removals.

The review explains what each local rule adds and what would change if you removed it. Only rules fully covered by active shared instructions qualify for removal. You can approve all listed duplicates, select specific ones or keep them all. **Reviewing a rule never authorizes its removal.**

## Project structure

The agent uses the project folder name to identify its private sibling. For a project named `notebook`, a complete setup has the following files in two separate Git repositories. The agent creates only missing files. It writes private notes only after verifying the private repository and your authorization.

```text
notebook/                     notebook-internal/
├── AGENTS.md                 ├── AGENTS.md
└── CLAUDE.md                 ├── agent-workflow-settings.md
                              └── project-memory/
                                  ├── handoff.md
                                  ├── overview.md
                                  ├── architecture.md
                                  ├── planned-work.md
                                  ├── product-decisions.md
                                  ├── technical-decisions.md
                                  ├── preferences.md
                                  ├── lessons-learned.md
                                  ├── known-issues.md
                                  ├── future-ideas.md
                                  └── open-questions.md
```

- In **`notebook/`**, [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) reads [`AGENTS.md`](templates/project/AGENTS.md). [Claude Code](https://code.claude.com/docs/en/memory) loads the same instructions through the `@AGENTS.md` import in [`CLAUDE.md`](templates/project/CLAUDE.md).
- In **`notebook-internal/`**, [`AGENTS.md`](templates/project-internal/AGENTS.md) defines privacy rules and how to maintain memory. On GitHub this repository must be **Private**. Contributors without access can still use the shared instructions.

Once the [first working version passes verification](templates/project/AGENTS.md#verify-the-result), the agent writes `notebook/README.md` in the project language using tested setup, launch and verification steps. If a README exists, the agent updates only the relevant sections and preserves your content.

## Project memory

The project's [working instructions](templates/project/AGENTS.md#project-memory) guide memory use during normal work. You don't need to invoke `run` for each task.

The private root file [`agent-workflow-settings.md`](templates/project-internal/agent-workflow-settings.md) stores the setup status (`setup`), verification date (`setup_verified_on`), chat language (`conversation_language`) and project language (`project_language`).

Setup creates all eleven files in [`project-memory/`](templates/project-internal/project-memory/). With private access, the agent checks the workflow settings and then reads two memory files.

- [`handoff.md`](templates/project-internal/project-memory/handoff.md) records the current task, tested revision, latest results, remaining gaps and next step.
- [`overview.md`](templates/project-internal/project-memory/overview.md) describes the project’s purpose, users, goals, scope, constraints, first testable workflow, key terms and references.

A normal `run` also checks [`planned-work.md`](templates/project-internal/project-memory/planned-work.md) for the current milestone, agreed tasks, blockers and deferrals. Link to an existing tracker to avoid duplicate plans. [`architecture.md`](templates/project-internal/project-memory/architecture.md) maps components, data flow, integrations and boundaries. Technical decisions explain why those choices were made.

All nine [topic files](templates/project-internal/AGENTS.md#project-memory-files) stay in place even when empty. A missing file is a reason to check for lost or moved records.

- **Read selectively.** After checking the handoff, Git state and overview, the agent consults only relevant topic files when starting a task, changing scope, making a decision or investigating a problem.
- **Keep useful evidence.** The agent records product and technical decisions, preferences, verified lessons, confirmed issues and limitations. It distinguishes risks and technical debt from observed defects. It keeps future ideas and open questions separate from approvals. For example, after fixing a checkout bug, it can save the conditions, failed approach and tested solution. The handoff links to the entry.
- **Keep it current.** The agent revises affected entries, resolves open questions and retains useful lessons from fixed issues. Questions and report-only checks leave files unchanged. Each project keeps its own private memory.

With access, `check` [reviews memory](skills/check/SKILL.md#review-memory) for stale information, duplicates, misplaced entries, broken references and conflicts. A review does not authorize edits.

## Example conversations

| What you ask | What the agent does |
| --- | --- |
| “Let's pick up where we left off.” | Checks the authorized handoff against the working tree and resumes the open task. |
| “Let's archive notes instead of deleting them.” | Records the decision, changes the behavior, verifies that notes survive and opens the new version. |
| “Check the connections for both repositories.” | Reports the results without changing settings. |
| “Commit this.” | Commits locally and leaves GitHub unchanged. |
| “Send these changes to GitHub.” | [Checks the changes, tests and destination](templates/project/AGENTS.md#publish-approved-work), then pushes the agreed work without asking again if the scope is clear and checks pass. |

## Marketplace maintenance

This repository also serves as the plugin marketplace. Both tools use [the marketplace listing](.claude-plugin/marketplace.json). Keep its source set to `./` so the package includes [both skills](skills/), [project instructions](templates/project/) and [private templates](templates/project-internal/). When releasing a plugin update, bump the [Codex](.codex-plugin/plugin.json) and [Claude Code](.claude-plugin/plugin.json) manifest versions together.

For local testing, use an isolated tool profile and replace `muratacundev/agent-workflow` in the marketplace command with the absolute path to this checkout. Test `run` and `check` in separate sample projects. Test an empty folder, interrupted setup, current and older installations, and a report-only request. Local marketplace installs skip the GitHub version lookup.

## License

All code, instructions and templates use the [MIT No Attribution License (MIT-0)](LICENSE). Setup leaves your project's licensing unchanged.
