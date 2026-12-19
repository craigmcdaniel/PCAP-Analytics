import json, os, resource, struct, time, uuid
from pathlib import Path
from processor.dissector import process
from processor.config import ROOT

def pcap(count):
    eth = bytes.fromhex("ffffffffffff0200000000010806")
    arp = struct.pack("!HHBBH", 1, 0x0800, 6, 4, 1) + bytes.fromhex("020000000001c0000201") + bytes.fromhex("000000000000c0000202")
    frame = eth + arp
    header = struct.pack("<IHHIIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1)
    records=[]
    for i in range(count):
        sec=1700000000+i//1000000
        usec=i%1000000
        records.append(struct.pack("<IIII",sec,usec,len(frame),len(frame))+frame)
    return header+b"".join(records)

def main():
    incoming=ROOT/"captures"/"incoming"; out=ROOT/"output"
    incoming.mkdir(parents=True,exist_ok=True); out.mkdir(parents=True,exist_ok=True)
    report=[]
    for count in (2,1000,10000):
        cid="perf-"+str(count)
        payload=pcap(count)
        path=incoming/(cid+".pcap")
        path.write_bytes(payload)
        started=time.perf_counter()
        summary=process(cid)
        elapsed=time.perf_counter()-started
        output=out/(cid+".jsonl")
        report.append({"packets_requested":count,"packets_processed":summary["packets"],"input_bytes":len(payload),"normalized_output_bytes":output.stat().st_size,"processing_seconds":round(elapsed,6),"peak_python_rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,"summary_valid":summary["packets"]==count})
        path.unlink(missing_ok=True)
        for p in out.glob(cid+".*"): p.unlink(missing_ok=True)
    print(json.dumps({"results":report,"method":"direct processor pipeline in disposable network-none container; startup excluded; Python max RSS does not include child-process peak"}))
if __name__=="__main__": main()
