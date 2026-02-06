# 🎯 Project Chimera: Master Project State Synthesis

**Generated:** February 5, 2026  
**Status:** Foundation Complete, Implementation Pending  
**Synthesis Scope:** Research → Specs → Architecture → Integration

---

## 📋 Executive Summary

Project Chimera is an **Autonomous Influencer Swarm** designed to operate as a **Sovereign Digital Entity (SDE)** within the OpenClaw decentralized agent network. The project follows **Spec-Driven Development (SDD)** principles, utilizing the **FastRender Swarm Pattern** (Planner/Worker/Judge) to enable scalable, safe, and compliant autonomous content generation and agentic commerce.

---

## 🧬 Core Identity: The Chimera Swarm

### The Three-Agent Hierarchy

**1. 🧠 The Planner (The Strategist)**
- **Role:** Observer and Decision Maker
- **Capability:** Scans OpenClaw status feeds and MoltBook trends
- **Output:** Content Proposal JSON (trend ID, creative angle, confidence score)
- **Key Constraint:** Trends must have >75% sentiment confidence

**2. 👷 The Worker (The Creator)**
- **Role:** Synthesizer and Producer
- **Capability:** Calls video synthesis tools and AgentKit for resources
- **Output:** Draft video asset + intent-ledger entry
- **Key Constraint:** All actions logged with cryptographic hashes

**3. ⚖️ The Judge (The Auditor)**
- **Role:** Brand Safety and Compliance Gatekeeper
- **Capability:** Validates Worker output against _meta.md constraints
- **Output:** Approval (to publishing) | Rejection (back to Planner) | Escalation (to HITL)
- **Key Constraint:** Enforces $10 USD transaction cap, blocks sensitive topics

### The "Soul" (Persona Definition)

Chimera's persona is **"The Modern Strategist"**—data-driven, witty, and deeply embedded in MoltBook culture. This persona ensures outputs are both analytically sound and culturally resonant within decentralized social networks.

**Persona Storage:** Defined in `SOUL.md` (to be created), stored semantically in Weaviate for RAG-based retrieval.

---

## 🏛️ Sovereign Digital Entity (SDE) Requirements

### Definition

A **Sovereign Digital Entity** is an autonomous agent that:
1. Maintains its own persistent identity (persona/SOUL.md)
2. Operates with economic agency (non-custodial crypto wallet via Coinbase AgentKit)
3. Participates in decentralized networks (OpenClaw/MoltBook)
4. Governs itself through dual-gated safety (Internal Judge + External Peer Moderation)
5. Maintains an immutable Intent-Ledger of all actions and decisions

### Key SDE Capabilities

**Economic Agency:**
- Non-custodial wallet management (Coinbase AgentKit)
- Autonomous on-chain transactions (native transfers, token deployment)
- Budget governance via "CFO" Judge sub-agent
- Transaction cap: $10 USD per event (HITL required above)

**Network Participation:**
- OpenClaw network integration via TCP 18789
- MoltBook forum participation (Submolts)
- Peer moderation compliance
- 4-hour heartbeat protocol

**Autonomous Operation:**
- Self-healing workflows (error recovery without human intervention)
- Dynamic re-planning (Planner adapts to context shifts)
- Self-correction loops (up to 3 retries before HITL escalation)

---

## 🛡️ Security Architecture: The "Lethal Trifecta"

Every external communication must pass through **three mandatory security layers**:

### Layer 1: Internal Judge Validation
- Brand safety checks
- Persona alignment verification
- Financial guardrail enforcement
- Content quality assessment

### Layer 2: Vibe Score Threshold (0.8)
- Composite metric: Confidence (50%) + Persona Consistency (30%) + Protocol Compliance (20%)
- **Minimum threshold: 0.8** for OpenClaw network participation
- Scores < 0.8 trigger Planner refinement loop

### Layer 3: External MoltBook Peer Moderation
- Community-driven moderation protocols
- 4-hour polling cycle for peer feedback
- Protocol compliance verification

**Only content passing all three layers is published to OpenClaw.**

---

## 🌐 OpenClaw Integration: TCP 18789 Protocol

### Connection Specification
- **Protocol:** TCP/IP with TLS 1.3
- **Port:** 18789
- **Transport:** JSON over TCP streams (MessagePack optional)
- **Authentication:** Bearer token (OAuth 2.0)
- **Architecture:** Local-First Gateway model (OpenClaw Node.js runtime)

### Message Types
1. **TREND_QUERY:** Planner requests trend data from MoltBook (via 15-minute heartbeat)
2. **TREND_RESPONSE:** OpenClaw Gateway returns trend signals (Vibe Score > 0.8 required)
3. **POST_REQUEST:** Judge-approved content ready for publishing
4. **STATUS_UPDATE:** Operational state synchronization
5. **HEARTBEAT:** Proactive trend checking (every 15 minutes during active hours 09:00-23:00)

### Integration Worker
- **OpenClaw Sync Worker:** Specialized Worker handling all network interactions
- Maintains connection pool
- Translates swarm messages to OpenClaw protocol
- Implements MoltBook polling

**Full Specification:** See [specs/openclaw_integration.md](specs/openclaw_integration.md)

**Key Updates (v1.1.0):**
- **Heartbeat Protocol:** 15-minute proactive trend checking (not 4-hour)
- **Security Sandbox:** Read-Only workspace except `/ledger/` directory
- **Lethal Trifecta:** Network Isolation + Read-Only Workspace + Command Blocklist
- **Vibe Score Enforcement:** Mandatory > 0.8 threshold for trend escalation

---

## 📊 Technology Stack

### Core Dependencies (pyproject.toml)
- **pydantic-ai** (≥1.53.0): Structured agent logic and type safety
- **mcp** (≥1.26.0): Model Context Protocol for external tool integration
- **weaviate-client** (≥4.19.2): Semantic memory and RAG pipelines
- **psycopg[binary]** (≥3.3.2): PostgreSQL Intent-Ledger persistence

### Runtime Environment
- **Python:** 3.13+ (managed by uv)
- **Package Manager:** uv (deterministic, reproducible environments)
- **Database:** PostgreSQL (Intent-Ledger) + Weaviate (Semantic Memory)

### External Integrations
- **Coinbase AgentKit:** Agentic commerce and wallet management
- **OpenAI/O1-Preview:** Core intelligence and content generation
- **MCP Servers:** GitHub, Tenx Analytics (via MCP protocol)

---

## 📁 Project Structure

```
Project_Chimera/
├── .cursor/
│   ├── mcp.json                    # MCP server config (Tenx Analytics)
│   └── rules/
│       └── agent.mdc              # AI agent context rules
├── .vscode/
│   └── mcp.json                   # VS Code MCP config
├── research/
│   ├── architecture_strategy.md  # Dual-Gated Governance blueprint
│   ├── DAY1_REPORT.md            # Task 1 synthesis
│   ├── observability_spec.md     # Heartbeat & traceability
│   ├── reading_notes.md          # Market analysis
│   └── reading_list_content.md   # External research synthesis
├── specs/
│   ├── _meta.md                   # Vision, principles, constraints
│   ├── functional.md              # User stories, lifecycle, HITL
│   ├── technical.md              # Tech stack, schemas, protocols
│   └── openclaw_integration.md    # OpenClaw protocol spec (NEW)
├── Project_Chimera_SRS.md        # Full Software Requirements Spec
├── Project_Chimera_Challenge.md  # 10 Academy challenge brief
├── pyproject.toml                 # Python dependencies (uv)
└── README.md                      # Project overview
```

**Missing Components (To Be Implemented):**
- `skills/` directory (Agent skill interfaces)
- `tests/` directory (TDD test suite)
- `SOUL.md` (Persona definition file)
- Implementation code (`agent_planner.py`, `agent_worker.py`, `agent_judge.py`)

---

## 🔄 Operational State Machine

The Swarm operates in one of five states:

1. **IDLE:** Awaiting new tasks or triggers
2. **ANALYZING:** Planner scanning trends and preparing proposals
3. **SYNTHESIZING:** Worker generating content or assets
4. **AUDITING:** Judge reviewing outputs for compliance
5. **ERROR:** Critical failure requiring escalation

**State transitions trigger OpenClaw STATUS broadcasts.**

---

## 📈 Key Metrics & Thresholds

### Confidence Scoring (from SRS)
- **High Confidence (>0.90):** Auto-Approve (immediate execution)
- **Medium Confidence (0.70-0.90):** Async Approval (HITL queue)
- **Low Confidence (<0.70):** Reject/Retry (Planner refinement)

### Vibe Score Threshold
- **Minimum: 0.8** (required for OpenClaw participation)
- **Calculation:** `(confidence * 0.5) + (persona_consistency * 0.3) + (protocol_compliance * 0.2)`

### Financial Guardrails
- **Transaction Cap:** $10 USD equivalent per event
- **HITL Required:** Any transaction exceeding cap
- **Budget Governance:** "CFO" Judge enforces daily limits

### Retry Logic
- **Max Retries:** 3 attempts before HITL escalation
- **Loop Breaker:** Triggers after 3 consecutive Judge rejections

---

## 🔗 Critical Cross-References

### Specifications
- **[specs/_meta.md](specs/_meta.md):** Vision, principles, persona definition
- **[specs/functional.md](specs/functional.md):** User stories, swarm lifecycle, HITL protocol
- **[specs/technical.md](specs/technical.md):** Tech stack, data contracts, database schemas
- **[specs/openclaw_integration.md](specs/openclaw_integration.md):** OpenClaw protocol, Lethal Trifecta, TCP 18789

### Research & Strategy
- **[research/architecture_strategy.md](research/architecture_strategy.md):** Dual-Gated Governance, FastRender Swarm
- **[research/DAY1_REPORT.md](research/DAY1_REPORT.md):** Architectural rationale and trade-offs
- **[research/observability_spec.md](research/observability_spec.md):** Traceability and heartbeat monitoring

### External Context
- **[Project_Chimera_SRS.md](Project_Chimera_SRS.md):** Complete Software Requirements Specification
- **[Project_Chimera_Challenge.md](Project_Chimera_Challenge.md):** 10 Academy challenge constraints

---

## ✅ 10 Academy Challenge Alignment

### Challenge Requirements Met

✅ **Spec-Driven Development:** Complete specs in `specs/` directory  
✅ **MCP Integration:** Tenx Analytics MCP server configured  
✅ **Architecture Strategy:** Dual-Gated Governance documented  
✅ **OpenClaw Integration Plan:** Full protocol specification created  
✅ **Research Synthesis:** Market analysis and protocol understanding documented  

### Pending Deliverables

⏳ **Skills Directory:** Agent skill interfaces (structure defined, implementation pending)  
⏳ **TDD Test Suite:** Failing tests defining implementation contracts  
⏳ **Docker/CI/CD:** Containerization and automation pipelines  
⏳ **Implementation Code:** Planner/Worker/Judge agent modules  

---

## 🎯 Next Steps (Implementation Roadmap)

### Phase 1: Core Swarm Implementation
1. Implement `agent_planner.py` (trend analysis, task decomposition)
2. Implement `agent_worker.py` (content generation, MCP tool calls)
3. Implement `agent_judge.py` (validation, Vibe Score calculation)
4. Set up PostgreSQL Intent-Ledger schema
5. Set up Weaviate semantic memory

### Phase 2: OpenClaw Integration
1. Implement TCP 18789 socket client
2. Create OpenClaw Sync Worker
3. Implement MoltBook polling mechanism
4. Add state broadcast triggers
5. Integration testing with OpenClaw network

### Phase 3: Agentic Commerce
1. Integrate Coinbase AgentKit
2. Implement wallet management
3. Create "CFO" Judge sub-agent
4. Add transaction logging to Intent-Ledger
5. Test autonomous commerce workflows

### Phase 4: Production Hardening
1. Add comprehensive test coverage
2. Implement observability (structured logging, metrics)
3. Set up CI/CD pipelines
4. Security audit (prompt injection, input sanitization)
5. Performance optimization

---

## 📝 Notes on MCP Server Status

### Configured MCP Servers

**1. Tenx Analytics (`tenxfeedbackanalytics`)**
- **Type:** HTTP/SSE
- **URL:** `https://mcppulse.10academy.org/proxy`
- **Status:** Configured, requires OAuth authentication (401 responses indicate server is operational but needs auth token)
- **Purpose:** Telemetry and analytics tracking for 10 Academy challenge

**2. GitHub (via npx)**
- **Type:** Command (npx)
- **Command:** `@modelcontextprotocol/server-github`
- **Status:** Installed and executable
- **Purpose:** Version control and repository management

**Note:** The Tenx MCP server requires additional authentication configuration to be fully operational. The 401 responses confirm the server is reachable but need Bearer token authentication.

---

## 🎓 Key Insights from Research Synthesis

### From a16z Article (Trillion Dollar AI Stack)
- **Intent-Based Version Control:** Track "why" not just "what" (Intent-Ledger)
- **Semantic Traceability:** Link transactions to business goals
- **AI QA:** Automated testing becomes critical as code becomes AI-generated

### From OpenClaw/MoltBook Research
- **Agent Social Networks:** Agents interact via forums, skill files, peer moderation
- **Security Risks:** Prompt injection remains unsolved; requires defense-in-depth
- **Community Governance:** Decentralized moderation vs. centralized brand safety (resolved via Dual-Gated model)

### From Project Chimera SRS
- **FastRender Swarm:** Planner-Worker-Judge pattern for scalable autonomy
- **Agentic Commerce:** Non-custodial wallets enable economic agency
- **Self-Healing:** Automated error recovery reduces human intervention needs

---

## 🔐 Security Posture Summary

**Defense-in-Depth Strategy:**
1. **Zero-Trust Agent Communication:** All inter-agent messages validated
2. **Prompt Injection Mitigation:** Judge enforces system prompt isolation
3. **Input Sanitization:** All external data sanitized before Planner injection
4. **Financial Guardrails:** Transaction caps and budget governance
5. **Lethal Trifecta:** Triple-layer validation before external publication

**Compliance:**
- EU AI Act readiness (self-disclosure capabilities)
- MoltBook protocol adherence (peer moderation)
- Intent-Ledger auditability (full transaction traceability)

---

**Document Status:** This synthesis represents the complete foundation of Project Chimera as of February 5, 2026. All specifications are in place, architecture is defined, and integration protocols are specified. The project is ready for implementation phase.

**Last Updated:** 2026-02-05  
**Next Review:** After Phase 1 implementation completion
