from pathlib import Path
p=Path("processor/dissector.py")
s=p.read_text().replace("from .conversations import aggregate_tcp","from .conversations import aggregate_tcp\nfrom .http_transactions import correlate").replace('"http.response.code")','"http.response.code","http.request_in","http.response_in","http.time")').replace('["tshark","-n","-r",str(source),','["tshark","-n","-2","-r",str(source),"-d","tcp.port==32168,http",').replace('        return {"tcp_stream_count":tcp_count','        http_counts = correlate(output, output.with_suffix(".http.jsonl"))\n        return {"http_transactions":http_counts,"tcp_stream_count":tcp_count')
p.write_text(s)
