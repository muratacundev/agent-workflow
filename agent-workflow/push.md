# Push to GitHub

## 1. Verify the candidate revisions

- Review `git status --short`, `git diff` and `git diff --cached` in each repository. Inspect new files separately. Leave unrelated files and pre-existing staged changes out of the push unless explicitly included.
- Verify the actual fetch and push destinations, branch, remote revision, visibility and write permission for each target. The private repository must be `PRIVATE`. Stop if both repositories point to the same destination or an address is unexpected. For a connection issue, check only the relevant [setup step](setup.md).
- Use a passing full test run for the main project. Rerun it if the code, tests, configuration or environment changed. Verify private documents, links and confidentiality. Ensure the tests cover the exact content to be pushed. If a required check is missing, mark that repository as blocked.
- Select files individually. Run secret checks before creating local commits for the agreed work. Inspect every outgoing commit, message, file and screenshot. Review the full outgoing history on the first push. Never bypass a failed check.
- Keep the full candidate commit ID and current remote branch ID in the session for comparison. Note when a branch is new. Avoid recording a commit's own ID in the handoff included in that commit.

## 2. Use the user's push instruction

An explicit request to push the agreed work to GitHub authorizes that push immediately. This includes a request made before the commits exist. Prepare the requested commits, run the checks and proceed without a second confirmation. The user does not need to know or repeat a commit ID.

| Request | Action |
| --- | --- |
| “Send these changes to GitHub.” | Push the requested work to the established destination after checks pass. |
| “Commit and push only the main project.” | Commit and push that project. Leave the private repository untouched. |
| “Commit this.” or “Looks good.” | Keep the work local. |
| “Show me what you would push first.” | Present the summary and wait for explicit approval. |

Use the conversation and verified Git configuration to identify the requested changes, repositories and branches. Respect exclusions and any instruction to wait or cancel. If a destination or part of the scope is unclear, ask only about that part. Product approval, silence and handoff notes alone never authorize publication. A completed push does not authorize future pushes.

Summarize the actual changes, destination, checks, gaps and any automatic deployment in the conversation language. Use plain descriptions and keep commit IDs for internal verification unless requested. Keep private notes out of the summary. When the request is clear, this summary is informational. If approval is missing and a push is proposed, ask once about the intended work and destination. Skip unchanged or blocked targets and explain why.

## 3. Push and verify

1. Immediately before each push, recheck the destination, branch, visibility, remote revision and exact tested commit against the request. If anything changed, reassess and repeat affected checks. Ask only about changes outside the authorized scope, including a different destination or a replacement for a specifically approved revision. Across sessions, reuse an unfulfilled instruction only when its scope and the user's approval can still be verified.
2. Push only the verified commits covered by the user's instruction or approval to the intended branch. Never force a push, bypass branch protection, include extra branches or tags, publish a release, start a separate deployment or change visibility.
3. Compare `git ls-remote <remote> refs/heads/<branch>` with the full candidate ID for each destination. If the connection drops, check the remote before retrying. Skip a repeat push when the remote already matches.
4. Report each repository's result separately. Preserve successful pushes if another fails. Explain the pending operation and blocker. Leave any subsequent handoff update for the next approved push.
