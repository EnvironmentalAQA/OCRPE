"""Download every public AQA A-level Psychology (7182) question paper, mark scheme and examiners' report, the two
specimen sets and the specification from aqa.org.uk into official-papers/.

AQA's assessment-resources page embeds a JSON list of its files (originalFilename + CDN url); we keep the
standard-format documents (not the modified/enlarged MQP papers) and save them under clean names:

    AQA-7182-{1|2|3}-{QP|MS|ER}-{NOV20..JUN25|SPEC|SPEC2}.pdf, AQA-7182-SPEC.pdf

Usage: python tools/fetch_aqa.py    (re-runnable: skips files already present)
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = "https://www.aqa.org.uk/subjects/psychology/a-level/psychology-7182/assessment-resources"
OUT = os.path.join(ROOT, "official-papers")
UA = {"User-Agent": "Mozilla/5.0"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def clean_name(orig):
    o = orig.upper()
    if "MQP" in o or "-EX" in o:
        return None
    if o.startswith("AQA-7181-7182-SP"):
        return "AQA-7182-SPEC.pdf"
    m = re.match(r"AQA-7182([123])-(SQP|SMS)(-2ND-SET)?\.PDF$", o)
    if m:
        return f"AQA-7182-{m.group(1)}-{'QP' if m.group(2) == 'SQP' else 'MS'}-{'SPEC2' if m.group(3) else 'SPEC'}.pdf"
    m = re.match(r"AQA-7182([123])R?-(QP|MS|W-MS|WRE)-((?:JUN|NOV)\d\d)\.PDF$", o)
    if m:
        kind = {"QP": "QP", "MS": "MS", "W-MS": "MS", "WRE": "ER"}[m.group(2)]
        return f"AQA-7182-{m.group(1)}-{kind}-{m.group(3)}.pdf"
    return None


def main():
    os.makedirs(OUT, exist_ok=True)
    html = get(PAGE).decode("utf-8", "replace").replace('\\"', '"')
    rows = {}
    for m in re.finditer(r'"originalFilename":"([^"]+)".{0,600}?"url":"(https://cdn\.sanity\.io/files/[^"]+)"', html):
        name = clean_name(m.group(1))
        if name and name not in rows:
            rows[name] = {"name": name, "orig": m.group(1), "url": m.group(2)}
    for r in sorted(rows.values(), key=lambda r: r["name"]):
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["orig"], e)
            continue
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["orig"])
            continue
        with open(path, "wb") as f:
            f.write(data)
        print(f"  {r['name']:34s} {len(data) // 1024:6d} KB  <- {r['orig']}")
    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump(sorted(rows.values(), key=lambda r: r["name"]), f, indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
