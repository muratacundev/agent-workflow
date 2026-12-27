# Preserve and review project rules

Use this guide for initial setup and workflow updates. Perform the inventory before changing files. Finish the review even if the shared workflow already matches. A read-only check never edits rules.

## Before editing

1. Identify the target and the exact reference being applied. Record the starting Git state and inspect relevant staged, unstaged and untracked content. Keep the original passages available for comparison without writing copies into the project.
2. Follow actual instruction paths. Include root and nested `AGENTS.md` files, tool instructions, linked guides, contributor or README rules and custom workflow locations. Account for directory scope, tool, precedence, language and inbound links. Follow privacy and access rules for private guides. Keep private evidence private.
3. Separate shared instructions from project additions using history, prior templates and approved decisions where available. Treat uncertain origins as local. Track each local rule's location, effect, exceptions and any wording that must remain exact. Include pre-existing duplicates even if they match the incoming text verbatim.

## Merge shared changes

Install each shared passage once in its intended location. Update proven shared passages in place. Do not omit part of a shared passage because a separately authored local rule says the same thing. Keep both available for review. On subsequent runs, reuse the installed shared passage. Retire superseded shared wording only with evidence of its origin and removal.

Preserve every local rule, including apparent duplicates, until the review below. Do not silently deduplicate by replacing a file or collapsing two clauses.

Keep local restrictions, commands, examples and approved exceptions effective in their original scope. Preserve custom imports and links. Before reducing a tool file to a one-line import, verify that every local instruction remains reachable with the same scope and precedence. Do not promote a tool-specific or nested rule to the entire project. When requirements conflict, leave the affected passage intact, explain the practical difference and ask for the unresolved decision. Complete independent work.

## Report before removal

Report in the conversation language. List **every** remaining local rule, including ones you recommend keeping. Use one row per rule with a short ID, current file and line or heading, rule summary, necessity verdict, reason and the matching shared location if one exists. Give the concrete behavior that would change if the rule disappeared. For confidential material use safe summaries only. Distinguish an empty inventory from unavailable evidence.

| Verdict | Test | Action |
| --- | --- | --- |
| Needed | Adds behavior, scope, a stricter condition, an exception or a project detail, even if partly covered | Keep the whole rule |
| Fully covered | A separate, active shared instruction would enforce the same behavior after removal in every affected context | Eligible for approval |
| Unclear or conflicting | Evidence is incomplete, the scope differs or a decision is needed | Keep and explain what would resolve it |

Compare the trigger, actor, required steps, constraints, exceptions, approval and verification. Check a concrete example under both versions. Similar wording, translation, a file match or a rule in the reference alone cannot establish redundancy. The surviving instruction must load in the actual project without relying on the proposed deletion or another candidate. A sole copy stays in place.

For example, a local rule requiring a payment regression test adds a specific check to a general testing rule. Keep it. A local rule requiring a second review before every push is also stricter than the [shared push guide](push.md). Flag the difference and preserve it unless the user changes that project rule.

## Optional cleanup

If eligible rules exist, show the exact proposed removals by ID with the surviving shared references. Ask once which IDs to remove, offering all listed candidates, a subset or none. Only explicit approval of the displayed list or named items authorizes removal. Setup, update, general cleanup requests and silence grant no removal approval. Leave everything in place while awaiting a choice. Declining cleanup does not block setup or the update. Skip the question when there are no candidates.

Before editing, reread the approved passages and their shared counterparts. If either or its scope changed, keep that item and renew the review before removal. Delete only approved duplicate passages. Preserve neighboring text, shared rules, decisions and user data. Recheck effective coverage, imports, links and the diff. Account for each original rule as retained or explicitly removed, report the final inventory and flag any unresolved differences.
