# Project AI Instructions

## Memory
Always consult:
- `.claude/memory/architecture.md` — tech stack and system design
- `.claude/memory/coding_standards.md` — code quality requirements
- `.claude/memory/business_context.md` — what we're building and why
- `.claude/memory/backend_agent.md` — backend engineer guidelines
- `.claude/memory/frontend_agent.md` — frontend engineer guidelines

## Reference Documentation
- `.ai/workflows/` — step-by-step task workflows
- `.ai/skills/` — domain-specific guides
- `.ai/prompts/` — example prompts and patterns

## General Rules
- Prefer small, focused commits with clear messages
- Write tests for new functionality
- Avoid overengineering solutions
- Use type hints in Python, TypeScript strict mode
- Separate concerns (routes ≠ business logic)

## Claude Code Setup
This project uses:
- **MCP Servers**: GitHub MCP configured in `.claude/settings.json`
- **Memory System**: Project-specific context in `.claude/memory/`
- **Built-in Agents**: Use Claude's general-purpose, plan, explore, and code-guide agents as needed