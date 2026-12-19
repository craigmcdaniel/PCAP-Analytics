# Storage contract

The default data root is /data. The application creates captures/incoming, output and manifests beneath that root. Source files are retained separately from normalized packet JSONL, temporal aggregates, TCP summaries and HTTP transaction summaries. The API writes manifests and temporary processing files under the data root.

For deployments, mount the source capture directory read-only and keep derived artifacts on a separately owned persistent volume. Restrict filesystem permissions to the processor identity. Maintain backups and retention outside the processor until application-level retention and quota controls exist. No destructive cleanup is enabled.