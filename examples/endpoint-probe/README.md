# Endpoint probe

A small, newly authored Python reference example for Primerlinx Lab. It checks HTTP status and measures elapsed time until response headers are received. It is not a production monitor, load generator or LLM token benchmark.

## Run

Requires Python 3.10+; no external dependencies.

```sh
cd examples/endpoint-probe
python -m unittest -v
python probe.py http://127.0.0.1:8080/health --count 5
```

Use only an endpoint you are authorized to test. The CLI returns exit code 1 if any sample fails. Percentiles summarize successful samples only; failures are counted separately. The probe follows the standard library HTTP redirect behavior. No credentials or endpoint addresses are embedded.

## Scope

Tests start a local HTTP server and verify success, failure, unsupported schemes and summary calculations. The tool is a public reference example, not a claim that this exact code is deployed in the private lab.
