# OSIRIS — AWS Sandbox Independent Architecture Review

Date: 2026-12-06  
Reviewer: ChatGPT  
Source author: Claude  
Disposition: Conditional approval for revision and plan-only validation; no approval to apply.

## Objective

Test environment-independent computational reproducibility using the same synthetic fixture on the established local substrate and a disposable AWS EC2 environment. Provisioning alone is not success. The acceptance gate is 100% parity with the authoritative fixture manifest.

## Reviewed inputs

- osiris-aws.tf (draft)
- osiris-aws-checklist.md (draft, 2026-12-06)

Static source inspection only. No Terraform validation, AWS provisioning, fixture execution or billing verification was performed by the reviewer. The project owner confirmed the repository is public, also verified via GitHub repository metadata.

## Retain

Single t3.medium starting point in us-east-2; no inbound security group rules; SSM administration and Grafana port forwarding; encrypted root volume, IMDSv2, private encrypted S3 fixture bucket and scoped read-only instance bucket access. Use synthetic fixtures, human-approved deployment and explicit teardown. The instance size is a hypothesis, not a measured requirement.

## Required revisions before apply

| Finding | Action |
|---|---|
| Budget is account-wide, not a spending cap | Retain $10 alert as a safety net; document billing lag and scope. |
| Budget and IAM creation ordering | Make EC2 depend explicitly on budget, SSM policy attachment, fixture-read policy and bucket protections. Verify IAM propagation and alert configuration separately. |
| delete_by is only a tag | Define a short, human-owned execution window and teardown deadline. Do not imply automatic expiration. |
| Approved plan not preserved | Save plan with terraform plan -out=osiris.tfplan; inspect and approve exact plan, then terraform apply osiris.tfplan. Protect binary plan and state from Git and unauthorized access. |
| Burstable CPU pricing | Explicitly choose T3 standard credits for initial cost control; record potential throttling and avoid comparing benchmark timings without recording credit mode. |
| Moving dependency versions | Record resolved AMI, exact Git commit, provider lockfile, container image digests and relevant tool versions. Commit provider lockfile. |
| Bootstrap and network assumptions | Confirm default VPC/subnet route and outbound connectivity, SSM readiness, cloud-init completion, Docker/Compose and AWS CLI availability before ingestion. |
| Linux portability | Review Compose paths, permissions and service dependencies on a separate branch. Verify actual Grafana port and SSM forwarding. |
| Destructive bucket cleanup | Export sanitized evidence before force_destroy removes fixture objects. |
| State and teardown | Securely retain state until destruction is verified; confirm instance, volume, bucket, IAM resources, security group and budget removal. Check actual costs when billing settles. |

Do not commit credentials, raw captures, account identifiers, state, binary plans or sensitive variable files. Use short-lived credentials, no inbound ports and no unnecessary privileged access.

## Primary acceptance criteria

| Metric | Expected |
|---|---:|
| Packets | 48,908 |
| Occupied seconds | 235 |
| HTTP transactions | 1,747 |
| Fixture SHA-256 | Identical before and after transfer |
| Numerical parity | 100% |

Expected numbers are supplied by the prior project discussion and must be checked against the authoritative fixture manifest before running. All counts must match exactly using the same definitions. An infrastructure deployment with mismatched results is a failed portability experiment. Matching aggregates is evidence of parity for this fixture, not proof of general correctness or row-level equivalence.

## Secondary observations

Measure provisioning, application startup, ingestion and shutdown separately; peak memory, CPU utilization and actual cost. Record estimates as estimates. Do not claim startup in seconds until measured. Verify access to Grafana through SSM.

## Durable experiment manifest

Record experiment ID, UTC timestamps, source commit, fixture hash, infrastructure configuration and resolved dependencies, expected/observed counts, pass/fail per criterion, timing, resource consumption, estimated and actual cost, teardown verification and final disposition. Preserve sanitized evidence and manifest in Git, separate from raw fixture data and Terraform state.

## Deferred work

Do not make Dagu integration, automated expiration, persistent cloud services, continuous telemetry or distributed ingestion prerequisites for the first run. A human-owned teardown deadline remains mandatory; automate later if warranted.

## Architectural significance

Same fixture + same acceptance criteria + different execution substrate = a controlled portability experiment. Success would establish evidence that OSIRIS reproduces the specified outputs across the tested local and AWS environments. The manifest becomes a reusable DERP evidence pattern for independently verifiable computational consistency.

Prove portability first, instrument second, automate third.

## Next action

Claude revises the existing draft artifacts. Independent reviewer checks the diff. Human authorizes the saved plan only after validation. No deployment has been authorized by this review.
