<!-- agent-workflow:starter-readme -->
# agent-workflow

This is how I work with coding agents to turn an idea into a working version. I make the product decisions. The agent builds and verifies the first version, then opens it for me to try. A private handoff lets me pick up where I left off, even with a different agent.

## Start a project

1. Extract the archive. Create a folder for your project, such as `notebook`. Copy the files and the `agent-workflow/` directory directly into it. You should see `notebook/AGENTS.md`. Leave the template's `.git` directory behind and preserve existing files.
2. Open `notebook` in your coding tool and say **“Let's get started.”** If the tool does not load project instructions automatically, say **“Read and follow AGENTS.md in the project root.”**
3. Choose your languages. For example, **“Chat with me in Spanish and use English for the project.”** This sets the language of the interface, code, private notes, documentation and GitHub messages. The workflow guides and blank templates stay in English.
4. The agent checks both GitHub destinations and asks you to create any missing repository or grant access where needed. Say so if you prefer to start locally. Never share passwords or keys in chat.
5. Describe one task for the first user. For example, **“I want to save a note during a meeting and find it when I reopen the app.”** The agent asks only the questions that affect the first trial and then builds the workflow.

If you kept an existing README, start with **“Run initial setup for this project.”**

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
- [Before pushing](agent-workflow/push.md), the agent shows the destination, revision, files and test results for each repository. **One approval covers the list shown.** You can also approve a single repository.

## Later sessions

| What I ask | What the agent does |
| --- | --- |
| “Let's pick up where we left off.” | Compares the handoff with the local revision and resumes the open task. |
| “Let's archive notes instead of deleting them.” | Updates the decision, changes the behavior and opens the new version. |
| “Check the connections for both repositories.” | Reports the results without changing settings. |
| “We're ready to push.” | Lists the candidate revisions and waits for approval. |

## Check an existing project

Open the project you want to check. Run the audit from anywhere in its Git working tree. The skill compares only that project with the local `agent-workflow` checkout and reports differences without editing files. Running it in the reference repository stops the audit without checking other projects.

| Tool | Command |
| --- | --- |
| Codex | `$audit-agent-workflow` |
| Claude Code | `/audit-agent-workflow` |

These commands require the skill to be available in your project. If it only exists in a sibling checkout, ask your agent to **“Follow `../agent-workflow/.agents/skills/audit-agent-workflow/SKILL.md` to audit this repository.”** Keep the working directory in your project.

For the file comparison alone, run `python ../agent-workflow/.agents/skills/audit-agent-workflow/scripts/compare.py` from your project root. If the reference is elsewhere, use the full path to its script. You can also select a reference checkout with `--reference <path>`.

[Claude Code](https://code.claude.com/docs/en/skills) uses the same skill through a relative symbolic link in `.claude/skills/`. On Windows, check [symbolic link support](agent-workflow/setup.md#shared-skills-on-windows) before cloning.

## Tool support

These files provide instructions for coding agents. Opening a folder alone does not run a program. Launching applications and working with GitHub depend on the tool's permissions.

[Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) reads the root `AGENTS.md`. [Claude Code](https://code.claude.com/docs/en/memory) loads the same instructions through the one-line import in `CLAUDE.md`.
