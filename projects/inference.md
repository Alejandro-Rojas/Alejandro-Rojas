# AI inference infrastructure

[Portfolio index](README.md)

## Problem

Local inference workloads differ in memory requirements, latency, context length and tool compatibility. A heterogeneous lab allows different serving backends to be explored without assuming one model or accelerator is best for every request.

## Implemented environment

| Compute role | Hardware | Workload |
| --- | --- | --- |
| GPU serving | 2 × RTX 5090 (32 GB each) | Local LLM inference |
| Unified-memory serving | GB10 (128 GB unified memory) | vLLM model serving |
| ML development | RTX 3090 (24 GB VRAM) | Separate development and experimentation |

The two 5090 memory capacities are not automatically pooled. The GB10 unified memory is shared system memory, not equivalent to dedicated GPU VRAM.

## Design and trade-offs

Separate serving from development to avoid contention. Use a common API contract where possible, but validate streaming, structured responses and tool-call behavior per backend. Larger contexts and concurrent requests can increase memory pressure. Hardware capability alone does not establish model quality or throughput.

## Benchmark plan (not measured yet)

Record model revision, quantization, backend version, input/output token counts, context, concurrency, warm-up and sampling settings. Report time to first token, output tokens per second, end-to-end latency, errors and memory usage with repeat trials. Do not compare unlike models as though they were equivalent.

The [endpoint probe](../examples/endpoint-probe/README.md) is a starting point for transport-level measurements; it does not measure token throughput or time to first token.
