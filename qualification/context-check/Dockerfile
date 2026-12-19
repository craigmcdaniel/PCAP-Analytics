FROM python:3.13-alpine@sha256:2dafa4c95926379dcc636436837cce19e084c7c42cf65f141e011529febca06e
COPY . /context
RUN test -f /context/pcap-processor.py \
 && test -f /context/processor/api.py \
 && test ! -e /context/.env.sentinel \
 && test ! -e /context/captures/sentinel.pcap \
 && test ! -e /context/qualification/sentinel.txt \
 && test ! -e /context/tests/sentinel.txt \
 && test ! -e /context/.git
