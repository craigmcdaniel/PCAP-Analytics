from pathlib import Path
p = Path("processor/dissector.py")
s = p.read_text()
s = s.replace("from .config import ROOT", "from .config import ROOT\nfrom .temporal import aggregate")
s = s.replace("        temp.replace(output)\n", "        temp.replace(output)\n        bucket_count = aggregate(output, output.with_suffix('.seconds.jsonl'))\n")
s = s.replace('return {"packets":packets', 'return {"bucket_count":bucket_count,"packets":packets')
p.write_text(s)
