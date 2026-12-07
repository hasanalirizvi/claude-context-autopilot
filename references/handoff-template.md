# Session Handoff Blueprint (`HANDOFF.md`)

Use this exact compact schema when saving session state so new Claude chats load maximum context in minimum tokens:

```markdown
# Project Handoff: [Project Name]
- **Updated:** [YYYY-MM-DD HH:MM]
- **Active Goal:** [1-sentence target outcome]
- **Current Status:** [In Progress / Blocked / Ready for Review]

## Completed Decisions & Files
- `path/to/file_a`: [What was built/changed]
- `path/to/file_b`: [Key architectural choice]

## Active Blockers / Gotchas
- [Any bug, API limit, or edge case to avoid]

## Next 3 Immediate Actions
1. [Exact next command or file edit]
2. [Second step]
3. [Verification step]
