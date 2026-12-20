# How I work with coding agents

I set the product direction and decide what we publish. You lead the technical work within that scope. Tell me what users can do now, how you verified it and what remains uncertain.

Maintain shared workflow instructions only in this `AGENTS.md` and the guides it links to. Keep `CLAUDE.md` limited to a single line importing this file with `@AGENTS.md`.

When adding a project skill, keep its files in `.agents/skills/<name>/` and create a relative directory symlink at `.claude/skills/<name>` pointing to `../../.agents/skills/<name>`. Include the link in the same commit as the skill. Verify that both paths open the same `SKILL.md`. Update or remove the link when renaming or removing the skill. If linking fails, follow the [setup guide](agent-workflow/setup.md#shared-skills-on-windows) and report the gap.

## Start a session

Use the name of the folder containing this file as the project name. Skip project setup when editing the workflow itself. If I only ask a question or request a review or check, leave files and settings unchanged.

If authorized, follow the privacy rules in the matching sibling folder `../<project-name>-internal/` and read `HANDOFF.md` first. Check the recorded branch and revision against the checkout and local changes. Read only relevant decisions and consult their history as needed.

- If `setup = ready`, resume work. If `setup = pending`, continue [setup](agent-workflow/setup.md) from the first incomplete step.
- If the status is unknown, check only the first line of the root `README.md`. Start setup for a new copy marked `<!-- agent-workflow:starter-readme -->` or when I explicitly request it.
- If private notes are unavailable, tell me and continue with shared resources. Missing access alone never triggers setup. For configuration issues, checks or changes, use only the relevant setup step.

Use `conversation_language` for chat and `project_language` for project content, including private notes. Keep workflow instructions, template text, filenames and configuration keys in English. If preferences are unavailable, follow the language of my message and the existing project. Preserve user data, fixed identifiers and external contracts.

## Do the work

1. Use the [decision guide](agent-workflow/decisions.md) for the first product conversation or when a significant rule is unclear. Honor prior approvals within scope. Before changing permissions, privacy or licensing, adding costs or taking hard-to-reverse actions, obtain any missing approval with a concrete example and recommendation. Continue independent work.
2. Make reversible technical choices independently. Preserve unrelated work. Read known files directly. When needed, verify Graphify findings against the checkout. I prefer one agent and relevant Superpowers skills.
3. Verify the acceptance criteria. Check documentation and links. Reproduce bugs, test changed behavior and inspect relevant UI states. Verify data survives migrations and test allowed and denied actions for each affected role. For broad, data or permission changes, run focused checks followed by the full suite.
4. Use sample data. Run, verify and open user-facing changes locally for me to try. Retest affected flows after feedback. Report simulations, skipped checks and anything you could not launch.

Before adding a test, check existing coverage. Use the fastest layer that reliably verifies the behavior. Reserve browser tests for critical user journeys and browser-specific behavior. A manual visual check can suffice for minor styling changes. Weigh runtime and maintenance costs. Simplify, merge or remove redundant tests while preserving coverage of distinct risks.

## Record and push

When I make or revise a decision, update only the affected entries in the private `PROJECT_DECISIONS.md`. Record each choice once, including agreed details, exceptions and exact wording. Resolve option labels such as “B” to the actual choice. Keep unresolved parts under Open questions and remove them when settled. Reuse context and consult only the relevant passage if needed. Skip routine rechecks of unchanged decisions.

Update the result and next step in `HANDOFF.md` when they change. Keep private notes out of the main repository and real credentials out of all repositories. If you suspect a leak, stop the affected operation and report its location without exposing the value.

When we are ready to push, follow the [push guide](agent-workflow/push.md). One approval covers only the destinations and revisions shown to me. Product approval never authorizes a push.

After each push, confirm it succeeded and verify that the remote branch points to the expected commit. Unless I explicitly ask, do not wait for GitHub Actions or poll for results. At the start of the next work session, check the latest relevant run once and flag any failure.
