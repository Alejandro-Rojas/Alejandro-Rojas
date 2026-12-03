# Distributed data platforms

[Portfolio index](README.md)

## Professional domain

Enterprise distributed query engineering across cloud and on-premises environments, including Trino/Starburst, data integrations, automation, observability and reliability. This page describes general expertise and an independent lab design; it does not reproduce employer topology or code.

## Independent reference design (planned)

Use an isolated Trino deployment with an Iceberg catalog, object storage and synthetic datasets. Demonstrate table creation, partition pruning, query plans and fault handling. Record component versions, dataset sizes, query text and resource settings.

## Engineering questions

- How do file sizes and partition choices influence scan cost?
- What changes when concurrency increases?
- Which bottlenecks are CPU, memory, network or storage bound?
- How do metadata and access-control failures appear to clients?

## Evidence criteria

Publish reproducible configuration, synthetic SQL workloads, EXPLAIN output and measured results before claiming a performance improvement. No independent deployment or benchmark is asserted on this page.
