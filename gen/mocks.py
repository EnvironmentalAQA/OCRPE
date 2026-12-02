"""Assemble mock papers to the H555 structure.

  Paper 1 (90): Section A five 2-mark questions; Section B three 20-mark structured questions; Section C one 20-mark extended response
  Papers 2 and 3 (60): Section A five 2-mark questions; Section B two 20-mark structured questions; Section C one 10-mark extended response
Bank questions say which section they belong to with Q.kind: "short" (2 marks), "struct" (20-mark structured), "ext" (extended response).
Choices are least-used first (with topics spread across the paper) and every set is reproducible."""
import random
from collections import Counter
from bank.topics import BY_SLUG, PAPERS

LAYOUT = {1: (5, 3, 20), 2: (5, 2, 10), 3: (5, 2, 10)}


def sec(q):
    return BY_SLUG[q.topic]["module"]


def eligible(q, paper):
    return sec(q) in PAPERS[paper]["sections"]


def choose(pool, k, rng, used, spread=True):
    cands = pool[:]
    rng.shuffle(cands)
    cands.sort(key=lambda q: used[q.id] + rng.random() * 0.8)
    out, seen = [], Counter()
    for q in cands:
        if len(out) == k:
            break
        if spread and seen[q.topic] >= 1 and len({c.topic for c in cands}) >= k:
            continue
        out.append(q)
        seen[q.topic] += 1
    if len(out) < k:
        out += [q for q in cands if q not in out][:k - len(out)]
    return out if len(out) == k else []


def assemble(paper, n, questions, used, option=None, seed=0):
    rng = random.Random(1000 * paper + n + seed)
    na, nb, ext_marks = LAYOUT[paper]
    pool = [q for q in questions if eligible(q, paper)]
    a = choose([q for q in pool if q.kind == "short"], na, rng, used)
    b = choose([q for q in pool if q.kind == "struct" and q.marks == 20], nb, rng, used)
    c = choose([q for q in pool if q.kind == "ext" and q.marks == ext_marks], 1, rng, used, spread=False)
    ok = bool(a and b and c)
    a = sorted(a, key=lambda q: BY_SLUG[q.topic]["order"])
    b = sorted(b, key=lambda q: BY_SLUG[q.topic]["order"])
    qs = a + b + c
    for x in qs:
        used[x.id] += 1
    marks = sum(q.marks for q in qs)
    d = round(sum(q.d * q.marks for q in qs) / (marks or 1))
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    sections = [("SECTION A", 0), ("SECTION B", len(a)), ("SECTION C", len(a) + len(b))]
    return {"id": f"P{paper}-{n:02d}", "paper": paper, "n": n, "questions": qs, "mcqs": [], "essays": [], "marks": marks if ok else 0,
            "printed": marks, "sections": sections, "option": None, "d": max(1, min(5, d)), "topics": topics, "ok": ok}
