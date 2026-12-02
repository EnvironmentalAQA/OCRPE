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
