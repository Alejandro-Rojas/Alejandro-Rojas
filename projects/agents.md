# Agentic systems and MCP

[Portfolio index](README.md)

## Problem

Operational workflows often require fetching data, interpreting service state, and performing constrained actions. An agent can assist with these workflows when its tools and authority are clearly defined.

## Experience

Independent experiments with model routing, tool calling and MCP integrations inform the design. Professional AI-enabled engineering work is described at a high level only; employer implementations are not included.

## Reference design

1. User request enters an orchestrator.
2. A model selects a tool from a narrowly defined schema.
3. An authorization boundary validates the action and arguments.
4. Read-only results are returned to the model as untrusted data.
5. Mutating actions require explicit authorization and logging.

## Reliability and safety

Test schema validation, malformed arguments, unavailable tools, retries, timeouts, misleading tool output and unauthorized write requests. Treat tool results as data rather than instructions. Keep secrets outside prompts and logs. Prefer deterministic code for arithmetic and policy enforcement.

## Next steps

A public mock MCP tool server and repeatable tool-selection evaluation are planned. No benchmark or claim of autonomous production operation is made.
