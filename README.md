<!-- agent-workflow:starter-readme -->
# agent-workflow

This is how I work with coding agents to turn an idea into a working version. I make the product decisions. The agent builds and verifies the first version, then opens it for me to try. A private handoff lets me pick up where I left off, even with a different agent.

## Start a project

1. [Install the plugin](#install-the-agent-workflow-plugin) once. Open your project's folder in a new session. An empty folder such as `notebook` works even before you initialize Git.
2. In Codex, type `$` and select `agent-workflow:setup`. In Claude Code, run `/agent-workflow:setup`.
3. Choose your languages. For example, **“Chat with me in Spanish and use English for the project.”** The workflow guides and blank templates stay in English.
4. The agent checks both GitHub destinations and asks you to create any missing repository or grant access where needed. Say so if you prefer to start locally. Never share passwords or keys in chat.
5. Once setup is verified, describe one task for the first user. For example, **“I want to save a note during a meeting and find it when I reopen the app.”**

Setup creates missing workflow files and keeps private notes in a separate sibling repository. In an existing project, it merges the shared instructions with your own and [reviews local rules](#review-project-rules) with you. Run the same skill to resume an interrupted setup. A completed setup stays in place. Setup does not commit or push.

During installation, `setup` runs `check` before changing an existing project, after installation and again after removing any duplicates you approve. Each installation check uses the workflow version being installed.

If the workflow is already installed, `setup` runs [a read-only check](#check-an-existing-project) and stops when the rules are current. If shared rules are missing or outdated, it shows the proposed changes and asks before running [`update`](#update-an-existing-workflow). Removing redundant local rules still requires separate approval.

### Manual setup

Without the plugin, copy `AGENTS.md`, `CLAUDE.md`, `README.md` and the `agent-workflow/` directory from this repository into your project root. Preserve existing files. Leave the plugin’s `skills/` directory and hidden directories behind. Ask the agent to **“Read AGENTS.md and run initial setup for this project.”** Continue from step 3 above.

## Where information lives

```text
notebook/                     notebook-internal/
├── AGENTS.md                 ├── AGENTS.md
├── CLAUDE.md                 ├── HANDOFF.md
├── README.md                 └── PROJECT_DECISIONS.md
└── agent-workflow/
```

The main project contains the [shared instructions](AGENTS.md) and [blank templates](agent-workflow/templates/). The private repository lives in a separate sibling folder. Its GitHub visibility must be **Private**.

- [Setup](agent-workflow/setup.md) takes the project name from the folder. It saves the language preferences, setup status and verification date in the private [handoff](agent-workflow/templates/HANDOFF.md.template). Once the record is verified, the agent removes the starter marker from the project copy of this README.
- During the [first conversation](agent-workflow/decisions.md), the agent records approved rules in [project decisions](agent-workflow/templates/PROJECT_DECISIONS.md.template). The handoff captures the latest test and the next task. Contributors without private access can continue with shared documentation.
- [Before pushing](agent-workflow/push.md), the agent verifies the changes, destination and tests. **A direct request to send the work to GitHub is your approval.** You can limit the request to a specific repository or ask to review the changes first.

## Later sessions

| What I ask | What the agent does |
| --- | --- |
| “Let's pick up where we left off.” | Compares the handoff with the local revision and resumes the open task. |
| “Let's archive notes instead of deleting them.” | Updates the decision, changes the behavior and opens the new version. |
| “Check the connections for both repositories.” | Reports the results without changing settings. |
| “Send these changes to GitHub.” | Checks the changes and pushes them without asking again. |
| “Commit this.” | Creates a local commit and leaves GitHub unchanged. |

## Install the Agent Workflow plugin

This repository is also a plugin marketplace. Install **Agent Workflow** once in each tool you use. The plugin includes three skills, the guides and blank templates. Installing the plugin leaves projects unchanged. No other plugins are required. The helper scripts use Git and Python 3.10 or later.

| Task | Codex skill picker | Claude Code |
| --- | --- | --- |
| Install, resume or check an existing installation | `agent-workflow:setup` | `/agent-workflow:setup` |
| Compare without editing | `agent-workflow:check` | `/agent-workflow:check` |
| Update an existing workflow | `agent-workflow:update` | `/agent-workflow:update` |

### Codex

In **Plugins**, choose **Add marketplace**, enter `muratacundev/agent-workflow`, then select **Agent Workflow** and install it. You can also use the CLI.

```sh
codex plugin marketplace add muratacundev/agent-workflow
codex plugin add agent-workflow@agent-workflow
```

### Claude Code

Run these commands in Claude Code. Choose user scope to make the plugin available across projects.

```text
/plugin marketplace add muratacundev/agent-workflow
/plugin install agent-workflow@agent-workflow
```

## Check an existing project

Start a new session in the Git project you want to check. In Codex, type `$` and select `agent-workflow:check`. In Claude Code, run `/agent-workflow:check`.

The `check` skill reports missing, outdated and project-specific rules without editing files. It checks only the current Git working tree, even when started in a subdirectory. Running it inside the reference repository stops the check.

The skill uses an explicit reference path if you supply one, then looks for an `agent-workflow` checkout beside your project. Otherwise it uses the installed plugin's rules. Update the plugin to pick up newer bundled rules. The file comparison helper uses Git and Python 3.10 or later.

For a local file comparison without the plugin, run `python ../agent-workflow/skills/check/scripts/compare.py` from your project root. If the reference is elsewhere, use the full script path and pass `--reference <path>`.

## Update an existing workflow

In the project you want to update, select `agent-workflow:update` in Codex or run `/agent-workflow:update` in Claude Code. It uses the same reference selection as `check`. If you rely on the bundled rules, update the plugin first to get the latest published version.

The agent merges changes to shared instructions, guides, templates and imports while preserving your local rules and work in progress. It checks the result and reports any unresolved conflicts. Running `update` does not reinstall the project, commit or push.

### Review project rules

Both `setup` and `update` [review local rules](agent-workflow/project-rules.md) with you. The report explains what each rule adds, where it lives and whether the shared workflow already covers it. For example, a requirement to run a specific test suite stays in place even if the workflow already requires tests.

Only fully covered duplicates qualify for removal. Choose all listed candidates, specific IDs or none. The agent keeps every local rule until you approve its removal, then verifies the result and reports what remains.

## Maintain the marketplace

Both tools read the same catalog at `.claude-plugin/marketplace.json`. Keep its plugin source set to `./` so it includes the guides and templates alongside the skills.

Keep the plugin skills in `skills/` at the repository root. Codex loads this directory through `.codex-plugin/plugin.json`. Claude Code discovers it by default. Keep the versions in `.codex-plugin/plugin.json` and `.claude-plugin/plugin.json` in sync and bump both when releasing changes to skills or bundled rules.

For local testing, replace `muratacundev/agent-workflow` in the marketplace commands with the absolute path to this checkout. Install the plugin from that local marketplace to test `check`, `setup` and `update`. The plugin needs no symbolic links. The [shared skill instructions](agent-workflow/setup.md#shared-skills-on-windows) still apply to project-specific skills in `.agents/skills/`.

## Tool support

These files provide instructions for coding agents. Opening a folder alone does not run a program. Launching applications and working with GitHub depend on the tool's permissions.

[Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) reads the root `AGENTS.md`. [Claude Code](https://code.claude.com/docs/en/memory) loads the same instructions through the one-line import in `CLAUDE.md`.
