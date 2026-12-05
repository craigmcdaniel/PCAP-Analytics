from pathlib import Path
import json
p=Path("compose.yaml")
s=p.read_text().replace("      GF_USERS_ALLOW_SIGN_UP:", "      GF_PLUGINS_PREINSTALL_SYNC: yesoreyeram-infinity-datasource\n      GF_USERS_ALLOW_SIGN_UP:")
p.write_text(s)
Path("grafana/provisioning/datasources/historical.yml").write_text("""apiVersion: 1
datasources:
  - name: THOTH Historical
    uid: thoth-history
    type: yesoreyeram-infinity-datasource
    access: proxy
    url: http://historical:9191
    jsonData:
      allowedHosts:
        - http://historical:9191
""")
ds={"type":"yesoreyeram-infinity-datasource","uid":"thoth-history"}
def target(ref,columns):
    return {"refId":ref,"datasource":ds,"type":"json","source":"url","parser":"backend","format":"timeseries","url":"http://historical:9191/seconds?capture_id=${capture}&start=${__from:date:seconds}&end=${__to:date:seconds}","columns":[{"selector":"bucket_epoch","text":"Time","type":"timestamp_epoch_s"}]+[{"selector":c,"text":c,"type":"number"} for c in columns]}
panels=[]
for i,(title,cols,unit) in enumerate([("Packets per second",["packets"],"pps"),("Frame bytes per second",["frame_bytes"],"Bps"),("Frame size",["min_frame_bytes","avg_frame_bytes","max_frame_bytes"],"bytes")]):
    panels.append({"id":i+1,"title":title,"type":"timeseries","datasource":ds,"gridPos":{"x":0,"y":i*8,"w":24,"h":8},"targets":[target("A",cols)],"fieldConfig":{"defaults":{"unit":unit},"overrides":[]}})
dashboard={"uid":"thoth-network","title":"THOTH PCAP Network Analytics","schemaVersion":39,"timezone":"utc","time":{"from":"now-1h","to":"now"},"panels":panels,"templating":{"list":[{"name":"capture","label":"Capture UUID","type":"textbox","query":"","current":{"text":"","value":""}}]}}
Path("grafana/dashboards/thoth-network.json").write_text(json.dumps(dashboard,indent=2)+"\n")
