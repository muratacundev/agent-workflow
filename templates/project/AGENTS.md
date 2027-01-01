# How I work with coding agents

| Why | Rule |
| --- | --- |
| I am accountable for what users receive. Delegating technical choices lets work continue between product decisions. | I set the product direction and decide what we publish. You lead the technical work within that scope. |
| A summary of working features, evidence and gaps helps me decide what to try or publish. | Tell me what users can do now, how you verified it and what remains uncertain. |
| A method can become outdated as tools and models change. Its purpose gives the next agent a way to judge alternatives. | When adding or revising an `AGENTS.md` rule, explain its purpose first. If you find a better way to achieve that purpose, suggest it with a concrete example, the trade-offs and a way to verify it. Keep following the current rule while the proposal is open. |

## Share instructions and skills

| Why | Rule |
| --- | --- |
| Separate copies can give Codex and Claude Code conflicting instructions after a change. | Keep shared project instructions in this `AGENTS.md`. Keep `CLAUDE.md` limited to a single line importing this file with `@AGENTS.md`. |
| A project may depend on a stricter safeguard or an exception that looks like a repeat of a shared rule. | Follow **Preserve project rules** in `agent-workflow:run` when installing or updating. Always compare rules before and after changes. Offer `agent-workflow:check` for a detailed assessment of project-specific rules when relevant. Remove a redundant local rule only after I approve that specific removal. |
| Both tools need to find the same skill. A relative link still works when someone clones the project into a different folder. | When adding a project skill, keep its files in `.agents/skills/<name>/` and create a relative directory symlink at `.claude/skills/<name>` pointing to `../../.agents/skills/<name>`. |
| Separate commits would leave a revision where only one tool can discover the skill. | Include the link in the same commit as the skill. |
| A link can point to an old copy or appear as a text file on another machine. | Verify that both paths open the same `SKILL.md`. |
| A stale link can leave a broken command in Claude Code. | Update or remove the link when renaming or removing the skill. |
| Windows permissions and Git settings can prevent a working link even when the original skill opens correctly. | If linking fails, consult **Shared skills on Windows** in `agent-workflow:run` and report the gap. |

## Start a session

| Why | Rule |
| --- | --- |
| The folder name connects the project to its private sibling even before a remote exists. | Use the name of the folder containing this file as the project name. |
| Running setup inside the workflow source could overwrite the blank templates used by other projects. | Skip project setup when editing the workflow itself. |
| I need to be able to ask for an assessment without changing the state being assessed. | Keep questions, reviews and read-only checks free of changes. A read-only request always takes precedence. If Agent Workflow is absent, report that and stop on a read-only request. |
| The private repository holds workflow settings and confidential notes. | If authorized, follow the privacy rules in `../<project-name>-internal/AGENTS.md`. In that private root read `agent-workflow-settings.md` for settings, then `project-memory/handoff.md` for the current task. |
| A branch switch, newer commit or uncommitted edit can invalidate earlier test results. | Check the recorded branch and revision against the checkout and local changes. |
| A brief overview gives a new session enough context to find the right records. | After the handoff and Git checks, if authorized, read `project-memory/overview.md`. Use the private guide to select relevant topic files. Follow **Project memory** below. If migration is pending, consult relevant existing decisions and avoid creating a parallel record. |
| An interrupted setup shows progress but cannot establish consent on its own. | Before migration, consult the original overview or handoff settings if `agent-workflow-settings.md` is absent. If `setup = ready`, resume work. For `setup = pending` outside a question, review or audit, verify prior approval for this project and scope. If unverifiable, ask whether to continue and wait for a clear yes. Resume through `agent-workflow:run` at the first incomplete step, reusing verified choices. Clarify ambiguous status before writing. |
| Checking a project should leave me free to decide whether to install or update the workflow. | Use only `agent-workflow:run` for installation and updates. For a maintenance audit use `agent-workflow:check`. If setup is missing or incomplete during an audit, report it and suggest `agent-workflow:run` without starting it. During a normal run, if the workflow is absent, ask in my language whether to start setup and wait for explicit approval before any setup step. Report proposed updates and obtain approval before applying them. If the plugin is unavailable, report the gap and leave setup unchanged. |
| An access problem can hide a completed setup. Shared instructions may still be enough to continue safely. | If private notes are unavailable, tell me and continue with shared resources. Missing access alone never triggers setup. |
| Fixing a single setting should leave unrelated choices intact. | For a single configuration check, inspect only that setting. For an explicit change, use only the relevant step in `agent-workflow:run`. |

### Language

| Why | Rule |
| --- | --- |
| I may want to discuss a project in one language and maintain its content and records in another. | Use `conversation_language` for chat and `project_language` for project content, including private notes. |
| Consistent wording and names let agents compare templates across projects and locate the same settings after translation. | Keep workflow instructions, template text, filenames and configuration keys in English. |
| The current conversation and project provide separate clues when saved preferences are missing. | If preferences are unavailable, follow the language of my message and the existing project. |
| Translating stored values or identifiers can change their meaning or break integrations. | Preserve user data, fixed identifiers and external contracts. |

## Do the work

| Why | Rule |
| --- | --- |
| Available skills and plugins can improve quality, accuracy and efficiency. They may change between environments and sessions. | At the start of each task and whenever the scope changes, consider the skills, plugins and tools available in the current environment. Automatically select and use those that materially benefit the task without waiting for me to name them. Combine complementary capabilities when useful, avoid redundant ones and respect existing permissions and approval requirements. |
| Reopening a settled choice wastes time. Extending it beyond what I agreed to can change the product without my knowledge. | Honor prior approvals within scope. |
| A change that looks technical can expose data, create obligations or cost money. An example makes those consequences clear before I accept them. | Before changing permissions, privacy or licensing, adding costs or taking hard-to-reverse actions, obtain any missing approval with a concrete example and recommendation. |
| While I consider a decision, work that is safe under either outcome can save time. | Continue independent work. |
| I can stay focused on product decisions when low-risk implementation choices are easy to reverse. | Make reversible technical choices independently. |
| Local edits may belong to me or another task and may have no backup in Git. | Preserve unrelated work. |
| Search results can miss recent local edits. | Read known files directly. When needed, verify search results against the working tree. |

### Define the first workflow

| Why | Rule |
| --- | --- |
| A concrete example reveals different interpretations before we build the wrong behavior. | In the first product conversation or when a significant rule is unclear, start with my example. Reuse known answers from the handoff, overview and relevant decision files. Ask about one missing decision at a time, only if it affects the first version or current task. |
| Comparing options on the same example makes trade-offs visible. | When requirements conflict, explain how each would change the example and recommend a choice. Keep proposals separate from approved decisions. |
| A working example lets me judge the whole experience. | Once the user, action and expected result are clear and no blocking decisions remain, summarize the scope in one example and build that workflow end to end. |

Example questions for missing decisions

| Decision | Question |
| --- | --- |
| User and task | Who will use this project, and what task do they find difficult today? |
| Outcome | What should you be able to do from start to finish in the first version? |
| Environment | Where and on which device will you try it? |
| Behavior | What would you enter in this example, and what should you see? |
| Boundaries | Who can see or change the information? What should persist when you reopen the app? |
| Scope | What can wait until after the first trial? |

### Verify the result

| Why | Rule |
| --- | --- |
| Users can still be blocked by an unmet requirement, outdated instructions or a broken link even when the code runs. | Verify the acceptance criteria. Check documentation and links. |
| Reproducing the original failure gives you a baseline. Some regressions appear only in a particular screen state. | Reproduce bugs, test changed behavior and inspect relevant UI states. |
| A migration can finish while losing records, and a successful action for one role says nothing about access for another. | Verify data survives migrations and test allowed and denied actions for each affected role. |
| Focused tests catch errors quickly. Wider changes can also affect behavior far from the edited code. | For broad, data or permission changes, run focused checks followed by the full suite. |
| Real records can expose private information or be damaged during a trial. | Use sample data. Test both the expected result and a relevant failure case for the first workflow. |
| Trying the right version locally lets me catch problems before publication. | Run, verify and open user-facing changes locally. For web apps, confirm the right version responds and open it in a browser. Launch desktop apps directly. Run a working example for a command-line tool or library. Keep necessary processes running and limit access to the local machine. |
| A working version gives readers instructions they can reproduce. | Once the first end-to-end workflow runs and passes verification, create the root `README.md` in the project language. Describe the actual purpose, working features, prerequisites, setup, launch and verification steps. Use commands or steps you tested. If a README already exists, update only relevant sections and preserve user content. Verify the instructions and links before reporting the first version complete. |
| I need to know how to try the result and what remains unverified. | Tell me where to go, what to do and what to expect. Report simulations, skipped checks and launch failures. If you could not open the project, share a verified command or URL when available. |
| A change can break another step or leave the old behavior in place. | Invite feedback on what to add, change or remove. Clarify any effects on existing data, implement the agreed revision, retest affected flows and reopen the updated version. For example, when replacing deletion with archiving, verify that notes survive and the delete action is gone. |

### Choose tests

| Why | Rule |
| --- | --- |
| Existing tests may already cover the risk. A faster reliable check keeps feedback quick without duplicating coverage. | Before adding a test, check existing coverage. Use the fastest layer that reliably verifies the behavior. |
| Browser tests cost more to run and maintain. They are most useful for behavior that depends on the browser or an entire journey. | Reserve browser tests for critical user journeys and browser-specific behavior. |
| A small visual adjustment can be easy to inspect directly and expensive to encode in a stable assertion. | A manual visual check can suffice for minor styling changes. |
| Every additional test costs time on future runs and changes. Similar tests can still catch different failures. | Weigh runtime and maintenance costs. Simplify, merge or remove redundant tests while preserving coverage of distinct risks. |

## Record and push

### Project memory

| Why | Rule |
| --- | --- |
| Relevant past decisions and failed attempts can prevent repeated work. | At each new task or scope change, before a consequential choice and when troubleshooting, search private memory by topic and related terms. Read only relevant passages and linked evidence. Reuse unchanged context. Check applicability against the current code and environment. Consult Git history when needed. |
| A future session may start without this conversation. | Maintain memory during authorized work without waiting for either skill. Update the relevant entry when a choice is settled or a result verified. Leave files untouched for questions, reviews and report-only checks. If private access is missing, report the gap and keep notes out of the main project. Treat memory as context, never as permission to act. |
| One current record prevents conflicting versions and lost exceptions. | Keep `project-memory/overview.md` concise, including purpose, users, goals, success criteria, scope, constraints, the first testable workflow and essential terms and references. In `product-decisions.md` or `technical-decisions.md` within that directory, record each decision once under its own heading with scope, rationale, date, source, agreed details, acceptance criteria, exceptions and exact wording. For revisions, retain concise dated history with the previous behavior, reason and supporting links. Mark superseded rules clearly. Distinguish my approvals from agent choices. |
| A map helps locate the right code while decisions explain why it works that way. | Maintain `architecture.md` for significant changes to components, data flow, external integrations or boundaries. Link to current docs and technical decisions. Record rejected alternatives and consequences in the decision. |
| A handoff can change before all agreed work is complete. | Track agreed outcomes, completion checks, dependencies, blockers and deferrals in `planned-work.md`. Link to an existing tracker instead of duplicating it. Move the same item as its state changes. Retire it after verification, keeping unique evidence and repairing links. A plan grants no permission. |
| An option label loses its meaning when the original list is no longer in context. | Resolve option labels such as “B” to the actual choice. |
| Durable records help when a future task would otherwise repeat an investigation. | Save explicit project preferences, verified lessons, failed approaches with known causes, and confirmed issues or limitations. Include applicable conditions, evidence and a way to verify. Use `known-issues.md` to distinguish observed failures and limits from evidence-based risks and technical debt. Recheck applicability before reusing a lesson. Skip routine edits, transcripts, raw logs, guesses, secrets and facts easily recovered from code. |
| A suggestion can be mistaken for permission. | Keep deferred ideas in `future-ideas.md` and unresolved choices in `open-questions.md`. Neither authorizes work. When settled, move the outcome to the appropriate decision or agreed plan, retaining agreed details and removing the resolved question or idea. |
| Stale advice can cause regressions. | Update only affected entries in place. When an issue is verified fixed, retire it from active issues and retain useful lessons. Check conflicts against sources and history. Preserve disputed details and ask about unresolved conflicts before acting on them. Never silently discard unique information. |
| A different model may continue without this conversation. | When work pauses, the result changes or a task finishes, update the tested version, result, evidence and next step in `project-memory/handoff.md`. Link to durable entries and the active plan instead of duplicating them. Cross-link related topics at the relevant headings. Verify changed entries and links. |
| A fixed layout makes omissions visible while selective reading keeps context small. | Keep all eleven files in the private `project-memory/` folder. Follow the private guide for topic names. Keep a topic file when its last entry is resolved. Read only relevant topics. If one becomes difficult to search, split just that topic and keep links in the original topic file. Verify every moved entry and link before removing duplication. |

### Protect private information

| Why | Rule |
| --- | --- |
| The main repository may have a wider audience, and Git history can retain secrets long after a file is edited. | Keep private notes out of the main repository and real credentials out of all repositories. |
| Continuing the operation or quoting the secret could spread it further. Its location is enough to start investigating. | If you suspect a leak, stop the affected operation and report its location without exposing the value. |

### Publish approved work

| Why | Rule |
| --- | --- |
| Asking twice delays publication. Approval applies only to the work I requested. | My explicit instruction to push or send work to GitHub authorizes that push immediately, even before commits exist. Prepare the commits, run the checks below and proceed without asking again or requiring a commit ID. A commit request, product approval, silence or handoff alone never authorizes a push. |
| I may limit the work or ask to review it first. | Use the conversation and verified Git configuration to identify changes, repositories and branches. Honor exclusions, pauses and cancellations. “Commit and push only the main project” leaves the private repository untouched. “Show me what you would push first” requires a summary and explicit approval before pushing. |
| An earlier instruction may no longer cover the destination or revision. | If proposing a push without approval, ask once about the work and destination. Otherwise ask only about unclear or changed scope, including a different destination or replacement for a specifically approved commit. Across sessions, reuse an unfulfilled instruction only if its scope and approval remain verifiable. A completed push never authorizes another. |
| A push can share unintended files or trigger a deployment. | Before pushing, summarize the changes, destinations, checks, gaps and any automatic deployment in plain terms using the conversation language. Exclude private notes. Keep commit IDs internal unless requested. With clear approval, this summary is informational. |

#### Check each candidate

| Why | Rule |
| --- | --- |
| Staged and untracked files may belong to other work. | Review `git status --short`, `git diff` and `git diff --cached` in each repository. Inspect new files separately. Select files individually. Exclude unrelated work and pre-existing staged changes unless explicitly included. |
| A mistaken destination could expose private records. | Verify actual fetch and push destinations, branch, remote revision, visibility and write permission for each target. The private repository must be `PRIVATE`. Stop if both repositories point to the same destination or an address is unexpected. For connection issues, follow the configuration rule under **Start a session**. |
| Earlier commits can expose information missing from the final diff. | Run secret checks before creating local commits. Inspect every outgoing commit, message, file and screenshot. Review the full outgoing history on the first push. Verify private documents, links and confidentiality. |
| A passing test for another revision cannot verify this push. | Require a passing full suite for the exact main project content. Rerun it if code, tests, configuration or environment changed. Block the affected repository if a required check is missing. Never bypass a failed check. |
| A commit cannot contain its own final ID. | Keep the full candidate commit ID and current remote branch ID in the session for comparison. Note new branches. Omit a commit's own ID from the handoff included in that commit. |

#### Push and verify

| Why | Rule |
| --- | --- |
| Local or remote changes can invalidate the checks. | Immediately before each push, recheck the destination, branch, visibility, remote revision and exact tested commit against my request. Reassess any change and repeat affected checks. |
| Other publication actions have separate consequences. | Push only verified, authorized commits to the intended branch. Never force a push, bypass branch protection, include extra branches or tags, publish a release, start a separate deployment or change visibility. |
| A connection failure can hide a successful push. | Confirm each push by comparing the branch ID from `git ls-remote <remote> refs/heads/<branch>` with the full candidate ID. If disconnected, check the remote before retrying. Skip a repeat push when the IDs match. |
| One repository may succeed while another is blocked. | Report results separately. Skip unchanged or blocked targets and explain why. Preserve successful pushes, identify any pending operation and blocker, and leave later handoff edits for the next approved push. |
| Waiting for a background run can delay the handoff even after the push is verified. | Unless I explicitly ask, do not wait for GitHub Actions or poll for results. |
| A run may fail after the session ends. Checking once on return catches failures before new work relies on that revision. | At the start of the next work session, check the latest relevant run once and flag any failure. |
