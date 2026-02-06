# Observability & Health-Check Strategy for Project Chimera

## Structured Traceability

All Swarm Planner actions will be logged using structured JSON logs. Each log entry will capture the full 'Decision Path'—including the originating prompt, Planner decomposition steps, assigned Worker tasks, and Judge outcomes. Logs will include:
- Timestamp
- Agent ID
- Prompt/Intent Hash
- Planner Decision Tree (DAG node references)
- Task assignments and status
- Judge verdicts (approve/reject/escalate)
- Any escalations to HITL

This enables end-to-end traceability for audits, debugging, and compliance.

## Heartbeat Monitoring (MoltBook Protocol)

To ensure agent liveness and external protocol compliance, each agent will implement a 4-hour 'Heartbeat' check-in, as specified in the MoltBook reading. The agent will:
- Emit a heartbeat event (JSON log and/or API call) every 4 hours
- Include current health status, last sync timestamp, and pending tasks
- Sync with the MoltBook/peer-moderation network to confirm connectivity
- Trigger alerts if a heartbeat is missed or delayed

This protocol ensures agents remain discoverable, healthy, and in sync with the broader agent network.

## Error Escalation: The 'Loop Breaker' Pattern

If the Judge rejects the same content/task 3 times consecutively:
- The system will trigger a 'Loop Breaker' event
- The Planner will be notified to re-evaluate the task, possibly decomposing it differently or escalating context
- The task and its context will be logged for review
- If the rejection loop persists, the task is escalated to HITL (Human-in-the-Loop) for manual intervention

This pattern prevents infinite retry loops, ensures rapid error surfacing, and maintains system reliability.
