import json
from pathlib import Path
p=Path("grafana/dashboards/thoth-pcap.json")
d=json.loads(p.read_text())
for panel in d["panels"]:
    i=panel["id"]
    f=panel["fieldConfig"]["defaults"]
    if i==1:
        f["thresholds"]={"mode":"absolute","steps":[{"color":"red","value":None},{"color":"green","value":1}]}
    elif i==5:
        f["thresholds"]={"mode":"absolute","steps":[{"color":"green","value":None},{"color":"red","value":1}]}
    elif i!=11:
        f["color"]={"mode":"fixed","fixedColor":"blue"}
    if i in (4,5,11):
        panel["title"] += " (since processor start)"
    if i==9:
        panel["title"]="Last processing throughput (packets/s)"
    if i==10:
        panel["title"]="Last processing throughput (frame bytes/s)"
    if i in (9,10):
        panel["description"]="Processed volume divided by processing wall time, not captured network traffic rate."
        panel["targets"][0]["legendFormat"]=panel["title"]
        panel["targets"][0]["expr"] += " and (pcap_last_seconds > 0)"
p.write_text(json.dumps(d,indent=2)+"\n")
