# Primerlinx Lab | Engineering portfolio

Primerlinx is an independent engineering lab for distributed systems, infrastructure automation and AI workloads. This public portfolio deliberately separates documented experience, reproducible examples, and planned experiments. Private operational configuration is not included.

![Conceptual architecture](../assets/primerlinx-architecture.svg)

## Case studies

| Case study | Scope | Status |
| --- | --- | --- |
| [Infrastructure automation](infrastructure.md) | Virtualization, provisioning, inventory and operations | Implemented in lab; public examples included |
| [AI inference](inference.md) | Heterogeneous GPU inference and model routing | Serving environment implemented; benchmarks pending |
| [Agentic systems](agents.md) | Tool calling and operational assistance | Experimentation; formal evaluation pending |
| [ML engineering](ml.md) | GPU development environment and reproducible experiments | Development environment implemented; training studies planned |
| [Distributed data platforms](data.md) | Trino, object storage and lakehouse design | Professional domain; independent reference implementation planned |
| [Reliability and security](reliability.md) | Monitoring, inventory, backup and incident response | Lab capabilities implemented; recovery measurements pending |

## Reproducible examples

- [Endpoint probe and tests](../examples/endpoint-probe/README.md): small standard-library Python tool for checking API health and measuring response latency. This is a new portfolio reference example, not a copy of production tooling.

## Engineering principles

Prefer reproducible configuration, explicit boundaries, least privilege and verifiable measurements. Keep experimental workloads isolated from essential services. Record assumptions, alternatives, and failure modes alongside implementation details.

No employer code, private addresses, tokens, operational credentials or raw inventory are published here. This is a personal portfolio, not a Comcast project.
