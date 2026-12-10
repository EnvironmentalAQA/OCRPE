"""Download every public OCR A Level Physical Education (H555) question paper, mark scheme and examiners' report,
the sample assessment materials and the specification from ocr.org.uk into official-papers/.

The assessment page lists the A level (H555) documents first and the AS (H155) ones after the first
"Non-exam assessment" heading; only the A level block is kept.  Clean names:

    OCR-H555-{01|02|03}-{QP|MS|ER}-{JUN22..JUN25|NOV21}.pdf, OCR-H555-{01|02|03}-SAM.pdf (question paper + mark scheme in one)

01 Physiological factors affecting performance · 02 Psychological factors · 03 Socio-cultural issues.
Usage: python tools/fetch_ocr.py    (re-runnable)
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.ocr.org.uk"
PAGE = BASE + "/qualifications/as-and-a-level/physical-education-h155-h555-from-2016/assessment/"
SPEC = BASE + "/Images/234833-specification-accredited-a-level-gce-physical-education-h555.pdf"
OUT = os.path.join(ROOT, "official-papers")
UA = {"User-Agent": "Mozilla/5.0"}
PAPERS = {"physiological": "01", "psychological-factors": "02", "socio-cultural-issues": "03"}
KINDS = [("question-paper", "QP"), ("mark-scheme", "MS"), ("examiners-report", "ER")]


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def manifest(html):
    out, heading = [], ""
    for m in re.finditer(r'<h\d[^>]*>(.*?)</h\d>|<a[^>]+href="(/Images/[^"]+\.pdf)"[^>]*>(.*?)</a>', html, re.S):
        if m.group(1) is not None:
            heading = re.sub(r"<[^>]+>|\s+", " ", m.group(1)).strip()
            if heading.startswith("Non-exam assessment"):
                break                                    # the AS (H155) block follows
            continue
        href = m.group(2)
        low = href.lower()
        sm = re.match(r"(\d{4}) - (June|November) series", heading)
        series = ("JUN" if sm.group(2) == "June" else "NOV") + sm.group(1)[2:] if sm else ("SAM" if heading.startswith("Sample") else None)
        paper = next((v for k, v in PAPERS.items() if k in low), None)
        if not series or not paper:
            continue
        if series == "SAM":
            out.append({"name": f"OCR-H555-{paper}-SAM.pdf", "url": BASE + href})
            continue
        kind = next((v for k, v in KINDS if k in low), None)
        if kind:
            out.append({"name": f"OCR-H555-{paper}-{kind}-{series}.pdf", "url": BASE + href})
    seen, final = set(), []
    for r in out:
        if r["name"] not in seen:
            seen.add(r["name"])
            final.append(r)
    return final


# Older series that OCR no longer lists on the assessment page (kept on OCR's own server where it still has them,
# otherwise public mirrors).  JUN19 Paper 3 is left out: no public copy of its mark scheme was found.
EPP = "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/"
REV = "https://revisely.com/documents/papers/alevel/physical-education/ocr/"
OLDER = [
    ("OCR-H555-01-QP-JUN18.pdf", EPP + "536033-question-paper-physiological-factors-affecting-performance.pdf"),
    ("OCR-H555-01-MS-JUN18.pdf", EPP + "536057-mark-scheme-physiological-factors-affecting-performance.pdf"),
    ("OCR-H555-02-QP-JUN18.pdf", EPP + "536034-question-paper-psychological-factors-affecting-performance.pdf"),
    ("OCR-H555-02-MS-JUN18.pdf", EPP + "536091-mark-scheme-psychological-factors-affecting-performance.pdf"),
    ("OCR-H555-03-QP-JUN18.pdf", EPP + "536035-question-paper-socio-cultural-issues-in-physical-activity-and-sport.pdf"),
    ("OCR-H555-03-MS-JUN18.pdf", BASE + "/Images/515814-h555-03-markscheme.pdf"),
    ("OCR-H555-01-QP-JUN19.pdf", REV + "70037-a-level-paper-1-qp.pdf"),
    ("OCR-H555-01-MS-JUN19.pdf", REV + "44418-a-level-paper-1-ms.pdf"),
    ("OCR-H555-02-QP-JUN19.pdf", REV + "96908-a-level-paper-2-qp.pdf"),
    ("OCR-H555-02-MS-JUN19.pdf", REV + "38079-a-level-paper-2-ms.pdf"),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = manifest(get(PAGE).decode("utf-8", "replace"))
    rows += [{"name": n, "url": u} for n, u in OLDER]
    rows.append({"name": "OCR-H555-SPEC.pdf", "url": SPEC})
    for r in rows:
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["name"], e)
            continue
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["name"])
            continue
        open(path, "wb").write(data)
        print(f"  {r['name']:30s} {len(data) // 1024:6d} KB")
    json.dump(rows, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
