"""Validasi data.json dashboard Trending Berita Indonesia & Dunia.
Pemakaian: python scripts/validate.py data.json
"""
import json, sys

def main(path):
    d = json.load(open(path, encoding="utf-8"))
    ids = {n["id"] for n in d["nodes"]}
    assert len(ids) == len(d["nodes"]), "id topik ganda"
    for l in d["links"]:
        assert len(l) == 5 and l[0] in ids and l[1] in ids and l[4] in ("co", "entity"), f"link tidak valid: {l}"
    for n in d["nodes"]:
        s = n["score"]
        w = round(1 + 9 * (0.60 * s["sebaran"] + 0.25 * s["volume"] + 0.15 * s["populer"]), 1)
        assert abs(w - n["w"]) <= 0.1, f"rumus skor tidak cocok: {n['id']}"
        assert n["nOutlets"] >= 2, f"topik kurang dari 2 media: {n['id']}"
        assert n["scope"] in ("id", "world"), f"scope tidak valid: {n['id']}"
    urls = [a["u"] for n in d["nodes"] for a in n["articles"]] + [r["u"] for r in d["radar"]] + [m["src"] for m in d["metrics"]]
    bad = [u for u in urls if not u.startswith(("http://", "https://"))]
    assert not bad, f"URL tidak valid: {bad[:3]}"
    print(f"OK — {len(d['nodes'])} topik, {len(d['links'])} kaitan, {d['stats']['articles']} artikel, {len(urls)} URL")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data.json")
