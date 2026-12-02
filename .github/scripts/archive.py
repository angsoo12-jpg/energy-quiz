import json, urllib.request, os
TOPIC = "energyquiz-97gtezju1q"
path = "scores.json"
data = json.load(open(path)) if os.path.exists(path) else []
seen = {r["id"] for r in data}
req = urllib.request.Request(f"https://ntfy.sh/{TOPIC}/json?poll=1&since=all", headers={"User-Agent": "energy-quiz-archiver"})
added = 0
for line in urllib.request.urlopen(req, timeout=30).read().decode().splitlines():
    try:
        m = json.loads(line)
        if m.get("event") != "message" or m["id"] in seen: continue
        r = json.loads(m["message"])
        n, s, c = r.get("n"), r.get("s"), r.get("c")
        if not (isinstance(n, str) and 1 <= len(n) <= 8 and isinstance(s, (int, float)) and 0 <= s <= 6000 and isinstance(c, int) and 0 <= c <= 30): continue
        data.append({"id": m["id"], "n": n, "s": int(s), "c": c, "m": int(r.get("m", 0) or 0), "t": int(r.get("t") or m["time"] * 1000), "dur": int(r.get("dur", 0) or 0)})
        seen.add(m["id"]); added += 1
    except Exception:
        pass
data.sort(key=lambda r: r["t"])
json.dump(data, open(path, "w"), ensure_ascii=False, separators=(",", ":"))
print("added", added, "total", len(data))
