---
id: OSIRIS-TEST-001
project: OSIRIS
type: test-plan
created: 2026-12-05
---

# Test plan

Use synthetic or authorized fixtures only. Verify valid PCAP and PCAPNG, empty/truncated/malformed inputs, exact size boundary and one byte over, duplicate upload handling, timestamp precision, deterministic output, parser failure and timeout, bounded memory/disk use, no path traversal via filenames, and no raw payload leakage in logs. Compare frame counts and timestamps with independent parser output. Verify dashboard aggregates against fixture totals. Test clean installation, restart persistence, uninstall boundaries and checksum mismatch rejection in disposable environment. Record fixture hashes, versions, duration, peak memory and results. No tests executed yet.


## Related documents

- [PROJECT-CHARTER](PROJECT-CHARTER.md)
- [ARCHITECTURE](ARCHITECTURE.md)
- [ROADMAP](ROADMAP.md)
