# Engineering portfolio

[Profile](../README.md) · [Recruiter overview](../recruiters/README.md) · [Personal website](https://rojasalejandro.com)

This guide helps technical hiring managers and engineers review my independent work by evidence, not just technology names. Professional experience is summarized separately; no employer implementations are reproduced here.

## Start with runnable code

### [PrimerBench — LLM inference benchmarking](https://github.com/Alejandro-Rojas/primerbench)

A Python benchmarking tool for OpenAI-compatible streaming inference endpoints. It explores latency, throughput, concurrency, failure handling and GPU observability across heterogeneous inference backends.

- [Source code and quick start](https://github.com/Alejandro-Rojas/primerbench)
- [Initial measured inference study](https://github.com/Alejandro-Rojas/primerbench/blob/main/docs/experiments/initial-inference-study.md)
- [Automated tests](https://github.com/Alejandro-Rojas/primerbench/tree/main/tests)

**Review focus:** bounded concurrent request scheduling, stream parsing, metric semantics, preflight checks, report generation and safe load testing.

**Evidence and limits:** the repository documents an initial measured study and local automated test results. Different model architectures, quantizations and serving configurations are not equivalent hardware comparisons. Task correctness evaluation remains future work; check the repository for current status.

### [Endpoint probe — Python reference example](../examples/endpoint-probe/README.md)

A dependency-free HTTP health and latency probe with tests using a local HTTP server. It measures elapsed time until response headers, not LLM time to first token. This is a small independent reference implementation, not a production monitoring system.

## Architecture and systems design

[![Conceptual Primerlinx Lab architecture](../assets/primerlinx-architecture.svg)](../projects/README.md)

Primerlinx Lab is an independent engineering environment for distributed infrastructure, AI serving and reproducible experiments. The diagram is conceptual and excludes private operational details.

| Case study | Engineering questions | Evidence / maturity |
| --- | --- | --- |
| [Infrastructure automation](../projects/infrastructure.md) | How do inventory-driven deployments and separated management roles reduce coupling? | Lab environment implemented; sanitized deployment validation is future work. |
| [AI inference](../projects/inference.md) | How do backend compatibility, context size and memory pressure affect serving decisions? | Serving environment implemented; initial measured results available separately in PrimerBench. |
| [Agentic systems](../projects/agents.md) | How should tool authorization, untrusted results and failure modes be handled? | Experiments and reference design; formal evaluation planned. |
| [ML engineering](../projects/ml.md) | How can GPU experiments be isolated and made reproducible? | Development environment established; end-to-end training studies planned. |
| [Reliability and security](../projects/reliability.md) | How should health checks, least privilege and recovery validation be designed? | Lab capabilities documented; public recovery measurements pending. |
| [Distributed data platforms](../projects/data.md) | How do query planning, data layout and resource constraints affect distributed workloads? | Professional domain; independent reference implementation planned. |

## Suggested technical review

1. Read the PrimerBench README and run its automated tests locally.
2. Inspect the initial inference study, including its methodology and limitations.
3. Review the architecture case studies for design rationale and trade-offs.
4. Compare implemented features with documented next steps; planned work is not presented as completed.

## Professional engineering context

My professional work includes distributed Trino/Starburst platforms, cloud and on-premises automation, CI/CD, observability, security and AI-enabled data tooling. See the [career highlights](../recruiters/README.md#career-highlights) and [full professional experience](../README.md#professional-experience--impact).

[Back to profile](../README.md) · [Contact on LinkedIn](https://www.linkedin.com/in/arojas-swe/)
