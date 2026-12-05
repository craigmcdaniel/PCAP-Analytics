from pathlib import Path
p=Path("Dockerfile.historical")
s=p.read_text().replace("USER 10001","COPY historical_api.py /app/historical_api.py\nUSER 10001\nCMD [\"python\", \"/app/historical_api.py\"]")
p.write_text(s)
p=Path("compose.yaml")
s=p.read_text().replace("  prometheus:\n", """  historical:
    build:
      context: .
      dockerfile: Dockerfile.historical
    image: thoth-pcap-history:0.1-dev
    volumes:
      - type: bind
        source: ${PCAP_DATA_ROOT:?Set PCAP_DATA_ROOT}
        target: /data
        read_only: true
        bind:
          create_host_path: false
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    mem_limit: 512m
    cpus: 2.0
  prometheus:
""",1)
p.write_text(s)
