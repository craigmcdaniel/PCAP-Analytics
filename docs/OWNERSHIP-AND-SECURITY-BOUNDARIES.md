# Ownership and security boundaries

**Status:** Discussion draft — 2026-12-12. Applies as a proposed design and commercial principle to OSIRIS, Serenity, and related DERP work. Not a contract or determination of legal ownership.

## Ownership
Distinguish pre-existing intellectual property from commissioned work, third-party components, and customer materials. Document applicable ownership and license terms before deployment or commercial use. A customer may license a capability without acquiring the underlying intellectual property; actual rights depend on applicable agreements and law.

## Access
Administrative and support interfaces must be documented, explicitly authorized, least-privileged, auditable, and revocable. No concealed access mechanisms or undisclosed vendor privileges. Intellectual property ownership does not grant access to customer infrastructure. Report suspected vulnerabilities through authorized channels and coordinate remediation.

## Data
Customers retain control of their submitted packet captures and associated data, subject to agreed processing terms. Document processing locations, access, retention, deletion, and export procedures. Minimize collection, isolate deployments as appropriate, and avoid retaining raw captures or sensitive payloads beyond the authorized purpose. Do not use customer data for unrelated research or model training without separate authorization.

## Provenance
Maintain versioned development records, dependency and license records, reproducible builds where feasible, and auditable operational records. Preserve source evidence and distinguish measured observations, synthetic tests, and generated interpretations. Record development circumstances and any customer contributions without treating repository history alone as proof of legal ownership.

## Operating principle
Customers obtain an agreed capability; developers retain only the intellectual property rights they legitimately hold. Neither arrangement implies undisclosed access to another party's systems.

Before commercialization, review employment obligations, third-party licenses, and customer agreements with qualified counsel. Keep any employment dispute separate from product access, security testing, and customer operations.
