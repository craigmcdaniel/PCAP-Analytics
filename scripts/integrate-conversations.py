from pathlib import Path
p=Path("processor/dissector.py")
s=p.read_text().replace("from .temporal import aggregate","from .temporal import aggregate\nfrom .conversations import aggregate_tcp").replace("        return {\"bucket_count\":bucket_count", "        tcp_count = aggregate_tcp(output, output.with_suffix('.tcp.jsonl'))\n        return {\"tcp_stream_count\":tcp_count,\"bucket_count\":bucket_count")
p.write_text(s)
