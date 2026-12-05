$ErrorActionPreference = 'Stop'
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --entrypoint python3 thoth-pcap:0.1-dev -c "from processor.api import Handler,worker; from processor.config import MAX_BYTES; assert MAX_BYTES == 50000000; print('Processor imports and size configuration OK')"
if ($LASTEXITCODE -ne 0) { throw 'Processor import test failed' }
