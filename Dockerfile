# syntax=docker/dockerfile:1.7
FROM python:3.13-alpine@sha256:2dafa4c95926379dcc636436837cce19e084c7c42cf65f141e011529febca06e

RUN apk upgrade --no-cache \
    && apk add --no-cache tshark=4.6.11-r0 \
    && rm -rf /usr/local/lib/python3.13/site-packages/pip \
              /usr/local/lib/python3.13/site-packages/pip-*.dist-info \
              /usr/local/lib/python3.13/ensurepip/_bundled \
              /usr/local/bin/pip /usr/local/bin/pip3 /usr/local/bin/pip3.13 \
    && addgroup -S pcap \
    && adduser -S -G pcap pcap \
    && mkdir -p /data \
    && chown pcap:pcap /data

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PCAP_DATA_DIR=/data

WORKDIR /app
COPY pcap-processor.py /app/pcap-processor.py
COPY processor/ /app/processor/

USER pcap
STOPSIGNAL SIGTERM
HEALTHCHECK --interval=30s --timeout=3s --start-period=8s --retries=3 \
  CMD ["python3", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:9190/health', timeout=2)"]

CMD ["python3", "/app/pcap-processor.py"]
