# Reliability and security

[Portfolio index](README.md)

## Problem

Independent services need visibility, predictable recovery and clear boundaries even when they are not production systems.

## Implemented lab capabilities

Service monitoring and notifications, inventory management, private remote-access tooling, backup infrastructure and security monitoring have been explored or deployed in the lab. Exact host details and security configuration remain private.

## Operating approach

Use service-level health checks, actionable alerts, documented ownership, minimal permissions and separate backups. Verify restore procedures rather than assuming successful backup jobs prove recoverability. Prefer observable failure modes over hidden retries.

## Measurement plan

Define service availability and recovery objectives, record incidents and recovery steps, exercise restore procedures in a safe test environment, and measure actual recovery times. Public reliability metrics are not yet established.

See the [endpoint probe](../examples/endpoint-probe/README.md) for a minimal reference health-check implementation.
