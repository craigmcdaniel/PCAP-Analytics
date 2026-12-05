"""One-time OSIRIS identity migration, preserving operational identifiers."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def change(path, replacements):
    p = ROOT / path
    old = p.read_text(encoding="utf-8")
    new = old
    for before, after in replacements:
        if before not in new:
            if after in new:
                continue
            raise ValueError(f"{path}: expected text absent: {before}")
        new = new.replace(before, after)
    if new != old:
        p.write_text(new, encoding="utf-8")
        print(path)

change("README.md", [
    ("# THOTH \u2014 PCAP Analytics", "# OSIRIS \u2014 PCAP Analytics\n\n**Observational System for Indexed Reconstruction of Internet Sessions.**\n\nFormerly THOTH PCAP Analytics; derived from THOTH Weather."),
    ("THOTH explores", "OSIRIS explores"),
    ("The THOTH philosophy", "The OSIRIS philosophy"),
    ("THOTH transforms", "OSIRIS transforms"),
    ("matching THOTH.", "matching OSIRIS."),
    ("the THOTH core stack", "the OSIRIS core stack (original THOTH PCAP runtime identifiers)"),
    ("TShark + THOTH processor", "TShark + OSIRIS processor"),
    ("THOTH is also an experiment", "OSIRIS is also an experiment"),
    ("not a THOTH runtime dependency", "not an OSIRIS runtime dependency"),
    ("## Empirical validation", "## Relationship to temporal evidence acquisition\n\nOSIRIS owns packet ingestion, normalization and packet-to-frame reconstruction. TMI (Temporal Memory Index) is a separate research appliance for optional acquisition of temporally related evidence from other sources. Forward and reverse discovery are proposed, not implemented OSIRIS integrations. OSIRIS does not require TMI or a live observability backend to process captures. A future integration should exchange versioned anchor and evidence manifests rather than grant OSIRIS access to the Docker socket.\n\n## Empirical validation"),
    ("## Technical documentation", "## Naming and compatibility\n\nOSIRIS is the project identity adopted on December 5, 2026. Existing Compose project and image names, dashboard UIDs, datasource UIDs, metric names, Elasticsearch indices, local storage paths and historical screenshots retain their original identifiers. This avoids accidental deployment duplication, orphaned volumes or broken evidence links. The GitHub repository path and branch are unchanged in this checkpoint. The inherited weather installer and release version are historical migration inputs, not an OSIRIS release.\n\n## Technical documentation\n\n- [OSIRIS naming decision and compatibility inventory](docs/OSIRIS-IDENTITY.md)"),
])
change("docs/PROJECT-CHARTER.md", [
    ("# Project charter", "# OSIRIS project charter"),
    ("Build a portable offline PCAP analytics appliance", "Build OSIRIS (Observational System for Indexed Reconstruction of Internet Sessions), a portable offline PCAP analytics appliance"),
])
change("docs/ARCHITECTURE.md", [
    ("# Architecture", "# OSIRIS architecture\n\nHistorical architectural baseline; current validated behavior is documented in the README and empirical reports."),
])
change("docs/ROADMAP.md", [
    ("# Roadmap", "# OSIRIS roadmap"),
    ("Each phase requires", "7. Optional TMI integration: exchange versioned capture anchors and evidence bundles without introducing a mandatory runtime dependency. Reverse temporal discovery remains a TMI responsibility.\n\nEach phase requires"),
])
change("docs/DECISIONS.md", [
    ("Accepted means explicitly agreed", "- ADR-008 Accepted: adopt OSIRIS (Observational System for Indexed Reconstruction of Internet Sessions) as the PCAP appliance identity. Preserve existing deployment and evidence identifiers until a separate migration is validated.\n- ADR-009 Proposed: use versioned temporal anchors and evidence bundles for optional TMI enrichment; no Docker socket or mandatory TMI runtime dependency.\n\nAccepted means explicitly agreed"),
])
change("RELEASE_NOTES.md", [
    ("# THOTH Weather Release Notes", "# OSIRIS research checkpoints and inherited release notes\n\n## 2026-12-05 — OSIRIS identity\n\nProject branding adopted; no new binary release, runtime namespace migration or installer validation claimed. See [identity decision](docs/OSIRIS-IDENTITY.md).\n\n## Inherited THOTH Weather release history\n\nThe versioned entries below belong to the upstream weather appliance, not to an OSIRIS release."),
])
for path in ("grafana/dashboards/thoth-network.json", "grafana/dashboards/thoth-pcap.json", "scripts/configure-historical-grafana.py", "scripts/configure-observability.py"):
    p = ROOT / path
    old = p.read_text(encoding="utf-8")
    new = old.replace("THOTH PCAP Network Analytics","OSIRIS Network Analytics").replace("THOTH PCAP Operations","OSIRIS Operations")
    if old != new:
        p.write_text(new, encoding="utf-8")
        print(path)
