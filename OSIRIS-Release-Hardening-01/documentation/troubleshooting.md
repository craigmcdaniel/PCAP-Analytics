# Troubleshooting

- A malformed or incomplete capture returns a controlled validation error.
- A capture exceeding PCAP_MAX_BYTES is rejected.
- Processing failures are recorded in the manifest. Review the sanitized error type and container logs.
- If output storage is unavailable or full, stop new processing and preserve existing source captures and completed artifacts.
- If the API is unreachable, check container health and loopback port mapping. Do not expose it broadly to diagnose it.
- TShark should report 4.6.11 in the qualified candidate.
- Dagu Docker action requires access to Docker Engine. Do not expose the Docker socket to untrusted users.