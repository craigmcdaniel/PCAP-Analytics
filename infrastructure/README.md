# OSIRIS AWS foundation

Development architecture: shared private ECR repositories and one stack per tenant. Each tenant receives separate private encrypted S3 storage and a log group. Separate accounts may be used for stronger isolation. Availability zones alone are not isolation boundaries.

No ECS services, NAT gateways, load balancers, public endpoints, or managed search clusters are created by these templates. Compute, networking, and scoped task roles will be added after the standalone worker contract is validated. Do not expose the existing HTTP API publicly.

The manually created OSIRIS bucket remains unmanaged and untouched. The tenant template creates a new bucket rather than importing it. Bucket and policy are retained on stack deletion; retained resources require separate review and cleanup. All objects in the tenant bucket expire after the configured retention period. Export anything needed before expiry. ECR repositories are retained; untagged images expire after seven days. Storage, requests, image scans where applicable, and logs may incur charges.

Validate locally from repository root:
    G:\AWS-Dev\venv\Scripts\cfn-lint.exe infrastructure/foundation.yaml infrastructure/tenant.yaml

Deploy only after reviewing a change set using an appropriately authorized non-root identity. No credentials belong in Git. No deployment is performed by this checkpoint.

