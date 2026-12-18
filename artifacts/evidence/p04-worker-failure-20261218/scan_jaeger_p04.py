"""Read Jaeger over the fly proxy for every P04 service; report key names and needle hits, never values."""
import json, urllib.request, collections
needles = ["requested permanent fake failure", "fail_step", "phase 011 probe", "Bearer ", "eyJ", "password", "client_secret", "@", "P04_API_TOKEN"]
base = "http://localhost:16686/api"
services = [s for s in json.load(urllib.request.urlopen(f"{base}/services", timeout=60))["data"] or [] if s != "jaeger"]
out = {"services": {}, "hits": [], "keys": collections.Counter(), "log_keys": collections.Counter(), "error_spans": 0, "exception_message_values": 0}
for svc in services:
    d = json.load(urllib.request.urlopen(f"{base}/traces?service={svc}&limit=1500&lookback=1h", timeout=60))["data"]
    spans = 0; names = collections.Counter()
    for t in d:
        for s in t["spans"]:
            spans += 1; names[s["operationName"]] += 1
            tags = {tag["key"]: str(tag["value"]) for tag in s.get("tags", [])}
            if tags.get("otel.status_code") == "ERROR" or tags.get("error") == "true": out["error_spans"] += 1
            for k, v in tags.items():
                out["keys"][k] += 1
                if k == "exception.message" and v: out["exception_message_values"] += 1
                out["hits"] += [(svc, s["operationName"], "tag", k, n) for n in needles if n in v]
            for lg in s.get("logs", []):
                for f in lg.get("fields", []):
                    out["log_keys"][f["key"]] += 1
                    v = str(f["value"])
                    if f["key"] == "exception.message" and v: out["exception_message_values"] += 1
                    out["hits"] += [(svc, s["operationName"], "log", f["key"], n) for n in needles if n in v]
    out["services"][svc] = {"traces": len(d), "spans": spans, "top_operations": names.most_common(10)}
out["keys"] = dict(out["keys"]); out["log_keys"] = dict(out["log_keys"])
print(json.dumps(out, indent=1))
