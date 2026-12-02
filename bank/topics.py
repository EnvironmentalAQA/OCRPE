"""OCR A Level Physical Education (H555) topic tree, from the specification.

Papers (the exam components; the NEA practical performance and EAPI are not examined here):
  H555/01 Physiological factors affecting performance - 90 marks, 2 hours
  H555/02 Psychological factors affecting performance - 60 marks, 1 hour
  H555/03 Socio-cultural issues in physical activity and sport - 60 marks, 1 hour
Every paper: Section A five 2-mark questions; Section B 20-mark structured questions (three on /01, two on /02 and /03);
Section C one extended response marked by levels (20 marks on /01, 10 marks on /02 and /03).
`kw` are (regex, weight) pairs used to sort the real OCR questions into topics (gen/pastidx.py).
"""

SECTIONS = [
    {"n": 1, "name": "Applied anatomy and physiology", "short": "Anatomy and physiology", "papers": (1,), "letter": "1.1", "group": "Paper 1"},
    {"n": 2, "name": "Exercise physiology", "short": "Exercise physiology", "papers": (1,), "letter": "1.2", "group": "Paper 1"},
    {"n": 3, "name": "Biomechanics", "short": "Biomechanics", "papers": (1,), "letter": "1.3", "group": "Paper 1"},
    {"n": 4, "name": "Skill acquisition", "short": "Skill acquisition", "papers": (2,), "letter": "2.1", "group": "Paper 2"},
    {"n": 5, "name": "Sports psychology", "short": "Sports psychology", "papers": (2,), "letter": "2.2", "group": "Paper 2"},
    {"n": 6, "name": "Sport and society", "short": "Sport and society", "papers": (3,), "letter": "3.1", "group": "Paper 3"},
    {"n": 7, "name": "Contemporary issues in physical activity and sport", "short": "Contemporary issues", "papers": (3,), "letter": "3.2", "group": "Paper 3"},
]
MODULES = SECTIONS
OPTIONS, OPTION_NAME, OPTION_GROUP, HEADING = {}, {}, {}, {}

PAPERS = {
    1: {"code": "H555/01", "name": "Paper 1", "long": "Physiological factors affecting performance", "marks": 90, "time": "2 hours", "minutes": 120,
        "sections": (1, 2, 3), "layout": "Section A: five 2-mark questions; Section B: three 20-mark structured questions; Section C: one 20-mark extended response."},
    2: {"code": "H555/02", "name": "Paper 2", "long": "Psychological factors affecting performance", "marks": 60, "time": "1 hour", "minutes": 60,
        "sections": (4, 5), "layout": "Section A: five 2-mark questions; Section B: two 20-mark structured questions; Section C: one 10-mark extended response."},
    3: {"code": "H555/03", "name": "Paper 3", "long": "Socio-cultural issues in physical activity and sport", "marks": 60, "time": "1 hour", "minutes": 60,
        "sections": (6, 7), "layout": "Section A: five 2-mark questions; Section B: two 20-mark structured questions; Section C: one 10-mark extended response."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
REQUIRED_PRACTICALS = []

_T = [
    ("1.1a", "skeletal-muscular", "Skeletal and muscular systems: joints and movement", 1,
     "Joints, movements and muscles: types of joint, joint movements (flexion, extension, abduction, adduction, rotation, circumduction, plantar and "
     "dorsiflexion, horizontal flexion/extension), agonist, antagonist, fixator; types of muscle contraction (isotonic concentric/eccentric, isometric); "
     "planes and axes of movement.",
     [(r"flexion|extension|abduction|adduction|rotation|circumduction|dorsi|plantar", 4), (r"agonist|antagonist|fixator", 6), (r"plane|axis|axes|sagittal|frontal|transverse", 6),
      (r"concentric|eccentric|isometric|isotonic", 5), (r"joint|hinge|ball and socket", 3)]),
    ("1.1b", "neuromuscular", "Muscle fibres and the neuromuscular system", 1,
     "Muscle fibre types (slow oxidative, fast oxidative glycolytic, fast glycolytic) and their characteristics; motor units, the all-or-none law, wave "
     "summation, spatial summation; proprioceptors (muscle spindles, Golgi tendon organs) and PNF.",
     [(r"slow oxidative|fast glycolytic|fast oxidative|fibre type|muscle fibre", 7), (r"motor unit|all[- ]or[- ]none|summation|tetanic", 7),
      (r"proprioceptor|muscle spindle|golgi|\bpnf\b|stretch reflex", 7)]),
    ("1.1c", "cardiovascular", "The cardiovascular system", 1,
     "The heart: conduction system (SA node, AV node, bundle of His, Purkinje fibres), cardiac cycle; cardiac output, stroke volume and heart rate at rest "
     "and in exercise; Starling's law; cardiac control centre (neural, hormonal, intrinsic); venous return mechanisms; vascular shunt mechanism; "
     "oxygen transport and the oxyhaemoglobin dissociation curve.",
     [(r"heart rate|stroke volume|cardiac output|cardiac cycle", 5), (r"sa node|av node|bundle of his|purkinje|conduction system", 8), (r"venous return|vascular shunt|vasodilat|vasoconstrict|pre-capillary", 7),
      (r"cardiac control|baroreceptor|chemoreceptor", 4), (r"oxyhaemoglobin|dissociation|bohr|haemoglobin|myoglobin", 6), (r"starling", 7)]),
    ("1.1d", "respiratory", "The respiratory system", 1,
     "Mechanics of breathing at rest and during exercise; lung volumes (tidal volume, inspiratory and expiratory reserve, residual volume, minute ventilation); "
     "gaseous exchange at the alveoli and muscles (partial pressure, diffusion); the respiratory control centre.",
     [(r"tidal volume|residual volume|reserve volume|minute ventilation|lung volume|vital capacity", 7), (r"alveol|gaseous exchange|partial pressure|diffusion", 6),
      (r"respiratory control|inspir|expir|diaphragm|intercostal", 5)]),
    ("1.1e", "energy-systems", "Energy for exercise", 1,
     "ATP; the ATP-PC, glycolytic (lactate) and aerobic energy systems; the energy continuum; oxygen consumption during exercise, oxygen deficit and EPOC "
     "(fast and slow components); lactate threshold and OBLA; VO2 max; recovery and the implications for training.",
     [(r"\batp\b|atp-pc|phosphocreatine|glycolytic|aerobic system|anaerobic|krebs|electron transport|beta oxidation", 6), (r"energy continuum", 8),
      (r"epoc|oxygen deficit|alactacid|lactacid|recovery", 6), (r"obla|lactate threshold|vo2|vo₂", 6)]),
    ("1.1f", "environment", "Environmental effects on body systems", 1,
     "Exercising at altitude (reduced partial pressure of oxygen, effects on cardiovascular and respiratory systems, acclimatisation) and in the heat "
     "(thermoregulation, dehydration, cardiovascular drift), and strategies to minimise their effects.",
     [(r"altitude|acclimati", 8), (r"heat|thermoregulat|dehydrat|cardiovascular drift|sweat", 6)]),
    ("1.2a", "diet-ergogenic", "Diet, nutrition and ergogenic aids", 1,
     "A balanced diet for performance (carbohydrates, fats, proteins, vitamins, minerals, fibre, water); glycogen loading; ergogenic aids: pharmacological "
     "(anabolic steroids, EPO, HGH), physiological (blood doping, altitude training, cooling aids) and nutritional (creatine, caffeine, bicarbonate, nitrates, "
     "whey protein).",
     [(r"diet|nutrition|carbohydrate|protein|vitamin|mineral|hydration|fibre", 4), (r"glycogen loading|carb(ohydrate)? loading", 8),
      (r"ergogenic|creatine|caffeine|bicarbonate|nitrate|whey|blood doping|\bepo\b|anabolic|steroid|\bhgh\b|cooling aid", 7)]),
    ("1.2b", "training", "Preparation and training methods", 1,
     "Data collection (validity, reliability); fitness tests; principles of training (SPORR, FITT, overtraining); periodisation (macro/meso/micro cycles, "
     "tapering); training methods to improve aerobic capacity, strength, flexibility (continuous, fartlek, interval, HIIT, circuit, weights, plyometrics, "
     "SAQ, stretching) and their physiological adaptations.",
     [(r"periodis|macrocycle|mesocycle|microcycle|taper", 7), (r"principle|specificity|progressive overload|reversibility|\bfitt\b|overtraining", 5),
      (r"fartlek|interval|hiit|circuit|plyometric|continuous training|weight training|\bsaq\b|stretching", 6), (r"fitness test|validity|reliability|bleep|multi-stage|cooper", 5),
      (r"adaptation", 3)]),
    ("1.2c", "injury", "Injury prevention and rehabilitation", 1,
     "Types of injury (acute and chronic); injury prevention (screening, protective equipment, warm-up, flexibility training, taping); rehabilitation "
     "(proprioceptive training, strength training, hyperbaric chambers, cryotherapy, hydrotherapy); recovery (compression, massage, cold therapy, ice baths, "
     "sleep and nutrition).",
     [(r"injur|sprain|strain|fracture|concussion|tendinitis|stress fracture", 6), (r"rehabilitat|cryotherap|hydrotherap|hyperbaric|ice bath|compression|massage|foam roll", 7),
      (r"warm[- ]up|screening|protective equipment|taping|bracing", 5)]),
    ("1.3a", "linear-motion", "Biomechanical principles and linear motion", 1,
     "Newton's laws of motion applied to sport; force (net force, balanced and unbalanced); centre of mass and stability; linear motion: distance, displacement, "
     "speed, velocity, acceleration, momentum; force-time and velocity-time graphs.",
     [(r"newton'?s|first law|second law|third law|inertia", 6), (r"net force|balanced|unbalanced|reaction force|friction|air resistance", 5),
      (r"centre of mass|stability|base of support", 6), (r"velocity|acceleration|displacement|momentum|speed|distance", 4), (r"graph", 2)]),
    ("1.3b", "levers-angular", "Levers and angular motion", 1,
     "First, second and third class levers, mechanical advantage and disadvantage; angular motion: moment of inertia, angular velocity, angular momentum and "
     "its conservation.",
     [(r"lever|fulcrum|effort arm|load arm|mechanical (dis)?advantage", 8), (r"angular|moment of inertia|rotation|spin", 6)]),
    ("1.3c", "projectiles-fluids", "Projectile motion and fluid mechanics", 1,
     "Factors affecting the horizontal distance of a projectile (speed, angle and height of release, aerodynamic factors); parabolic flight paths; free body "
     "diagrams; fluid mechanics: drag and its factors, lift and the Bernoulli principle, the Magnus effect (topspin, backspin, sidespin, hook, slice).",
     [(r"projectile|parabolic|angle of release|height of release|speed of release", 7), (r"free body|weight|air resistance", 3),
      (r"drag|lift|bernoulli|magnus|topspin|backspin|sidespin|hook|slice|streamlin|aerofoil", 7)]),
    # ---------------------------------------------------------------- Paper 2
    ("2.1a", "skill-classification", "Skill characteristics, classification and transfer", 4,
     "Characteristics of skill; classification continua (difficulty, environmental influence, muscular involvement, pacing, continuity, organisation); "
     "types of transfer (positive, negative, zero, bilateral).",
     [(r"continuum|continua|classif", 6), (r"open|closed|self-paced|externally paced|gross|fine|discrete|serial|continuous|high organisation|low organisation", 3),
      (r"transfer|bilateral", 6), (r"characteristic", 2)]),
    ("2.1b", "practice-guidance", "Practice, stages of learning, guidance and feedback", 4,
     "Methods of presenting practice (whole, part, whole-part-whole, progressive part); types of practice (massed, distributed, varied, mental); stages of "
     "learning (cognitive, associative, autonomous); learning plateau; types of guidance (visual, verbal, manual, mechanical); types of feedback.",
     [(r"whole[- ]part|progressive part|massed|distributed|varied practice|mental practice|part practice", 7), (r"cognitive stage|associative|autonomous|stages of learning|plateau", 7),
      (r"guidance|visual|verbal|manual|mechanical", 4), (r"feedback|knowledge of results|knowledge of performance", 6)]),
    ("2.1c", "learning-theories", "Theories of learning", 4,
     "Operant conditioning (Skinner, reinforcement, punishment); social learning: Bandura's observational learning (attention, retention, motor production, "
     "motivation); social development theory (Vygotsky, more knowledgeable other, zone of proximal development); insight learning (Gestalt).",
     [(r"operant|skinner|reinforce|punish", 6), (r"bandura|observational learning|demonstration|model", 5), (r"vygotsky|zone of proximal|more knowledgeable", 8), (r"insight|gestalt|cognitive theor", 6)]),
    ("2.1d", "information-processing", "Information processing and memory", 4,
     "Information processing models (Whiting's model, input, decision making, output); memory models (Atkinson and Shiffrin; Craik and Lockhart levels of "
     "processing); reaction time, movement time and response time; Hick's law; single channel hypothesis and the psychological refractory period; "
     "anticipation; Schmidt's schema theory.",
     [(r"information processing|whiting|selective attention|perceptual", 6), (r"memory|short-term|long-term|levels of processing|craik", 5),
      (r"reaction time|response time|movement time|hick'?s law|choice reaction", 8), (r"refractory|single channel|anticipation", 7), (r"schema|recall|recognition", 5)]),
    ("2.2a", "personality-attitudes", "Personality and attitudes", 5,
     "Personality theories (trait, social learning, interactionist - Hollander); attitudes (triadic model), changing attitudes (cognitive dissonance, "
     "persuasive communication).",
     [(r"personality|trait|interactionis|hollander|introvert|extrovert", 6), (r"attitude|triadic|cognitive dissonance|persuasive communication", 7)]),
    ("2.2b", "arousal-anxiety", "Arousal, anxiety and stress management", 5,
     "Arousal theories (drive, inverted U, catastrophe, zone of optimal functioning, peak flow experience); anxiety (state, trait, cognitive, somatic, "
     "competitive trait anxiety); measuring anxiety; stress management (cognitive and somatic techniques).",
     [(r"arousal|drive theory|inverted|catastrophe|zone of optimal|peak flow", 7), (r"anxiety|somatic|state anxiety|trait anxiety|stress", 5),
      (r"imagery|mental rehearsal|self-talk|thought stopping|progressive muscle|biofeedback|centring|breathing control", 6)]),
    ("2.2c", "aggression-motivation", "Aggression, motivation and social facilitation", 5,
     "Aggression and assertion; theories of aggression (instinct, frustration-aggression, aggressive cue, social learning); controlling aggression; "
     "motivation (intrinsic, extrinsic); achievement motivation (Atkinson and McClelland: NACH and NAF); social facilitation and inhibition (Zajonc, "
     "evaluation apprehension).",
     [(r"aggress|assertion|frustration|instinct|cue arousal", 7), (r"achievement motivation|\bnach\b|\bnaf\b|need to achieve|need to avoid failure|atkinson", 7),
      (r"motivation|intrinsic|extrinsic", 4), (r"social facilitation|inhibition|zajonc|evaluation apprehension|audience", 7)]),
    ("2.2d", "groups-leadership", "Group dynamics and leadership", 5,
     "Group formation (Tuckman); cohesion (task and social); Steiner's model of group productivity and faulty processes; the Ringelmann effect and social "
     "loafing. Leadership: emergent and prescribed leaders; styles; theories (trait, social learning, Fiedler's contingency model, Chelladurai's "
     "multidimensional model).",
     [(r"tuckman|forming|storming|norming|performing|cohesion|group dynamic", 6), (r"steiner|faulty process|ringelmann|social loafing", 8),
      (r"leader|fiedler|chelladurai|autocratic|democratic|laissez-faire|emergent|prescribed", 6)]),
    ("2.2e", "goals-attribution", "Goal setting, attribution and confidence", 5,
     "Goal setting (SMARTER; outcome, performance and process goals); attribution theory (Weiner's model, locus of causality and stability, self-serving "
     "bias, learned helplessness, attribution retraining); confidence and self-efficacy (Bandura's model, Vealey's sport confidence model); leadership in "
     "practice.",
     [(r"goal|smarter|outcome goal|process goal|performance goal", 6), (r"attribution|weiner|locus of causality|stability|self-serving|learned helplessness|retraining", 8),
      (r"self-efficacy|confidence|vealey|performance accomplishment|vicarious experience|verbal persuasion|emotional arousal", 7)]),
    # ---------------------------------------------------------------- Paper 3
    ("3.1a", "pre-industrial", "Pre-industrial and industrial Britain", 6,
     "Sport in pre-industrial Britain (popular recreation: mob football, real tennis, the two-tier class system); the industrial and post-industrial period "
     "(1780-1900): urbanisation, transport, rational recreation, public schools, the church, factory owners, working-class leisure; amateurism and "
     "professionalism.",
     [(r"pre-industrial|popular recreation|mob football|real tennis|mediev", 7), (r"industrial|urbanis|rational recreation|public school|factory|railway|church|working class", 5),
      (r"amateur|professional|gentleman amateur|athleticism", 5)]),
    ("3.1b", "post-war-global", "Post-World War II to the modern era", 6,
     "Sport from 1950 to the present: the emergence of elite sport, commercialisation, the role of the media; women in sport; the globalisation of sport; "
     "development of association football, lawn tennis, athletics and other case studies.",
     [(r"post-?war|1950|20th century|globalis|elite|modern", 5), (r"women|female|equal pay", 4), (r"football|tennis|wimbledon|athletics|case study", 2)]),
    ("3.1c", "equal-opportunities", "Sociological theory and equal opportunities", 6,
     "Sociological theory: society, socialisation, social processes, social control, social change, stratification, social action theory. Equal "
     "opportunities: barriers to participation for target groups (gender, ethnicity, disability, socio-economic status), Sport England's work, solutions "
     "and benefits of participation.",
     [(r"socialisation|social control|stratification|social action|social change", 6), (r"barrier|participation|target group|sport england|this girl can|disab|ethnic|socio-economic|discriminat|stereotyp", 5),
      (r"equal opportunit|inclusion", 6)]),
    ("3.2a", "ethics-violence", "Ethics and violence in sport", 7,
     "Amateurism and the Olympic oath; sportsmanship, gamesmanship and the win ethic; deviance (positive and negative); violence in sport (player and "
     "spectator violence, hooliganism), its causes and solutions.",
     [(r"sportsmanship|gamesmanship|win ethic|fair play|deviance|deviant", 7), (r"violence|hooligan|spectator|fan|crowd", 7)]),
    ("3.2b", "drugs", "Drugs in sport", 7,
     "Reasons for taking performance-enhancing drugs (physiological, psychological, social); consequences for the performer and the sport; strategies to "
     "eliminate drug taking (WADA, UKAD, testing, the whereabouts system, education); arguments for and against legalisation.",
     [(r"drug|doping|performance-enhancing|\bped|wada|ukad|whereabouts|testing|anti-doping|legalis", 7)]),
    ("3.2c", "law-commercialisation", "Sport, the law, commercialisation and the media", 7,
     "Uses of the law in sport (contracts, image rights, safety of spectators, performers' rights, negligence); commercialisation and the 'golden triangle' "
     "of sport, sponsorship and the media; positive and negative impacts on performers, spectators and officials.",
     [(r"law|legal|contract|negligen|image rights|hillsborough|spectator safety|sue", 6), (r"commercialis|sponsor|golden triangle|media|television|broadcast|social media", 6)]),
    ("3.2d", "values-technology", "Values, the Olympics and technology", 7,
     "The role of sport in promoting values (Olympic values, fair play, citizenship); the impact of modern technology on performers, coaches, officials, "
     "spectators (e.g. Hawk-Eye, VAR, TMO, equipment, facilities, analysis), and on the outcome of sport.",
     [(r"olympi|values|citizenship|respect", 5), (r"technology|hawk[- ]eye|\bvar\b|\btmo\b|video|equipment|gps|analysis|facility|facilities", 6)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": None, "group": s["group"], "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
