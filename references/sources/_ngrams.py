import json, re, collections, os
base = r"C:/Users/Leeyj/Documents/deepseek-harness/蒸馏skill/ruisibai-perspective/references/sources"
flat = []
for n in ["cat-p1-10.json", "cat-p11-30.json"]:
    o = json.load(open(os.path.join(base, n), encoding="utf-8"))
    for arr in o.values(): flat.extend(arr)
seen = {}
for x in flat:
    if x.get("b"): seen[x["b"]] = x
v = list(seen.values())
titles = [x.get("t") or "" for x in v]
cnt = collections.Counter()
for t in titles:
    for n in (2,3,4):
        for i in range(len(t)-n+1):
            g = t[i:i+n]
            if re.search(r"[\u4e00-\u9fa5]", g) and not g.startswith("第"):
                cnt[g] += 1
print("NGRAMS:", json.dumps([g for g,c in cnt.most_common(80) if c >= 10], ensure_ascii=False))
prefs = ["大家可以先写后看", "一共五篇都会更新在这个合集里面", "四级阅读系统课", "26上 四级阅读 第一讲", "26上 6级阅读 第一讲", "26下最新听力课"]
for p in prefs:
    hits = [x for x in v if (x.get("s") or "").startswith(p)]
    if hits:
        x = hits[0]
        print("=== ", p, " | ", x.get("b"), x.get("d"), x.get("t"))
        print(x.get("s"))
