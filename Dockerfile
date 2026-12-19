# syntax=docker/dockerfile:1.7
ARG SOURCE_DATE_EPOCH=0
FROM python:3.13-alpine@sha256:2dafa4c95926379dcc636436837cce19e084c7c42cf65f141e011529febca06e
ARG SOURCE_DATE_EPOCH

RUN --mount=type=bind,source=apk-packages.lock.json,target=/tmp/apk-packages.lock.json,ro \
    --mount=type=bind,source=scripts/install-locked-apks.py,target=/tmp/install-locked-apks.py,ro \
    --mount=type=bind,source=scripts/normalize-image-timestamps.py,target=/tmp/normalize-image-timestamps.py,ro \
    python3 /tmp/install-locked-apks.py /tmp/apk-packages.lock.json "$SOURCE_DATE_EPOCH" \
    && rm -rf /usr/local/lib/python3.13/site-packages/pip \
              /usr/local/lib/python3.13/site-packages/pip-*.dist-info \
              /usr/local/lib/python3.13/ensurepip/_bundled \
              /usr/local/bin/pip /usr/local/bin/pip3 /usr/local/bin/pip3.13 \
    && addgroup -S pcap \
    && adduser -S -G pcap pcap \
    && mkdir -p /data /app \
    && chown pcap:pcap /data \
    && python3 /tmp/normalize-image-timestamps.py "$SOURCE_DATE_EPOCH" \
    && test ! -e /var/log/apk.log

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PCAP_DATA_DIR=/data

WORKDIR /app
COPY app/ /app/
RUN find /app -exec touch -h -d "@$SOURCE_DATE_EPOCH" {} +

USER pcap
STOPSIGNAL SIGTERM
HEALTHCHECK --interval=30s --timeout=3s --start-period=8s --retries=3 \
  CMD ["python3", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:9190/health', timeout=2)"]

CMD ["python3", "/app/pcap-processor.py"]
