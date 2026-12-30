# How I work with coding agents

| Why | Rule |
| --- | --- |
| I am accountable for what users receive. Delegating technical choices lets work continue between product decisions. | I set the product direction and decide what we publish. You lead the technical work within that scope. |
| A summary of working features, evidence and gaps helps me decide what to try or publish. | Tell me what users can do now, how you verified it and what remains uncertain. |
| A method can become outdated as tools and models change. Its purpose gives the next agent a way to judge alternatives. | When adding or revising an `AGENTS.md` rule, explain its purpose first. If you find a better way to achieve that purpose, suggest it with a concrete example, the trade-offs and a way to verify it. Keep following the current rule while the proposal is open. |

## Share instructions and skills

| Why | Rule |
| --- | --- |
| Separate copies can give Codex and Claude Code conflicting instructions after a change. | Maintain shared workflow instructions only in this `AGENTS.md` and the guides it links to. Keep `CLAUDE.md` limited to a single line importing this file with `@AGENTS.md`. |
| A project may depend on a stricter safeguard or an exception that looks like a repeat of a shared rule. | When installing or updating Agent Workflow, [preserve and review project rules](agent-workflow/project-rules.md). Remove a redundant local rule only after I approve that specific removal. |
| Both tools need to find the same skill. A relative link still works when someone clones the project into a different folder. | When adding a project skill, keep its files in `.agents/skills/<name>/` and create a relative directory symlink at `.claude/skills/<name>` pointing to `../../.agents/skills/<name>`. |
| Separate commits would leave a revision where only one tool can discover the skill. | Include the link in the same commit as the skill. |
| A link can point to an old copy or appear as a text file on another machine. | Verify that both paths open the same `SKILL.md`. |
| A stale link can leave a broken command in Claude Code. | Update or remove the link when renaming or removing the skill. |
| Windows permissions and Git settings can prevent a working link even when the original skill opens correctly. | If linking fails, follow the [setup guide](agent-workflow/setup.md#shared-skills-on-windows) and report the gap. |

## Start a session

| Why | Rule |
| --- | --- |
| The folder name connects the project to its private sibling even before a remote exists. | Use the name of the folder containing this file as the project name. |
| The workflow repository itself carries the starter marker. Running setup there could turn the shared template into a project. | Skip project setup when editing the workflow itself. |
| I need to be able to ask for an assessment without changing the state being assessed. | If I only ask a question or request a review or check, leave files and settings unchanged. |
| The handoff records where work stopped and which choices were already made. It may also contain confidential information. | If authorized, follow the privacy rules in the matching sibling folder `../<project-name>-internal/` and read `HANDOFF.md` first. |
| A branch switch, newer commit or uncommitted edit can invalidate earlier test results. | Check the recorded branch and revision against the checkout and local changes. |
| Limiting the review to decisions that affect the task protects private details and saves context for current work. | Read only relevant decisions and consult their history as needed. |
| Restarting setup can repeat questions or disturb settings that were already verified. | If `setup = ready`, resume work. If `setup = pending`, continue [setup](agent-workflow/setup.md) from the first incomplete step. |
| The first line distinguishes a fresh starter from an existing project without interpreting ordinary README text as a setup request. | If the status is unknown, check only the first line of the root `README.md`. Start setup for a new copy marked `<!-- agent-workflow:starter-readme -->` or when I explicitly request it. |
| An access problem can hide a completed setup. Shared instructions may still be enough to continue safely. | If private notes are unavailable, tell me and continue with shared resources. Missing access alone never triggers setup. |
| Fixing a single setting should leave unrelated choices intact. | For configuration issues, checks or changes, use only the relevant setup step. |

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
| A concrete user example can reveal different interpretations of a requirement before we build the wrong behavior. | Use the [decision guide](agent-workflow/decisions.md) for the first product conversation or when a significant rule is unclear. |
| Reopening a settled choice wastes time. Extending it beyond what I agreed to can change the product without my knowledge. | Honor prior approvals within scope. |
| A change that looks technical can expose data, create obligations or cost money. An example makes those consequences clear before I accept them. | Before changing permissions, privacy or licensing, adding costs or taking hard-to-reverse actions, obtain any missing approval with a concrete example and recommendation. |
| While I consider a decision, work that is safe under either outcome can save time. | Continue independent work. |
| I can stay focused on product decisions when low-risk implementation choices are easy to reverse. | Make reversible technical choices independently. |
| Local edits may belong to me or another task and may have no backup in Git. | Preserve unrelated work. |
| Search results can miss recent local edits. | Read known files directly. When needed, verify search results against the working tree. |

### Verify the result

| Why | Rule |
| --- | --- |
| Users can still be blocked by an unmet requirement, outdated instructions or a broken link even when the code runs. | Verify the acceptance criteria. Check documentation and links. |
| Reproducing the original failure gives you a baseline. Some regressions appear only in a particular screen state. | Reproduce bugs, test changed behavior and inspect relevant UI states. |
| A migration can finish while losing records, and a successful action for one role says nothing about access for another. | Verify data survives migrations and test allowed and denied actions for each affected role. |
| Focused tests catch errors quickly. Wider changes can also affect behavior far from the edited code. | For broad, data or permission changes, run focused checks followed by the full suite. |
| Real records can expose private information or be damaged during a trial. | Use sample data. |
| Trying the change locally lets me catch problems in the real workflow before publication. | Run, verify and open user-facing changes locally for me to try. |
| A fix for one example can break a previously working step in the same flow. | Retest affected flows after feedback. |
| A simulation or an untested path gives me less confidence than a successful run in the intended environment. | Report simulations, skipped checks and anything you could not launch. |

### Choose tests

| Why | Rule |
| --- | --- |
| Existing tests may already cover the risk. A faster reliable check keeps feedback quick without duplicating coverage. | Before adding a test, check existing coverage. Use the fastest layer that reliably verifies the behavior. |
| Browser tests cost more to run and maintain. They are most useful for behavior that depends on the browser or an entire journey. | Reserve browser tests for critical user journeys and browser-specific behavior. |
| A small visual adjustment can be easy to inspect directly and expensive to encode in a stable assertion. | A manual visual check can suffice for minor styling changes. |
| Every additional test costs time on future runs and changes. Similar tests can still catch different failures. | Weigh runtime and maintenance costs. Simplify, merge or remove redundant tests while preserving coverage of distinct risks. |

## Record and push

| Why | Rule |
| --- | --- |
| A single current record prevents conflicting versions of a decision and preserves exceptions that could otherwise disappear between sessions. | When I make or revise a decision, update only the affected entries in the private `PROJECT_DECISIONS.md`. Record each choice once, including agreed details, exceptions and exact wording. |
| An option label loses its meaning when the original list is no longer in context. | Resolve option labels such as “B” to the actual choice. |
| A later session needs to distinguish open choices from decisions it can implement. | Keep unresolved parts under Open questions and remove them when settled. |
| Repeatedly reading a full decision log consumes time and context without resolving a new question. | Reuse context and consult only the relevant passage if needed. Skip routine rechecks of unchanged decisions. |
| A different model may continue the work without seeing this conversation. | Update the result and next step in `HANDOFF.md` when they change. |

### Protect private information

| Why | Rule |
| --- | --- |
| The main repository may have a wider audience, and Git history can retain secrets long after a file is edited. | Keep private notes out of the main repository and real credentials out of all repositories. |
| Continuing the operation or quoting the secret could spread it further. Its location is enough to start investigating. | If you suspect a leak, stop the affected operation and report its location without exposing the value. |

### Publish approved work

| Why | Rule |
| --- | --- |
| A push can share unintended files or trigger a deployment. The final check ties the reviewed work to its destination. | When we are ready to push, follow the [push guide](agent-workflow/push.md). |
| Asking twice delays publication without giving me a new decision. I may still want to limit which changes or repositories go live. | My explicit instruction to push or send the work to GitHub is approval for that push, even before the commit exists. Run the checks and proceed without asking again. Honor exclusions and ask only about unclear or changed scope. Product approval or a commit request alone never authorizes a push. |
| The remote branch is the evidence that the intended commit arrived, especially after a connection interruption. | After each push, confirm it succeeded and verify that the remote branch points to the expected commit. |
| Waiting for a background run can delay the handoff even after the push is verified. | Unless I explicitly ask, do not wait for GitHub Actions or poll for results. |
| A run may fail after the session ends. Checking once on return catches failures before new work relies on that revision. | At the start of the next work session, check the latest relevant run once and flag any failure. |
