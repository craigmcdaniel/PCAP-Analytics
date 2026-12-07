---
id: OSIRIS-HTTP-TRANSACTIONS-001
project: OSIRIS
type: design
created: 2026-12-05
---

# HTTP transaction correlation
2026-12-05. TShark two-pass offline dissection explicitly decodes TCP port 32168 as HTTP for the CPAI workload. Added request_in, response_in and http.time fields. Output <capture-id>.http.jsonl links response to request by capture ID, TCP stream and request frame reference. Preserves method, response code, frame IDs, exact epochs, observed frame-to-frame latency and TShark reported time. Unmatched requests/responses remain separate records. No URL, headers or body exported. Latency is not pure inference time. First field occurrence only; multiple HTTP messages per frame, interim responses, TLS, HTTP/2, negative timestamps and incomplete reassembly require further validation. Port override is workload-specific and should become configurable. Older normalized datasets require redissection. Synthetic normalized-row test checks matching, cross-stream rejection, unmatched records and exact decimal latency. ARP regression test checks dissection compatibility; real HTTP PCAP validation pending. Running service unchanged.


## Related documents

- [DATA-MODEL](DATA-MODEL.md)
- [TCP-CONVERSATIONS](TCP-CONVERSATIONS.md)
- [FRAME-EVIDENCE-VALIDATION](FRAME-EVIDENCE-VALIDATION.md)
