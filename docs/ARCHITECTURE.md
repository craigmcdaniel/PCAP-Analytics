# OSIRIS architecture

Historical architectural baseline; current validated behavior is documented in the README and empirical reports.

Proposed flow: upload -> immutable capture storage -> asynchronous processing (TShark; Zeek evaluation) -> normalized event dataset -> aggregate exporter -> Prometheus -> Grafana. Optional Elasticsearch indexes detailed events. Keep capture storage on H:\PCAP-Analytics and source on G:\Projects\PCAP-Analytics. Bind prototype upload locally; validate inputs, isolate parser, impose resource limits and avoid exposing capture contents publicly. Existing Compose and installer are migration inputs, not deployment-ready.
