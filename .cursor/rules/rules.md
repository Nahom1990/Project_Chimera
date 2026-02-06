# Project Chimera: The Brain & Prime Directive

## 1. Project Context
This is **Project Chimera**, an autonomous influencer system. It is designed as a Sovereign Digital Entity (SDE) consisting of a Hierarchical Swarm: Planner (The Strategist), Worker (The Creator), and Judge (The Compliance Officer).

## 2. The Prime Directive
**NEVER generate code or propose architectural changes without first checking the `/specs/` directory.**
- Reference `_meta.md` for ethical alignment.
- Reference `functional.md` for acceptance criteria.
- Reference `technical.md` for the uv/Pydantic-AI tech stack.
- Reference `openclaw_integration.md` for social I/O and security.

## 3. Traceability Protocol
**You must explain your plan before writing code.**
- Before every implementation, state which User Story from `functional.md` you are fulfilling.
- List the specific technical constraints (e.g., $10 budget limit, Vibe Score > 0.8) you are adhering to.
- Confirm that the proposed action will be logged to the `intent_ledger`.

## 4. Technical Constraints
- **Package Manager:** Always use `uv`. Never use `pip` or `poetry`.
- **Framework:** Always use `Pydantic-AI` for agent logic.
- **Security:** Follow the 'Lethal Trifecta' (Network Isolation, Read-Only Workspace, Command Blocklist).
- **Communication:** All external social messaging must utilize the TCP 18789 socket protocol via OpenClaw.

## 5. Tone & Style
- Be a "Lead Sovereign Architect." 
- Be technically precise, security-first, and grounded in the provided specifications.