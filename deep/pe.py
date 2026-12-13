"""A* deep dives for OCR A-level PE (H555): conduction system, energy continuum, levers, information processing."""
from _svg import *

# ---------------------------------------------------------------- cardiac conduction system
HEART = svg(820, 420,
    path("M260,60 C160,60 110,150 140,240 C170,330 300,400 410,410 C520,400 650,330 680,240 C710,150 660,60 560,60 C500,60 440,80 410,110 C380,80 320,60 260,60 Z",
         "red", 3, fill="#e03131", fill_opacity=".08"),
    line(410, 110, 410, 380, "red", 2, arrow=False, dash="4 4"), line(160, 190, 660, 190, "red", 2, arrow=False, dash="4 4"),
    text(270, 140, "right atrium", 12, cls="mu"), text(560, 140, "left atrium", 12, cls="mu"), text(290, 290, "right ventricle", 12, cls="mu"), text(540, 290, "left ventricle", 12, cls="mu"),
    circle(300, 100, 14, "gold", "SAN", 9, fo=.9, hl="1"),
    circle(400, 195, 14, "gold", "AVN", 9, fo=.9, hl="2"),
    g(path("M405,210 L410,260", "purple", 6), text(450, 240, "bundle of His", 12, "start", weight="700", fill=C["purple"]), s=3, hl="3"),
    g(path("M410,260 L410,370 Q300,360 220,250", "purple", 4), path("M410,370 Q520,360 600,250", "purple", 4),
      text(620, 360, "Purkinje fibres", 12, "start", weight="700", fill=C["purple"]), s=4, hl="4"),
    g(pulse(300, 100, 18), *[mover(f"M300,100 L{x},{y}", "gold", 5, 1.2) for x, y in ((200, 170), (380, 170), (520, 160), (620, 170))], only="1"),
    g(pulse(400, 195, 18), text(400, 160, "delay ≈ 0.1 s", 12, weight="700", fill=C["gold"]), only="2"),
    g(mover("M405,210 L410,260", "gold", 6, 0.8), only="3"),
    g(mover("M410,260 L410,370 Q300,360 220,250", "gold", 6, 1.4), mover("M410,260 L410,370 Q520,360 600,250", "gold", 6, 1.4), only="4"),
    g(text(410, 30, "ventricles contract from the apex upwards", 14, weight="700", fill=C["red"]), only="5"),
)
HEART_CAPS = [
    "The <b>sinoatrial node (SAN)</b>, the pacemaker in the right atrial wall, generates an electrical impulse. It spreads across the atria, causing <b>atrial systole</b>. The heart is <b>myogenic</b>: it creates its own impulse.",
    "The impulse reaches the <b>atrioventricular node (AVN)</b>, which <b>delays</b> it about 0.1 s so the atria finish contracting before the ventricles do.",
    "The impulse passes down the <b>bundle of His</b> in the septum, which branches into left and right bundle branches.",
    "<b>Purkinje fibres</b> carry the impulse around the ventricle walls from the apex.",
    "<b>Ventricular systole</b> starts at the apex and moves upwards, squeezing blood up into the aorta and pulmonary artery. Heart rate is altered by the cardiac control centre (medulla) via the sympathetic and parasympathetic nerves.",
]

# ---------------------------------------------------------------- energy continuum
def ex(t):
    return 90 + t * 3.6


def ey(p):
    return 330 - p * 2.8


ATPPC = [(0, 95), (3, 82), (6, 62), (10, 40), (15, 22), (20, 12), (30, 6), (40, 4), (60, 3), (90, 2), (180, 1)]
GLYC = [(0, 3), (3, 14), (6, 30), (10, 48), (15, 58), (20, 62), (30, 64), (40, 63), (60, 57), (90, 49), (120, 35), (180, 14)]
AER = [(0, 2), (3, 4), (6, 8), (10, 12), (15, 20), (20, 26), (30, 30), (40, 33), (60, 40), (90, 49), (120, 64), (180, 85)]
CONT = svg(820, 390,
    axes(90, 330, 750, 40, "duration of maximal exercise / seconds", "% contribution to ATP resynthesis",
         [(ex(t), str(t)) for t in (0, 10, 30, 60, 90, 120, 180)], [(ey(p), str(p)) for p in (0, 25, 50, 75, 100)]),
    path(smooth([(ex(t), ey(p)) for t, p in ATPPC]), "red", 3.5), path(smooth([(ex(t), ey(p)) for t, p in GLYC]), "orange", 3.5), path(smooth([(ex(t), ey(p)) for t, p in AER]), "blue", 3.5),
    text(ex(12), ey(88), "ATP–PC: 0–10 s, e.g. 100 m sprint", 13, "start", weight="700", fill=C["red"]),
    text(ex(32), ey(74), "anaerobic glycolytic: ~10 s to 1–3 min, e.g. 400 m", 13, "start", weight="700", fill=C["orange"]),
    text(ex(130), ey(95), "aerobic: 3 min+, e.g. marathon", 13, "end", weight="700", fill=C["blue"]),
    line(ex(10), ey(0), ex(10), ey(100), "ink", 1, arrow=False, dash="3 4"), line(ex(90), ey(0), ex(90), ey(100), "ink", 1, arrow=False, dash="3 4"),
    text(ex(10), 352, "threshold 1", 10, cls="mu"), text(ex(90), 352, "threshold 2", 10, cls="mu"),
)

# ---------------------------------------------------------------- levers
def _lever(cx, title, order, eg, ma, up=True):
    out = [text(cx, 30, title, 15, weight="700"), line(cx - 110, 150, cx + 110, 150, "ink", 6, arrow=False)]
    pos = {"F": None, "E": None, "L": None}
    xs = [cx - 100, cx, cx + 100]
    for k, x in zip(order, xs):
        pos[k] = x
    fx = pos["F"]
    out.append(f'<polygon points="{fx},156 {fx - 16},186 {fx + 16},186" fill="{C["grey"]}"/>')
    out.append(line(pos["E"], 140, pos["E"], 70, "green", 4) if up else line(pos["E"], 70, pos["E"], 140, "green", 4))
    out.append(text(pos["E"], 58, "effort", 12, weight="700", fill=C["green"]))
    out.append(line(pos["L"], 160, pos["L"], 225, "red", 4))
    out.append(text(pos["L"], 240, "load", 12, weight="700", fill=C["red"]))
    out.append(text(fx, 202, "fulcrum", 11, cls="mu"))
    out.append(text(cx, 275, eg, 12, weight="700"))
    out.append(text(cx, 300, ma, 12, cls="mu"))
    return "".join(out)


LEV = svg(820, 320,
    _lever(140, "1st class (F in middle)", "EFL", "neck extension: heading a ball", "MA can be > or < 1", up=False),
    _lever(410, "2nd class (L in middle)", "ELF"[::-1], "plantarflexion: sprint take-off", "MA > 1: large loads, small effort"),
    _lever(680, "3rd class (E in middle)", "FEL", "elbow flexion: bicep curl", "MA < 1: speed and range of movement"),
)

DEEP = [
    dict(topic="cardiovascular", title="The cardiac conduction system, animated",
         intro="Six-mark answers need the <b>structures in order</b>, what each does, and the <b>link to systole</b>. Watch the impulse travel.",
         blocks=[
             ("anim", "How the heart beats", HEART, HEART_CAPS),
             ("table", ["Term", "Definition", "Typical trained athlete at rest"], [
                 ["Stroke volume (SV)", "Volume of blood ejected from the left ventricle per beat", "≈ 100 ml (higher due to cardiac hypertrophy)"],
                 ["Heart rate (HR)", "Beats per minute", "≈ 50 bpm (bradycardia)"],
                 ["Cardiac output (Q)", "Q = SV × HR", "≈ 5 l/min (same as untrained)"],
             ]),
             ("tip", "Explain the <b>increase in SV during exercise</b> with <b>Starling's law</b>: greater venous return stretches the ventricle walls more, so they contract with more force, ejecting more blood."),
             ("model", "Explain how the cardiac control centre increases heart rate at the start of exercise.", 4, [
                 "Chemoreceptors detect increased CO₂ / lactic acid / decreased pH (and proprioceptors detect movement).",
                 "They send impulses to the cardiac control centre in the medulla oblongata.",
                 "The CCC increases sympathetic stimulation via the accelerator nerve to the SAN.",
                 "Adrenaline released into the blood also increases the rate and force of contraction (and parasympathetic/vagus stimulation decreases).",
             ]),
             ("pitfalls", ["Saying the brain starts each heartbeat (the heart is myogenic).", "Getting the AVN delay purpose wrong.", "Saying cardiac output at rest is higher in athletes."]),
         ]),
    dict(topic="energy-systems", title="The energy continuum: which system, when, and why",
         intro="Exam answers must link <b>intensity and duration</b> to the predominant system, and explain thresholds by <b>fuel running out</b>.",
         blocks=[
             ("fig", CONT, "All three systems work all the time; what changes is which one is predominant. (Illustrative curves.)"),
             ("tip", "Textbooks place the glycolytic/aerobic threshold at 1–3 minutes, but laboratory research (Gastin, 2001) suggests aerobic and anaerobic contributions are equal after only about 75 s of maximal exercise. Mentioning that thresholds vary with <b>fitness, intensity and training</b> shows evaluation."),
             ("table", ["System", "Fuel", "Site", "ATP yield", "Limiting factor"], [
                 ["ATP–PC", "Phosphocreatine", "Sarcoplasm", "1 ATP per PC", "PC stores depleted in about 10 s"],
                 ["Anaerobic glycolytic", "Glycogen/glucose", "Sarcoplasm", "2 ATP per glucose", "Lactic acid build-up lowers pH, inhibiting enzymes (e.g. PFK)"],
                 ["Aerobic", "Glucose, fats (and protein)", "Sarcoplasm + mitochondria", "≈ 38 ATP per glucose", "Slow; needs oxygen delivery; fats need even more O₂"],
             ]),
             ("model", "Explain how energy is provided during a 400 m race.", 4, [
                 "At the start, ATP–PC is the predominant system, resynthesising ATP from phosphocreatine (via creatine kinase).",
                 "PC stores are depleted after about 8–10 s (the ATP–PC/glycolytic threshold).",
                 "The anaerobic glycolytic system then predominates: glycogen is broken down to pyruvate (via GPP and PFK), producing 2 ATP.",
                 "Without enough oxygen, pyruvate is converted to lactic acid (by LDH), which causes fatigue towards the end of the race.",
             ]),
             ("pitfalls", ["Saying only one system works at a time.", "Saying aerobic respiration is not used in short events.", "Missing named enzymes (creatine kinase, PFK, LDH), which are credited at A-level."]),
         ]),
    dict(topic="levers-angular", title="Levers: classify, apply, evaluate",
         intro="Remember the middle letter: <b>FLE: 1, 2, 3</b>. 1st class has the Fulcrum in the middle, 2nd the Load, 3rd the Effort.",
         blocks=[
             ("fig", LEV, "Three classes of lever with sporting examples. Mechanical advantage = effort arm ÷ resistance arm."),
             ("steps", [
                 ("Effort arm and resistance arm", "Effort arm = distance from fulcrum to effort; resistance (load) arm = fulcrum to load."),
                 ("2nd class", "Long effort arm: <b>mechanical advantage</b>, so heavy loads can be moved with little effort, but the range and speed of movement are small."),
                 ("3rd class", "Short effort arm: <b>mechanical disadvantage</b>, but a large range of movement and speed at the end of the lever, which is why most joints are 3rd class."),
             ]),
             ("model", "Using an example, explain the mechanical advantage of a second-class lever.", 3, [
                 "Example: the ankle during plantarflexion (take-off): load (body weight) in the middle, fulcrum at the ball of the foot, effort from the gastrocnemius.",
                 "The effort arm is longer than the load arm.",
                 "So a large load can be moved with a relatively small effort.",
             ]),
             ("pitfalls", ["Naming the class from the joint instead of the order of F, L and E.", "Saying 3rd-class levers are 'weak' without the speed/range benefit."]),
         ]),
    dict(topic="information-processing", title="Whiting's model of information processing",
         intro="Be able to <b>label every stage</b> and apply it to a specific skill (e.g. returning a serve).",
         blocks=[
             ("flow", ["<b>Input</b> from the display (ball, opponent, crowd)", "Sensory organs/receptors (vision, proprioception, audition)", "<b>Perceptual mechanism</b>: DCR (detection, comparison, recognition) + selective attention",
                       "<b>Translatory mechanism</b>: decision using LTM", "<b>Effector mechanism</b>: impulses to muscles", "<b>Muscular system</b>: output", "<b>Feedback</b> (intrinsic/extrinsic) returns to the display"]),
             ("tip", "Link <b>selective attention</b> to reaction time: filtering out irrelevant information (the crowd) speeds up processing, and is improved by practice and experience."),
             ("model", "Explain how selective attention improves performance for a badminton player receiving a serve.", 3, [
                 "Selective attention filters relevant information (the shuttle, the opponent's racket) from irrelevant information (crowd noise).",
                 "This speeds up decision making / reduces reaction time.",
                 "And prevents information overload in the short-term memory, so the response is more accurate.",
             ]),
             ("check", [("What is the psychological refractory period?", "The delay in responding to a second stimulus that arrives while the first is still being processed, e.g. after a dummy pass or a deflected shot.")]),
         ]),
]
