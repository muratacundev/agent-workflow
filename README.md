# agent-workflow

This is how I work with coding agents to turn an idea into a working version. I make the product decisions. The agent builds and verifies the first version, then opens it for me to try. A private handoff lets me pick up where I left off, even with a different agent.

## Run Agent Workflow

[Install the plugin](#install-the-agent-workflow-plugin) once. Open the project folder in a new session. An empty folder such as `notebook` works even before you initialize Git.

- **Codex** — Type `$` and select `agent-workflow:check`.
- **Claude Code** — Run `/agent-workflow:check`.

**Plugin updates, project setup and project updates require separate approval.** To inspect a project without starting or resuming setup, say “Report only. Do not install or edit anything.”

| What `check` finds | What happens |
| --- | --- |
| New plugin version | It shows both versions and asks whether to update the plugin and check the project again. |
| No Agent Workflow installation | It asks whether to start setup and waits for your approval. |
| Incomplete setup | It resumes at the first unfinished step if it can verify your approval for this project. Otherwise it asks whether to continue. |
| Current installation | It gives a short result and offers a detailed review if it finds project-specific rules. |
| Missing or outdated shared rules | It shows the affected files, explains the proposed changes and asks before applying them. |
| Unclear status | It reports what it could verify and clarifies the uncertainty before making changes. |

Use the same command each time. The skill never commits or pushes as part of setup or updates.

### First installation

Before asking about languages or changing anything, the agent [asks in your language](skills/check/SKILL.md#ask-before-first-installation) whether to begin. If you decline or leave the question unanswered, the project stays unchanged. After you agree, setup proceeds as follows.

1. Choose your languages. For example, **“Chat with me in Spanish and use English for the project.”** The workflow instructions and blank templates stay in English.
2. The agent checks both GitHub destinations and asks you to create any missing repository or grant access where needed. Say so if you prefer to start locally. Never share passwords or keys in chat.
3. The agent records the existing rules, creates missing workflow files and merges instructions. It compares the result with the starting state and verifies both repositories before marking setup complete. A [detailed review of local rules](#review-project-rules) is optional.
4. Describe one task for the first user. For example, **“I want to save a note during a meeting and find it when I reopen the app.”**

## Where information lives

The plugin installs the [project instructions](templates/project/) and [private notes](templates/project-internal/) in separate Git repositories. For a new project named `notebook`, setup creates these files.

```text
notebook/                     notebook-internal/
├── AGENTS.md                 ├── AGENTS.md
└── CLAUDE.md                 ├── HANDOFF.md
                              └── PROJECT_DECISIONS.md
```

The main project's [AGENTS.md](templates/project/AGENTS.md) contains the shared instructions, including how to make decisions and push approved work. The private repository lives in a separate sibling folder. Its GitHub visibility must be **Private**.

- [Setup](skills/check/SKILL.md#install-or-resume) takes the project name from the folder. It saves the language preferences, setup status and verification date in the private [handoff](templates/project-internal/HANDOFF.md). Setup and updates leave the project README untouched.
- During the [first conversation](templates/project/AGENTS.md#define-the-first-workflow), the agent records approved rules in [project decisions](templates/project-internal/PROJECT_DECISIONS.md). The handoff captures the latest test and the next task. Contributors without private access can continue with shared documentation.
- Once the [first working version is verified](templates/project/AGENTS.md#verify-the-result), the agent writes `README.md` in the project language. It describes what works and how to install, run and verify it. If the project already has a README, the agent updates only relevant sections and preserves your content.
- [Before pushing](templates/project/AGENTS.md#publish-approved-work), the agent verifies the changes, destination and tests. **A direct request to send the work to GitHub is your approval.** You can limit the request to a specific repository or ask to review the changes first.

## Later sessions

| What I ask | What the agent does |
| --- | --- |
| “Let's pick up where we left off.” | Compares the handoff with the local revision and resumes the open task. |
| “Let's archive notes instead of deleting them.” | Updates the decision, changes the behavior and opens the new version. |
| “Check the connections for both repositories.” | Reports the results without changing settings. |
| “Send these changes to GitHub.” | Checks the changes and pushes them without asking again. |
| “Commit this.” | Creates a local commit and leaves GitHub unchanged. |

## Install the Agent Workflow plugin

This repository is also a plugin marketplace. Install **Agent Workflow** once in each tool you use. Installing the plugin leaves projects unchanged until you run [check](skills/check/SKILL.md). The helper scripts use Git and Python 3.10 or later.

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

Run `agent-workflow:check` in the project. For a standard installation, the skill first [checks the plugin version](skills/check/SKILL.md#check-the-plugin-version) against the public GitHub manifest on `main`. This request sends no project data. If the lookup fails or you ask for a local-only check, the agent reports which installed version it used and leaves the published version unverified.

The skill compares the current Git working tree against the selected plugin, including when invoked from a subdirectory. The report distinguishes local additions from missing or outdated rules. A difference in wording alone does not require an update.

To compare with another version, give the skill that checkout's path and request a read-only comparison. Installation and updates always use the installed plugin version.

### Apply an update

1. **Plugin update.** If a newer version is available, the agent asks whether to update the plugin in the tool you are using. Decline to keep checking against your installed version. If you approve, the agent verifies the new installation and checks the project again. If the tool requires a reload, resume with `check` after reloading.
2. **Project update.** If the project needs changes, the agent shows them and asks separately before [applying the update](skills/check/SKILL.md#apply-an-approved-update). It verifies the result against the same version you reviewed. If the reference changes, it pauses and compares again.

The agent preserves your README, local rules, private records and work in progress. Older projects may contain guides and blank templates in `agent-workflow/`. The skill reviews those files and leaves them in place.

### Review project rules

The skill [compares the rules before and after changes](skills/check/SKILL.md#verify-the-changes). It summarizes additions, modifications, preserved rules and approved removals, omitting empty categories. It flags any rule that disappeared or lost its effect.

If the project has local rules, the agent [asks whether you want a detailed review](skills/check/SKILL.md#offer-a-project-rule-review), even when the workflow is current. The review explains what each rule adds, where it lives and whether the shared workflow already covers it. For example, a requirement to run a specific test suite stays in place even if the workflow already requires tests. Skipping this review leaves all local rules in place.

Only fully covered duplicates qualify for removal. Choose all listed candidates, specific IDs or none. Removing a local rule requires separate approval. The agent verifies the result and reports what remains.

## Maintain the marketplace

Both tools read `.claude-plugin/marketplace.json`. Keep its plugin source set to `./` so the package includes the templates and the single skill in `skills/check/`. Codex loads `skills/` through `.codex-plugin/plugin.json`. Claude Code discovers it by default. Keep both plugin manifests at the same version and bump them together when releasing changes.

For local testing, replace `muratacundev/agent-workflow` in the marketplace commands with the absolute path to this checkout. Test `check` with a new folder, interrupted setup, current and older installations, and a read-only request. The plugin needs no symbolic links. The [shared skill instructions](skills/check/SKILL.md#shared-skills-on-windows) still apply to project-specific skills in `.agents/skills/`.

## Tool support

These files provide instructions for coding agents. Opening a folder alone does not run a program. Launching applications and working with GitHub depend on the tool's permissions.

[Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) reads the root `AGENTS.md`. [Claude Code](https://code.claude.com/docs/en/memory) loads the same instructions through the one-line import in `CLAUDE.md`.

## License

All Agent Workflow code, instructions and templates use the [MIT No Attribution License (MIT-0)](LICENSE). You can use, modify and share them without attribution. Setup leaves your project's licensing unchanged.
