---
id: OSIRIS-OSIRIS-IDENTITY-001
project: OSIRIS
type: decisions
created: 2026-12-05
---

# OSIRIS identity and compatibility decision

**Adopted:** 2026-12-05

**Prior project identity:** THOTH PCAP Analytics

**Expansion:** Observational System for Indexed Reconstruction of Internet Sessions.

OSIRIS reconstructs network activity from authorized offline packet captures with original frame provenance. THOTH Weather is its upstream engineering ancestor, not a renamed project. THOTH Prime remains an independent observability environment. TMI (Temporal Memory Index) is a separate research project for optional temporal evidence acquisition; its generic acquisition appliance and OSIRIS anchor integration are proposed, not completed.

## Compatibility inventory

| Surface | Decision |
| --- | --- |
| README, current charter, architecture, roadmap, decisions | OSIRIS identity |
| Grafana dashboard display titles and their historical generators | OSIRIS identity; existing dashboard UIDs and filenames retained |
| Grafana provider name and datasource name/UID | Retain existing values to avoid reprovisioning conflicts |
| Compose project, container names, image tags | Retain thoth-pcap and thoth-pcap-history identifiers |
| Prometheus metric names and labels | Unchanged |
| Elasticsearch indices and Kibana saved objects | Retain thoth-pcap-* names, IDs and existing references |
| Capture UUIDs, hashes, schema, original timestamps | Unchanged |
| Local source and data paths | Retain existing PCAP-Analytics directories |
| GitHub repository and default branch | Retain PCAP-Analytics and pcap-scaffold for this checkpoint |
| Historical reports, screenshots and validation records | Preserve as originally recorded |
| Weather installer and lifecycle scripts, inherited VERSION | Historical migration inputs; do not execute or advertise as a validated OSIRIS installer |

Changing Compose project names could create new named volumes or parallel containers. Changing Elasticsearch index or saved-object IDs could detach existing evidence or links. A physical rename is a separate migration requiring backups, identity mapping, consumer review and rollback validation. No data relocation or destructive runtime operation is part of this checkpoint.

**Production-fork determination (user approved):** the current research branch receives branding only. When the production fork is created and rebuilt, replace legacy runtime names, image tags, paths, dashboard and datasource identifiers and index namespaces with OSIRIS equivalents as appropriate for a clean deployment. Validate provisioning, migration or compatibility mappings for retained evidence, and teardown/reconstitution before promotion. Do not rename or redeploy the existing research stack merely to align its internal names.

## Proposed optional TMI contract

OSIRIS continues to ingest and normalize captures without external telemetry. A future runner may consume a versioned capture anchor manifest (capture UUID, source SHA-256, exact first/last timestamps and coverage) and invoke the independent TMI acquisition appliance. TMI may also discover overlapping captures in reverse by indexing existing manifests. Evidence returned by TMI is a separate versioned bundle; it does not replace packet observations or imply causation.

This checkpoint establishes naming and ownership boundaries, not a new runtime feature. Historical validation is retained rather than rewritten.


## Related documents

- [PROJECT-CHARTER](PROJECT-CHARTER.md)
- [DECISIONS](DECISIONS.md)
- [ROADMAP](ROADMAP.md)
