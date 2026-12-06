"""Old-specification papers that still test the current H555 content.

The legacy OCR GCE Physical Education (H154/H554, examined to 2017) had two written units: G451 An Introduction to
Physical Education (anatomy and physiology, acquiring movement skills, socio-cultural studies) and G453 Principles and
Concepts Across Different Areas of Physical Education (options: historical, comparative, sports psychology,
biomechanics, exercise and sport physiology).  OCR no longer hosts them; they come from the exampaperspractice.co.uk
mirror.  The comparative option (sport in the USA and Australia) left with the old specification (OFFSPEC).
"""
BOARD = "OCR"
SPEC = "H555"
OLD_SPEC = "OCR GCE Physical Education H154/H554 (to 2017)"
LAYOUT = "ocr"
SOURCES = [
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/236001-mark-scheme-unit-g451-an-introduction-to-physical-education-june.pdf", "G451", "MS", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/236002-mark-scheme-unit-g453-principles-and-concepts-across-different-areas-of-physical-education-june.pdf", "G453", "MS", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/242490-question-paper-unit-g451-01-an-introduction-to-physical-education.pdf", "G451", "QP", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/242491-question-paper-unit-g453-01-principles-and-concepts-across-different-areas-of-physical-education.pdf", "G453", "QP", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/319435-question-paper-unit-g451-01-an-introduction-to-physical-education.pdf", "G451", "QP", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/319436-question-paper-unit-g453-01-principles-and-concepts-across-different-areas-of-physical-education.pdf", "G453", "QP", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/320121-mark-scheme-unit-g451-an-introduction-to-physical-education-june.pdf", "G451", "MS", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/320122-mark-scheme-unit-g453-principles-and-concepts-across-different-areas-of-physical-education-june.pdf", "G453", "MS", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/408778-question-paper-unit-g451-01-an-introduction-to-physical-education.pdf", "G451", "QP", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/408779-question-paper-unit-g453-01-principles-and-concepts-across-different-areas-of-physical-education.pdf", "G453", "QP", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/410700-mark-scheme-unit-g451-an-introduction-to-physical-education-june.pdf", "G451", "MS", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/410701-mark-scheme-unit-g453-principles-and-concepts-across-different-areas-of-physical-education-june.pdf", "G453", "MS", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/471527-question-paper-unit-g453-01-principles-and-concepts-across-different-areas-of-physical-education.pdf", "G453", "QP", "JUN17"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/472802-mark-scheme-unit-g453-principles-and-concepts-across-different-areas-of-physical-education-june.pdf", "G453", "MS", "JUN17"),
]
UNITS = {
    "G451": "G451 · An Introduction to Physical Education",
    "G453": "G453 · Principles and Concepts Across Different Areas of Physical Education",
}
OFFSPEC = [
    r"\bUSA\b|United States|\bAmerica|Australia|Aussie|\bAFL\b|\bNFL\b|\bNBA\b|\bMLB\b|gridiron|lombardian|american dream|frontier spirit|draft (system|pick)|salary cap|high school sport|college sport|sport education programme",
]
# The historical option's state-school strand (drill, the Model Course, the 1933 syllabus, Moving and Growing,
# teachers' industrial action) is not in H555's sport and society, which keeps popular/rational recreation
OFFSPEC.append(r"model course|syllabus of physical training|1933 syllabus|moving and growing|planning the programme|military drill|colonel fox|state (elementary )?schools?|elementary schools?|industrial action")
# G451's socio-cultural concepts (outdoor education/recreation, physical recreation, ethnic sports) left with it
OFFSPEC.append(r"outdoor (education|recreation)|physical recreation|ethnic sports?|define (the term )?physical education|school sport partnership")
# "SECTION B" / "Exercise and Sport Physiology (Option B3)" headings start the next question
HEADINGS = r"^(SECTION [A-C]\b|.{0,60}\(Option [A-B]\d\)$)"
