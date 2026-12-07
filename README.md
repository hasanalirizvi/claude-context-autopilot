# Claude Context Autopilot (`SKILL.md`)

A lightweight, reusable **Agent Skill (`SKILL.md`)** that connects directly to **Claude Code**, **Claude Desktop**, and **Claude Projects** to eliminate context drift, automate session handoffs (`HANDOFF.md`), and enforce fast spec-first execution.

## Why Use This Skill?
Long coding or creative sessions in Claude eventually hit context limits or lose track of earlier architectural decisions. **Context Autopilot** gives Claude four structured operating modes:
1. **Spec-First Micro-Planning:** Maps out affected files and constraints in 3 lines before writing code.
2. **Root-Cause Debug Loop:** Isolates exact stack-trace causes and outputs minimal patches + verification commands.
3. **Zero-Amnesia Session Handoffs (`HANDOFF.md`):** Compresses current progress, decisions, and next steps into a clean state file so a fresh chat resumes in seconds.
4. **Instant Resume:** Reads any `HANDOFF.md` and immediately executes the next step without repetitive prompting.

## Repository Structure

```text
claude-context-autopilot/
├── SKILL.md                        # Core Claude Skill instructions & 4 workflow modes
├── references/
│   └── handoff-template.md         # Low-token HANDOFF.md state schema
├── scripts/
│   └── session_state.py            # CLI helper to initialize & log session progress
├── LICENSE
└── README.md
```

## Get started

> [!NOTE]
> Install this skill once globally so Claude Code and Claude Desktop can automatically detect and load `SKILL.md` across all your projects.

### 1. Install via Claude Code (MacOS / Linux)

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/hasanalirizvi/claude-context-autopilot.git ~/.claude/skills/context-autopilot
```

### 2. Install via PowerShell (Windows)

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.claude\skills"
git clone https://github.com/hasanalirizvi/claude-context-autopilot.git "$env:USERPROFILE\.claude\skills\context-autopilot"
```

### 3. CLI State Helper (Optional)

```bash
python scripts/session_state.py init "My Project" "Ship v1"
python scripts/session_state.py step "Completed core API setup"
python scripts/session_state.py show
```

## Example Prompts
- *"Plan and build a FastAPI webhook endpoint using Spec-First mode."*
- *"Save progress and generate a HANDOFF.md so I can continue in a fresh chat."*
- *"Resume from this HANDOFF.md and execute step 1."*
- 
