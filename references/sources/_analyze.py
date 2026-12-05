import json, re, collections, os
base = r"C:/Users/Leeyj/Documents/deepseek-harness/蒸馏skill/ruisibai-perspective/references/sources"
flat = []
for n in ["cat-p1-10.json", "cat-p11-30.json"]:
    o = json.load(open(os.path.join(base, n), encoding="utf-8"))
    for arr in o.values():
        flat.extend(arr)
seen = {}
for x in flat:
    if x.get("b"): seen[x["b"]] = x
v = list(seen.values())
withd = [x for x in v if (x.get("s") or "").strip()]
titles = [x.get("t") or "" for x in v]
descs = [(x.get("s") or "").strip() for x in v if (x.get("s") or "").strip()]
text = "\n".join(titles + descs)
probes = ["瑞哥","瑞斯拜","瑞思拜","老己","宝宝","同学","大家","各位","一定","记得","背","练","更新","永久","讲义","评论区","置顶","购买","免费","完","第","讲","篇","课","天","音频","模板","预测","真题","外刊","技巧","满分","过级","成绩","作文","翻译","听力","阅读","词汇"]
pc = {p: text.count(p) for p in probes}
# sentence-level stats on descs
sents = [s for d in descs for s in re.split(r"[。！？\n]", d) if s.strip()]
lens = [len(s) for s in sents]
def avg(a): return round(sum(a)/max(len(a),1), 1)
emoji = sum(1 for ch in text if ord(ch) > 0x1F000)
punct = {p: text.count(p) for p in ["，","。","！","？","…","：","、","—"]}
# template groups
tmpl = collections.Counter()
for d in descs:
    key = d[:18]
    tmpl[key] += 1
top = tmpl.most_common(12)
print(json.dumps({"videos": len(v), "withDesc": len(withd), "descCoverage": round(len(withd)/len(v), 3), "avgTitleLen": avg([len(t) for t in titles]), "avgSentLen": avg(lens), "sentCount": len(sents), "probes": pc, "emoji": emoji, "punct": punct, "topDescPrefixes": top}, ensure_ascii=False, indent=1))
print("---SAMPLE-TITLES---")
for t in titles[:1]: pass
early = sorted([x for x in v if (x.get("d") or "") < "2026-01-01"], key=lambda x: x.get("d") or "")
print(json.dumps([{"d": x["d"], "t": x["t"]} for x in early[:12]], ensure_ascii=False, indent=1))
