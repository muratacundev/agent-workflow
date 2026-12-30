---
name: check
description: Check the current Git repository against a local agent-workflow checkout or the rules bundled with the plugin. Use for read-only audits of missing, outdated, removed, conflicting or project-specific workflow rules.
---

# Check Agent Workflow

Read the reference files for each audit. Identify the reference used and report in the user's conversation language.

## Establish scope

- The only target is the Git working tree where the user invoked the skill. Resolve its root with `git rev-parse --show-toplevel`, even from a subdirectory. Keep the original working directory when invoking the helper. Never use the skill's installation directory to select the target or enumerate neighboring projects.
- If invoked in the reference repository itself, a private `-internal` checkout or outside a Git working tree, stop. Explain that the user should run the skill from the main project they want checked. Skip setup and all other repositories.
- Prefer an explicit reference path, then the sibling `agent-workflow` checkout, then the plugin or source root containing this skill. Follow symbolic links. Ask for a reference root only if none is usable. The project's own `agent-workflow/` guides directory is never the reference.
- Keep the audit read-only. Leave project files, setup state, private notes, Git settings and remotes unchanged. Follow applicable session and privacy instructions. Never infer access from a sibling name. Only for the current project's authorized private checkout, read its privacy instructions and then its handoff before consulting workflow-related decisions. Report unavailable evidence separately.
- Record each checkout's branch, short HEAD and working tree state with `git --no-optional-locks -C <root> status --short --branch` and `git -C <root> rev-parse --verify --quiet HEAD`. Inspect the files on disk including untracked files. An unborn branch can still contain a complete workflow. For a bundled reference, report the version in `.codex-plugin/plugin.json` or `.claude-plugin/plugin.json`, skip Git history checks on the package and make clear that newer upstream changes may exist.

## Compare the files and the rules

Run the Python 3.10+ helper from the invocation directory. Substitute the absolute path of the loaded skill directory for `<skill>`.

```sh
python "<skill>/scripts/compare.py"
```

Use `--reference "<path>"` for a different reference location. This option cannot change the target. The helper lists file differences, legacy names, the first README marker and unresolved simple local link paths. Its counts measure file equality, never rule coverage. Inspect unreadable files, anchors, imports and custom guide locations manually. If Python is unavailable, compare the same two checkouts directly.

1. Read the current reference `AGENTS.md`, its linked guides, templates and tool imports. Use the starter README for context. When using a Git checkout, check recent relevant reference diffs to identify additions, revisions and deletions. Do not require application READMEs to copy starter text.
2. Follow the project's actual links and compare changed passages in both directions. Include rules embedded directly in a project guide or contributor document. For each material rule compare trigger, required action, exceptions, approval scope and verification. Test a concrete case mentally when two versions sound similar, such as a candidate commit changing after approval. Mark an old rule as removed only with history or other evidence. Otherwise describe it as a local addition.
3. Check whether renamed paths resolve and starter detection and removal agree. Verify that Codex can read the root `AGENTS.md` and Claude Code imports it through `CLAUDE.md`. For each project skill, verify that its relative link in `.claude/skills/` opens the same `SKILL.md` as the original in `.agents/skills/`. Flag mixed versions and check inbound links before recommending renames. Distinguish missing tool support from a missing behavioral rule.
4. Where authorized, compare the private guide after substituting the project name. Check the handoff settings, status, revision, test evidence and next step against the checkout. For a stale revision inspect the intervening file list before judging which results are affected. Recognize translated equivalents. Check decision structure and open questions without reviewing unrelated product details. Never print raw notes, private URLs, credentials or diffs of private records.
5. Separate documented requirements from evidence of execution. Do not infer that a missing instruction proves a skipped action. Preserve useful project safeguards and approved exceptions. Identify contradictions in the reference separately from project differences.

## Report

Lead with the highest-impact finding. Distinguish missing or weaker rules, obsolete or conflicting instructions, working naming differences, useful local additions and verified matches. Cite concise file and line references, the practical consequence and a minimal recommendation. Mention the reference revision or plugin version, local changes, checks performed and uncertainties. Omit empty categories and do not apply fixes during the audit.
