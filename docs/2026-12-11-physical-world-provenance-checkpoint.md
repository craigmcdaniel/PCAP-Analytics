# Physical-world provenance research checkpoint

Date: 2026-12-11
Status: Conceptual research checkpoint. No new sensors, services, integrations, or deployments authorized or performed.

## Core idea
Extend the existing OSIRIS/TMI evidence model beyond network observations into a physical-world, multi-sensor provenance experiment. Use a persistent 24/7 baseline and independent observations to establish what was observed, when and where it was observed, how observations relate, and which evidence supports each derived conclusion.

The organizing principle is provenance: preserve source observations and their lineage; represent correlation and inference as separate, inspectable records. Correlation is not causation. A derived estimate must retain its assumptions, uncertainty/confidence, method/version, and references to supporting evidence.

## Existing capabilities to reuse (verify current state before implementation)
- Frigate / Blue Iris: camera observations and image artifacts.
- Node-RED / MQTT: event transport and integration.
- PCAP-Analytics / OSIRIS: packet evidence, temporal analysis, normalized outputs and JSONL interchange.
- DuckDB, Elasticsearch/Kibana and Grafana: analytical storage, search and visualization.
- TMI / Hindsight: temporal relationships and retained, evidence-linked knowledge.

This is an integration/research direction, not a claim that a unified physical-world provenance engine already exists.

## Proposed observation sources
- Camera snapshots/video with original timestamps, camera identity, calibration and installation metadata.
- LIDAR/depth observations where available.
- GPS or surveyed reference points, with accuracy metadata.
- Solar geometry (azimuth/zenith/elevation) calculated for a stated time and location.
- Shadow geometry, known landmarks and camera perspective as additional constraints.
- Network/service telemetry when relevant to the event.

Solar and shadow geometry can constrain orientation, time or location estimates when camera calibration, scene geometry and suitable reference information exist. A shadow alone does not establish GPS coordinates. Each sensor has distinct error characteristics; do not collapse them into a falsely precise single value.

## Data and provenance contract
1. Preserve original artifacts byte-for-byte; calculate cryptographic hashes and retain acquisition metadata.
2. Keep source observations immutable and separately addressable.
3. Normalize transport through versioned JSON/JSONL records without overwriting source values or original timestamps.
4. Store derived observations separately, with method/version, parameters, uncertainty, and explicit source-record references.
5. Record clock source, timezone/UTC representation, synchronization status and estimated clock error.
6. Distinguish observed, measured, calculated, inferred and human-annotated fields.
7. Make every dashboard drill-down lead back to the source artifact and its provenance chain.

## First experiment: one fixed camera, one known scene
- Select an authorized camera and a stable, documented scene.
- Record camera location, orientation and calibration status; obtain an independent geographic reference.
- Collect timestamped snapshots over a period with changing solar elevation/azimuth.
- Calculate solar geometry for the recorded timestamps and reference location.
- Measure visible shadow direction/length only where the object geometry and image calibration support it.
- Compare derived constraints with the independent reference and report residuals/uncertainty.
- Add LIDAR/depth or additional camera perspectives only after the single-camera baseline is repeatable.
- Publish a small synthetic/demo dataset first; do not expose private camera footage or unrelated network captures.

## Integration direction
Camera/LIDAR/GPS/telemetry -> Node-RED/MQTT -> versioned JSONL observation records -> OSIRIS/TMI evidence and temporal links -> Hindsight evidence-grounded retrieval -> Grafana investigation view.

Hindsight is a knowledge/retrieval layer, not the authoritative evidence store. It should retain conclusions with links to their supporting observations and allow updated conclusions when new evidence arrives.

## Open questions
- Which existing camera provides a stable, authorized test scene?
- Is camera calibration and a surveyed/GPS reference available?
- What timestamp accuracy and synchronization can each source actually provide?
- Is LIDAR already available, or should it remain an optional later phase?
- What is the smallest versioned observation schema that supports raw evidence, derived geometry and uncertainty without over-architecting?

## Guardrails
- Local-first; no AWS deployment or public release in this checkpoint.
- No new infrastructure until the first experiment demonstrates a measurable need.
- Preserve original evidence; never silently normalize away anomalies.
- No person identification or tracking is required for this experiment. Use a fixed scene and non-identifying objects/landmarks.
- Treat all location estimates as estimates with explicit uncertainty, not proof of a person's identity or movements.

## Next action
Interview the project owner to select the first camera/scene and establish available calibration, GPS/reference and timestamp sources. Then write a minimal experiment plan and acceptance criteria before implementation.
