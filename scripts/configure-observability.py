from pathlib import Path
import json
p=Path("processor/api.py")
s=p.read_text()
s=s.replace("lock = threading.Lock()",'''lock = threading.Lock()
stats = {"completed_total": 0, "failed_total": 0, "packets_total": 0, "frame_bytes_total": 0, "processing_seconds_total": 0, "active": 0, "last_seconds": 0, "last_packets": 0, "last_frame_bytes": 0}
protocols = {}

def metrics():
    with lock:
        lines = ["# TYPE pcap_queue_depth gauge", f"pcap_queue_depth {jobs.qsize()}"]
        for key, value in stats.items():
            kind = "counter" if key.endswith("_total") else "gauge"
            lines.extend([f"# TYPE pcap_{key} {kind}", f"pcap_{key} {value}"])
        lines.append("# TYPE pcap_protocol_packets_total counter")
        for key, value in sorted(protocols.items()):
            lines.append("pcap_protocol_packets_total{protocol=" + json.dumps(key) + "} " + str(value))
        return "\\n".join(lines) + "\\n"
''')
s=s.replace('        start = time.monotonic()', '        start = time.monotonic()\n        with lock:\n            stats["active"] = 1')
s=s.replace('            save(record)\n            jobs.task_done()', '''            save(record)
            with lock:
                stats["active"] = 0
                stats["last_seconds"] = record["processing_seconds"]
                stats["processing_seconds_total"] += record["processing_seconds"]
                stats[record["status"] + "d_total" if record["status"] == "complete" else "failed_total"] += 1
                if record["status"] == "complete":
                    summary = record["summary"]
                    for key in ("packets", "frame_bytes"):
                        stats[key + "_total"] += summary[key]
                        stats["last_" + key] = summary[key]
                    for key, count in summary["protocols"].items():
                        protocols[key] = protocols.get(key, 0) + count
            jobs.task_done()''')
s=s.replace('return self.reply(200,"# TYPE pcap_queue_depth gauge\\npcap_queue_depth "+str(jobs.qsize())+"\\n","text/plain")','return self.reply(200,metrics(),"text/plain")')
s=s.replace('if record["status"] in ("queued","processing"):', 'if record["status"] in ("queued","processing"):')
s=s.replace('        record = load(path.stem)\n', '        if path.name.endswith(".capture.json"):\n            continue\n        record = load(path.stem)\n')
s=s.replace('glob("*.json")])','glob("*.json") if not p.name.endswith(".capture.json")])')
p.write_text(s)
panels=[]
for i,(title,expr,unit) in enumerate([
("Processor availability","up{job=\"pcap-processor\"}","none"),("Queue depth","pcap_queue_depth","short"),("Active jobs","pcap_active","short"),("Completed jobs","pcap_completed_total","short"),("Failed jobs","pcap_failed_total","short"),("Last processing duration","pcap_last_seconds","s"),("Last packet count","pcap_last_packets","short"),("Last frame bytes","pcap_last_frame_bytes","bytes"),("Last packets per second","pcap_last_packets / clamp_min(pcap_last_seconds, 0.000001)","pps"),("Last frame bytes per second","pcap_last_frame_bytes / clamp_min(pcap_last_seconds, 0.000001)","Bps"),("Protocol totals","pcap_protocol_packets_total","short")]):
    panels.append(dict(id=i+1,title=title,type="timeseries" if i==10 else "stat",gridPos=dict(x=(i%3)*8,y=(i//3)*5,w=8,h=5),datasource=dict(type="prometheus",uid="prometheus"),targets=[dict(refId="A",expr=expr,legendFormat="{{protocol}}" if i==10 else title)],fieldConfig=dict(defaults=dict(unit=unit),overrides=[])))
Path("grafana/dashboards/thoth-pcap.json").write_text(json.dumps(dict(title="THOTH PCAP Operations",uid="thoth-pcap",schemaVersion=39,panels=panels,tags=["pcap"],timezone="utc",refresh="5s",time={"from":"now-15m","to":"now"}),indent=2)+"\n")
