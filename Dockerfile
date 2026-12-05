FROM python:3.13-alpine
RUN apk add --no-cache tshark && addgroup -S pcap && adduser -S -G pcap pcap
WORKDIR /app
COPY pcap-processor.py /app/pcap-processor.py
COPY processor /app/processor
USER pcap
CMD ["python3", "/app/pcap-processor.py"]
