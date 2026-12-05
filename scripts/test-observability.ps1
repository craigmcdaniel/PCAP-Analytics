$ErrorActionPreference='Stop'
Set-Location G:\Projects\PCAP-Analytics
$env:PCAP_DATA_DIR='H:\PCAP-Analytics'
python -c "import pathlib; p=pathlib.Path('tests/test_api.py'); exec(p.read_text().replace('pathlib.Path(\x22/data\x22)','pathlib.Path(r\x22H:\\PCAP-Analytics\x22)'))"
if ($LASTEXITCODE -ne 0) {throw 'Synthetic test failed'}
(Invoke-WebRequest -UseBasicParsing http://127.0.0.1:9190/metrics).Content
