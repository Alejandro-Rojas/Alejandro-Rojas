# Infrastructure automation

[Portfolio index](README.md)

## Problem

A growing independent lab needs repeatable deployment, a reliable inventory, and a straightforward way to maintain services across heterogeneous hosts.

## Implemented environment

Proxmox virtualization, Ubuntu guests, containerized management services, NetBox inventory, Semaphore/Ansible automation, and a Kubernetes environment. A management layer provides a consistent operational interface rather than relying on individual host sessions.

## Design decisions

| Decision | Rationale | Trade-off |
| --- | --- | --- |
| Separate management and workload roles | Reduce coupling and simplify troubleshooting | More services to maintain |
| Inventory-driven automation | Make configuration repeatable and discoverable | Inventory must stay current |
| Containers for management services | Simplify packaging and deployment | Shared host kernel and container permissions require review |
| Private operational documentation | Preserve useful runbooks without exposing topology | Public examples need separate maintenance |

## Lessons

Host and DNS configuration, storage permissions, and deployment prerequisites can prevent otherwise correct automation from working. Verify connectivity and service readiness before declaring a deployment successful.

## Evidence and next steps

The lab has used NetBox and Ansible/Semaphore for inventory and automation. A public, sanitized playbook and automated deployment validation remain future work. No production configuration or internal addressing is included.
