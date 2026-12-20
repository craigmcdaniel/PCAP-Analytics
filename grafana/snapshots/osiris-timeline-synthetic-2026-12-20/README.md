# OSIRIS Grafana review snapshot

This bundle records the OSIRIS timeline view rendered on 2026-12-20.

## Contents

- `preview.png` is the selected Grafana view, including traffic overview, per-second timeline, HTTP transactions, and frame metadata.
- `dashboard.json` is the provisioned OSIRIS timeline dashboard.
- `capture-manifest.json` identifies the synthetic preview capture.
- `frames.jsonl`, `seconds.jsonl`, and `http-transactions.jsonl` preserve the rows used by the panels.
- `bundle.json` describes the files, capture interval, selected UTC second, and row counts.

## Provenance

All data in this bundle is synthetic preview data. It contains no user PCAP and no packet payloads. The capture manifest SHA-256 is recorded in `bundle.json`.

## Loading

This folder is a portable review bundle. It is not a Grafana-native snapshot export and the current Grafana stack does not yet watch this folder for new bundles. The dashboard definition and data are preserved here so a folder-backed snapshot loader can be added without depending on the temporary preview containers.

The original preview was rendered in the OSIRIS Grafana instance on Infinity. The preview containers and tailnet serving route can be stopped after review.