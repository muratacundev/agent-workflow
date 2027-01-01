# Agent Workflow

Agent Workflow is a plugin for Codex and Claude Code. You make the product decisions. The agent builds a working version, verifies it and opens it for you to try. Both tools use the same instructions, a private handoff for the current task and [project memory](#project-memory) for decisions and lessons that should survive across sessions.

One skill, [`agent-workflow:check`](skills/check/SKILL.md), handles setup, checks and updates.

## Requirements

- Codex or Claude Code with plugin support
- Git and Python 3.10 or later for setup and the helper scripts
- Internet access to install the plugin from GitHub. You can set up the project locally and connect its repositories to GitHub later.

## Installation

Install the plugin once in each tool you use. This adds the skill to the tool and leaves your projects unchanged.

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

- **Codex** — Type `$` and select `agent-workflow:check`.
- **Claude Code** — Run `/agent-workflow:check`.

**Plugin updates, project setup and project updates each need separate approval.** The agent may offer a [plugin update](#updates) even in an empty folder.

For a read-only check, add “Report only. Do not install or edit anything.” The agent reports its findings without starting or resuming setup, applying updates or prompting for changes.

### First installation

If the project has no Agent Workflow setup, the agent [asks in your language](skills/check/SKILL.md#ask-before-first-installation) whether to begin. It waits for approval before asking about languages or changing project files.

1. Choose the conversation and project languages. For example, “Chat with me in Spanish and use English for the project.” Shared workflow instructions and blank templates stay in English.
2. Tell the agent if you want to start locally. Otherwise it checks both GitHub destinations and asks you to create missing repositories or grant access if needed. Never share passwords or keys in chat.
3. The agent records the existing rules, creates missing files and merges shared instructions into existing files. It [verifies the changes](skills/check/SKILL.md#verify-the-changes) and both repositories before marking setup complete.

For a **new project**, [describe one task](templates/project/AGENTS.md#define-the-first-workflow) for the first user. For example, “I want to save a note and find it when I reopen the app.” For an **existing project**, the agent resumes the open task.

If setup stops early, run `check` again. The agent [resumes at the first unfinished step](skills/check/SKILL.md#verify-approval-to-resume) if it can verify your approval for this project and scope. Otherwise it asks whether to continue.

### Check an existing project

For a standard GitHub installation, the agent first [compares the installed version](skills/check/SKILL.md#check-the-plugin-version) with the public plugin manifest on `main`. This lookup sends no project data. If it fails or you request a local-only check, the agent uses the installed version and reports that the published version is unverified.

The agent compares the current Git working tree with the selected plugin, even from a subdirectory. It reports missing or outdated rules separately from project-specific additions. Different wording alone does not require an update. If the rules match, you get a short confirmation. If the evidence is unclear, the agent explains the gap before making changes.

To compare against a different checkout, provide its path and request a read-only comparison. Setup and updates always use the installed plugin.

### Updates

1. **Plugin update.** If a newer version is available, the agent shows both versions and asks whether to update the plugin in the current tool. Decline to continue with the installed version. If you approve, the agent verifies the new version and checks the project again. If the tool requires a reload, run `check` after reloading.
2. **Project update.** The agent lists the affected files and asks before [applying the proposed changes](skills/check/SKILL.md#apply-an-approved-update). It verifies the result against the same version you reviewed. If the reference changes, it pauses and compares again.

Setup and updates preserve your project README, local rules, private records and unrelated changes. The agent leaves older workflow guides in place. The skill never commits or pushes.

### Upgrade existing decisions

If your private repository contains `PROJECT_DECISIONS.md`, `check` includes [migration](skills/check/SKILL.md#migrate-project-memory) in the proposed project update. Once approved, the helper renames the original file to `PROJECT_MEMORY.md` and verifies that its bytes match. The agent then organizes the entries, updates references and checks every original detail against the result. If both files exist, the helper stops and preserves both for reconciliation.

### Review project rules

The agent checks which rules were added, changed, preserved or removed and flags any unexpected loss. If it finds project-specific rules, it [offers a detailed review](skills/check/SKILL.md#offer-a-project-rule-review), even when the workflow is current. It skips the question if you already chose or requested only a report.

The review explains what each local rule adds and what would change if you removed it. Only rules fully covered by active shared instructions qualify for removal. You can approve all listed duplicates, select specific ones or keep them all. **Reviewing a rule never authorizes its removal.**

## Project structure

The agent uses the project folder name to identify its private sibling. For a project named `notebook`, a complete setup has the following files in two separate Git repositories. The agent creates only missing files. It writes private notes only after verifying the private repository and your authorization.

```text
notebook/                     notebook-internal/
├── AGENTS.md                 ├── AGENTS.md
└── CLAUDE.md                 ├── HANDOFF.md
                              └── PROJECT_MEMORY.md
```

- In **`notebook/`**, [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) reads [`AGENTS.md`](templates/project/AGENTS.md). [Claude Code](https://code.claude.com/docs/en/memory) loads the same instructions through the `@AGENTS.md` import in [`CLAUDE.md`](templates/project/CLAUDE.md).
- In **`notebook-internal/`**, [`AGENTS.md`](templates/project-internal/AGENTS.md) defines privacy rules. [`HANDOFF.md`](templates/project-internal/HANDOFF.md) records language preferences, setup status, verification date, latest test and next step. [`PROJECT_MEMORY.md`](templates/project-internal/PROJECT_MEMORY.md) holds long-term project knowledge. On GitHub this repository must be **Private**. Contributors without access can still use the shared instructions.

Once the [first working version passes verification](templates/project/AGENTS.md#verify-the-result), the agent writes `notebook/README.md` in the project language using tested setup, launch and verification steps. If a README exists, the agent updates only the relevant sections and preserves your content.

## Project memory

The project's [working instructions](templates/project/AGENTS.md#project-memory) guide memory use during normal work. You don't need to run `check` for each task.

- **Read selectively.** With private access, the agent starts with the handoff, checks the Git state and reads the project overview and headings. It looks up relevant entries when starting a task, changing scope, making a decision or investigating a problem.
- **Keep useful evidence.** The agent records product and technical decisions, preferences, verified lessons and known limitations. It keeps future ideas and open questions separate from approvals. For example, after fixing a checkout bug, it can save the conditions, failed approach and tested solution. The handoff links to the entry.
- **Keep it current.** The agent revises affected entries, resolves open questions and retains useful lessons from fixed issues. Questions and report-only checks leave files unchanged. Each project keeps its own private memory.

With access, `check` inspects the memory structure and links. It can also [review memory](skills/check/SKILL.md#offer-a-memory-review) for stale information, duplicates and conflicts if you choose. A review does not authorize edits.

## Example conversations

| What you ask | What the agent does |
| --- | --- |
| “Let's pick up where we left off.” | Checks the authorized handoff against the working tree and resumes the open task. |
| “Let's archive notes instead of deleting them.” | Records the decision, changes the behavior, verifies that notes survive and opens the new version. |
| “Check the connections for both repositories.” | Reports the results without changing settings. |
| “Commit this.” | Commits locally and leaves GitHub unchanged. |
| “Send these changes to GitHub.” | [Checks the changes, tests and destination](templates/project/AGENTS.md#publish-approved-work), then pushes the agreed work without asking again if the scope is clear and checks pass. |

## Marketplace maintenance

This repository also serves as the plugin marketplace. Both tools use [the marketplace listing](.claude-plugin/marketplace.json). Keep its source set to `./` so the package includes [the skill](skills/check/), [project instructions](templates/project/) and [private templates](templates/project-internal/). When releasing a plugin update, bump the [Codex](.codex-plugin/plugin.json) and [Claude Code](.claude-plugin/plugin.json) manifest versions together.

For local testing, use an isolated tool profile and replace `muratacundev/agent-workflow` in the marketplace command with the absolute path to this checkout. Run `check` in separate sample projects. Test an empty folder, interrupted setup, current and older installations, and a report-only request. Local marketplace installs skip the GitHub version lookup.

## License

All code, instructions and templates use the [MIT No Attribution License (MIT-0)](LICENSE). Setup leaves your project's licensing unchanged.
