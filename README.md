# OCR A-level Physical Education (H555) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated — never edit it by hand.

## Rebuild

```
python tools/fetch_ocr.py                # papers 01–03, mark schemes, reports (SAM, Nov 2021 – June 2025)
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
```

Preview: the `ocrpe-site` launch configuration (port 8801).

## What is where

- `bank/topics.py` – 7 sections, 28 topics across physiological factors (01), psychological factors (02) and socio-cultural issues (03).
- `bank/q_p1.py`, `q_p2p3.py` – practice questions: short, structured and the 10/20-mark extended (levels) questions.
- `bank/notes_pe.py` – notes and quick checks.
- `tools/past.py` – OCR splitter: bold question number (incl. starred "9*"), "(a)"/"(i)" parts, "[n]" marks.
- `gen/mocks.py` – kinds short / struct / ext laid out like each OCR paper (90 marks for Paper 1, 60 for Papers 2 and 3).

Real OCR papers, mark schemes and reports are © OCR and linked for private revision; everything else is original.

## Old-specification papers

Questions from the OCR GCE Physical Education (G451, G453, 2014-2017) papers that still test the current specification sit beside the current ones:
on the topic pages, in an "Older specification papers" section of past.html with one page per paper in `site/old/`,
and in the paper builder (its old-specification select: current papers first, old ones fill gaps, by default).
The old PDFs are linked at their source, not copied. OCR no longer hosts these papers, so they come from the exampaperspractice.co.uk mirror.

```
python tools/fetch_legacy.py              # download the old papers + mark schemes listed in bank/legacy_spec.py (official-papers/legacy/)
python tools/legacy.py                    # split them into questions -> data/legacy_raw.json
python tools/legacy.py --crops --pdfdata  # question / mark-scheme crops + print data
python build.py                           # gen/legacy.py matches each question to the current topics
```

`bank/legacy_spec.py` holds the sources, OFFSPEC patterns (content no longer on the specification, always left out),
UNIT_TOPICS (the current topics each old unit fed) and keyword tweaks; a question is kept only when most of its marks
match a current topic. Papers whose marks do not add up, or whose mark scheme cannot be matched, are skipped.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
