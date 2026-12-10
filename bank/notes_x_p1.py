"""Fuller revision notes for H555 Paper 1 (physiology and biomechanics), aimed at exam answers.

build.py merges these after the notes in notes_pe.py.  'How to word it for the marks' follows the
points OCR mark schemes credit and the examiners' reports' advice: name the exact structure or
muscle, give an applied sporting example, and in 20-mark answers evaluate both sides.
"""
from gen.model import Note

W = "How to word it for the marks"

NOTES = [
    Note("skeletal-muscular", [
        ("Joints and muscles to learn", [
            "<b>Shoulder</b> (ball and socket; humerus, scapula): flexion – anterior deltoid; extension – posterior deltoid; abduction – middle deltoid; adduction – latissimus dorsi; horizontal flexion – pectoralis major; horizontal extension – trapezius/posterior deltoid; medial rotation – subscapularis; lateral rotation – infraspinatus/teres minor.",
            "<b>Elbow</b> (hinge; humerus, radius, ulna): flexion – biceps brachii; extension – triceps brachii. <b>Wrist</b> (condyloid; radius, ulna, carpals): flexion – wrist flexors; extension – wrist extensors.",
            "<b>Hip</b> (ball and socket; pelvis, femur): flexion – iliopsoas; extension – gluteus maximus; abduction – gluteus medius/minimus; adduction – adductor longus/brevis/magnus; medial rotation – gluteus medius/minimus; lateral rotation – gluteus maximus.",
            "<b>Knee</b> (hinge; femur, tibia): flexion – hamstrings (biceps femoris, semimembranosus, semitendinosus); extension – quadriceps (rectus femoris, vastus lateralis/medialis/intermedius). <b>Ankle</b> (hinge; tibia, fibula, talus): plantar flexion – gastrocnemius, soleus; dorsiflexion – tibialis anterior.",
            "Planes and axes: <b>sagittal plane / frontal (transverse) axis</b> – flexion, extension (somersault); <b>frontal plane / sagittal axis</b> – abduction, adduction (cartwheel); <b>transverse plane / longitudinal axis</b> – rotation, horizontal flexion/extension (discus spin).",
            "Contractions: <b>concentric</b> (muscle shortens under tension), <b>eccentric</b> (lengthens under tension – e.g. quadriceps when landing or lowering), <b>isometric</b> (no change in length).",
        ]),
        (W, [
            "Lay out a movement analysis as: <b>joint type – articulating bones – movement – agonist – antagonist</b>, for each joint and each phase in the question. Partial analyses cap the level.",
            "Name the specific muscle (biceps brachii, gastrocnemius), not the group, unless the group is accepted (hamstrings, quadriceps).",
            "Eccentric contraction answers must say the agonist is <b>lengthening under tension</b>, e.g. 'the quadriceps contract eccentrically to control knee flexion in the downward phase of a squat'.",
            "Planes/axes: state both and the whole-body example: 'a full twist in trampolining is in the transverse plane about the longitudinal axis'.",
        ]),
    ], keys=[("Agonist", "Muscle responsible for the movement (prime mover)."), ("Antagonist", "Muscle that relaxes or lengthens to allow movement."),
             ("Fixator", "Muscle that stabilises the origin of the agonist."), ("Sagittal plane", "Divides the body into left and right; flexion and extension occur in it.")],
       mistakes=["Giving muscle groups instead of the named muscle.", "Missing the shoulder in multi-joint analyses.", "Mixing up the plane and the axis."]),

    Note("neuromuscular", [
        ("Fibre types and recruitment", [
            "<b>Slow oxidative (type I)</b>: small diameter, many mitochondria, high myoglobin, dense capillaries, slow contraction, low force, very fatigue-resistant – marathon running.",
            "<b>Fast oxidative glycolytic (type IIa)</b>: intermediate; produce ATP aerobically and anaerobically; some fatigue resistance – 800 m, midfield play.",
            "<b>Fast glycolytic (type IIx)</b>: large diameter, high PC and glycogen stores, fast contraction, high force, fatigue quickly – 100 m sprint, shot put.",
            "<b>Motor unit</b>: a motor neurone and the fibres it stimulates; <b>all-or-none law</b> – if the stimulus reaches threshold, all fibres in the unit contract fully.",
            "Strength is graded by <b>spatial summation</b> (recruiting more and larger motor units), <b>wave summation</b> (repeated impulses before relaxation build to tetanic contraction) and the size principle.",
            "<b>PNF</b> stretching: muscle spindles detect stretch and trigger the stretch reflex; after an isometric contraction, <b>Golgi tendon organs</b> detect tension and cause <b>autogenic inhibition</b> (muscle relaxes), allowing a greater stretch.",
            "Autonomic nervous system: sympathetic (fight or flight) and parasympathetic responses during exercise and recovery.",
        ]),
        (W, [
            "Training adaptation answers must be precise: 'hypertrophy of fast glycolytic fibres – increased <b>size</b> of fibres', not 'more muscle fibres'.",
            "PNF in order: 'passive stretch → isometric contraction for 10 s → Golgi tendon organs detect increased tension → autogenic inhibition → muscle relaxes → further stretch'.",
            "Link fibre type to sport using its characteristics (e.g. 'high myoglobin stores oxygen, delaying fatigue in a 10 km run').",
        ]),
    ], keys=[("All-or-none law", "A motor unit contracts fully or not at all once threshold is reached."), ("Wave summation", "Repeated nerve impulses with no time to relax produce a smooth, sustained contraction."),
             ("Autogenic inhibition", "Golgi tendon organs cause the muscle to relax when tension is high.")],
       mistakes=["Writing 'more muscle fibres' without saying size or number.", "Confusing muscle spindles (detect stretch) with Golgi tendon organs (detect tension)."]),

    Note("cardiovascular", [
        ("Control and responses", [
            "Conduction: <b>SA node</b> (pacemaker) → atrial systole → <b>AV node</b> delays the impulse → <b>bundle of His</b> → <b>Purkinje fibres</b> → ventricular systole. The heart is <b>myogenic</b>.",
            "<b>Cardiac output (Q) = stroke volume × heart rate</b>. At rest Q ≈ 5 l/min; maximal exercise 20–40 l/min. Starling's law: increased <b>venous return</b> stretches the ventricle, giving a stronger contraction and higher stroke volume.",
            "Cardiac control centre (medulla oblongata) receives information from <b>chemoreceptors</b> (CO_2, pH), <b>baroreceptors</b> (blood pressure) and <b>proprioceptors</b> (movement); it increases heart rate via the sympathetic nervous system (and adrenaline) and decreases it via the parasympathetic (vagus) nerve.",
            "<b>Venous return mechanisms</b>: skeletal muscle pump, respiratory pump, pocket valves, smooth muscle in veins, gravity.",
            "<b>Vascular shunt</b>: during exercise, vasomotor centre sends sympathetic impulses; arterioles to working muscles <b>vasodilate</b> and pre-capillary sphincters dilate; arterioles to organs <b>vasoconstrict</b>.",
            "Oxygen transport: 97% as oxyhaemoglobin; <b>Bohr shift</b> – increased temperature, CO_2 and acidity during exercise shift the oxyhaemoglobin dissociation curve to the right, so more oxygen dissociates at muscles. a-VO_2 difference increases.",
        ]),
        (W, [
            "Name all three receptors and the nervous route to the heart; examiners reward 'sympathetic nervous system → SA node → increased heart rate'.",
            "Health: 'aerobic training lowers resting heart rate (bradycardia), increases HDL, reduces blood pressure and the risk of atherosclerosis'. Training does <b>not</b> remove plaque from arteries.",
            "Use correct values: resting heart rate about 70 bpm, ventilation rate 12–15 breaths per minute – don't mix them up.",
        ]),
    ], keys=[("Cardiac output", "Volume of blood pumped by a ventricle per minute (SV × HR)."), ("Venous return", "Volume of blood returning to the heart via the veins."),
             ("Bohr shift", "Rightward shift of the oxyhaemoglobin dissociation curve during exercise."), ("Arterio-venous oxygen difference", "Difference in oxygen content between arterial and venous blood.")],
       mistakes=["Saying cardiac hypertrophy or higher cardiac output removes arterial plaque.", "Confusing respiratory and cardiac values.", "Leaving out the absence of the cardiac impulse when explaining heart conditions."]),

    Note("respiratory", [
        ("Breathing and gas exchange", [
            "Inspiration at rest: diaphragm and external intercostals contract; during exercise also <b>sternocleidomastoid, scalenes and pectoralis minor</b> – thoracic cavity volume increases further, pressure drops more.",
            "Expiration at rest is passive; during exercise <b>internal intercostals</b> and <b>abdominals</b> contract to force air out faster.",
            "Lung volumes: tidal volume (~500 ml, increases in exercise), inspiratory reserve volume (decreases), expiratory reserve volume (slightly decreases), residual volume (unchanged), minute ventilation = tidal volume × frequency.",
            "Gas exchange by <b>diffusion</b> down a gradient of <b>partial pressure</b>: at the alveoli pO_2 is higher than in capillaries; at muscles pO_2 is lower in the tissue. Exercise steepens the gradient at the muscle.",
            "Control: respiratory control centre in the medulla; chemoreceptors detect rising CO_2/falling pH; proprioceptors, thermoreceptors and baroreceptors; Hering–Breuer reflex via stretch receptors.",
            "Smoking damages cilia, causes bronchitis, and carbon monoxide binds to haemoglobin, reducing oxygen transport.",
        ]),
        (W, [
            "Use 'partial pressure' and 'diffusion gradient' rather than 'concentration' when describing gas exchange.",
            "Link training to lifestyle disease when asked: 'stronger respiratory muscles and more alveoli in use improve gas exchange, reducing breathlessness linked to asthma or COPD'.",
            "Say which lung volume changes and in which direction, with the reason.",
        ]),
    ], keys=[("Minute ventilation", "Volume of air breathed in or out per minute."), ("Partial pressure", "Pressure exerted by an individual gas in a mixture.")],
       mistakes=["Saying expiration is always passive.", "Describing respiratory adaptations without linking to the question's context."]),

    Note("energy-systems", [
        ("The three systems", [
            "<b>ATP-PC</b>: PC → P + C + energy (creatine kinase) to resynthesise ATP; anaerobic, in sarcoplasm; very fast, very high intensity, ~8–10 s; no fatiguing by-products; 1 ATP per PC.",
            "<b>Glycolytic (anaerobic)</b>: glucose → pyruvate (phosphofructokinase) → lactic acid (lactate dehydrogenase); 2 ATP per glucose; high intensity, up to ~3 min; lactate and H^+ cause fatigue.",
            "<b>Aerobic</b>: glycolysis → Krebs cycle (mitochondrial matrix) → electron transport chain (cristae); 36–38 ATP per glucose; fats via beta-oxidation; low intensity, long duration; by-products CO_2 and water.",
            "<b>Energy continuum</b>: all systems work together; the predominant one depends on intensity and duration. Thresholds: ATP-PC to glycolytic at about 10 s; glycolytic to aerobic at about 3 min.",
            "<b>EPOC</b>: <b>fast alactacid component</b> (first ~3 min) restores ATP and PC stores (50% in 30 s) and resaturates myoglobin; <b>slow lactacid component</b> removes lactate (to pyruvate → Krebs, glycogen via the Cori cycle, protein, sweat/urine), maintains elevated ventilation, heart rate and temperature.",
            "<b>VO_2 max</b> and <b>lactate threshold</b> (OBLA, at 4 mmol/l) – training raises both, delaying fatigue.",
        ]),
        (W, [
            "Interplay questions: talk about <b>intensity, duration, fitness level and recovery</b> and the thresholds, rather than repeating how each system works.",
            "Apply EPOC to the performer's demands: 'in a team game with repeated sprints, the fast component allows partial PC restoration during breaks in play'.",
            "Use correct enzyme names (creatine kinase, PFK, lactate dehydrogenase) and the location of each stage.",
        ]),
    ], keys=[("EPOC", "Excess post-exercise oxygen consumption: oxygen consumed after exercise above resting levels."), ("OBLA", "Onset of blood lactate accumulation, about 4 mmol/l."),
             ("Energy continuum", "Contribution of each energy system to ATP resynthesis depending on intensity and duration.")],
       mistakes=["Describing the characteristics of each system when asked about factors affecting their interplay.", "Describing EPOC phases without applying them."]),

    Note("environment", [
        ("Altitude and heat", [
            "At altitude the <b>partial pressure of oxygen falls</b>, so the diffusion gradient into blood is lower; haemoglobin saturation falls; VO_2 max falls.",
            "<b>Short-term (immediate) responses</b>: increased breathing rate and heart rate, reduced stroke volume (plasma volume falls), earlier OBLA, dehydration. <b>Acclimatisation</b> (weeks): increased EPO, red blood cells and haemoglobin, then ventilation stabilises.",
            "Heat: core temperature rises, blood is redirected to the skin for cooling (cardiovascular drift: lower stroke volume, higher heart rate), sweating causes dehydration and loss of electrolytes, plasma volume falls.",
            "Strategies: pre-acclimatisation, hydration, ice vests, cooling aids, light clothing, scheduling.",
        ]),
        (W, [
            "Distinguish short-term responses on arrival from long-term adaptations – examiners noted many answers gave acclimatisation when asked about immediate effects.",
            "Use the term 'partial pressure' – 'less oxygen' alone is not credited.",
        ]),
    ], keys=[("Acclimatisation", "Adaptation to an environment over time."), ("Cardiovascular drift", "Heart rate rises during prolonged exercise in heat while stroke volume falls.")],
       mistakes=["Saying there is 'less oxygen' at altitude instead of lower partial pressure.", "Confusing short-term responses with long-term adaptation."]),

    Note("diet-ergogenic", [
        ("Diet and aids", [
            "Carbohydrates: main fuel for high-intensity exercise; stored as glycogen. Fats: fuel at low intensity, slower to release. Proteins: growth and repair. Vitamins and minerals: e.g. iron for haemoglobin, calcium for bones. Fibre and water.",
            "<b>Glycogen loading</b>: deplete then high-carbohydrate diet before an endurance event. <b>Hydration</b> and electrolytes.",
            "Pharmacological aids: <b>anabolic steroids</b> (muscle mass; heart problems, aggression), <b>EPO</b> (more red cells; thicker blood, clots), <b>HGH</b>.",
            "Physiological aids: <b>blood doping</b>, <b>intermittent hypoxic training</b>, <b>cooling aids</b>.",
            "Nutritional aids: <b>creatine</b> (more PC; weight gain, cramps), <b>sodium bicarbonate</b> (buffers H^+; gastric upset), <b>caffeine</b> (alertness, fat use; insomnia, dehydration), <b>nitrates</b> (vasodilation), protein supplements, herbal remedies.",
        ]),
        (W, [
            "For each aid give: what it is, the <b>benefit</b> to a named performer, and the <b>risk/side effect</b>; 20-markers need both sides.",
            "Link to energy systems: 'creatine increases PC stores, so the ATP-PC system lasts longer in repeated sprints'.",
        ]),
    ], keys=[("Ergogenic aid", "Any method or substance used to enhance performance."), ("Glycogen loading", "Manipulating diet and training to maximise glycogen stores.")],
       mistakes=["Naming aids without benefits and risks.", "Not applying aids to a specific performer."]),

    Note("training", [
        ("Planning and methods", [
            "Data: <b>validity</b> (measures what it claims), <b>reliability</b> (consistent results), quantitative vs qualitative, objective vs subjective.",
            "Fitness tests: multi-stage fitness test (VO_2 max), Wingate (anaerobic power), 1RM (strength), sit and reach (flexibility), vertical jump (power), Illinois agility.",
            "Principles: specificity, progressive overload, reversibility, recovery (SPORR); <b>FITT</b> (frequency, intensity, time, type); avoid overtraining.",
            "Periodisation: <b>macrocycle</b> (long-term), <b>mesocycle</b> (2–8 weeks), <b>microcycle</b> (1 week); phases: preparation, competition, transition; tapering and peaking.",
            "Methods: continuous, fartlek, high-intensity interval training, circuit and weight training, plyometrics (eccentric then concentric, stretch-shortening cycle), PNF and static/dynamic stretching.",
            "Intensity is set using heart rate (Karvonen), % of 1RM or the Borg RPE scale.",
            "Adaptations to aerobic training: cardiac hypertrophy, increased stroke volume, capillarisation, more mitochondria and myoglobin; to strength training: hypertrophy, increased PC and glycogen, buffering.",
        ]),
        (W, [
            "When asked to design one session, give specific details (work:rest ratios, sets, reps, intensity) for one session, not a general description of a method.",
            "Plyometrics: describe the <b>eccentric stretch</b>, the <b>muscle spindles</b> triggering the stretch reflex, and a powerful <b>concentric</b> contraction.",
            "Make sure adaptations are muscular when asked for muscular (not vascular) ones.",
        ]),
    ], keys=[("Periodisation", "Dividing training into periods to peak at the right time."), ("Tapering", "Reducing training volume before competition."),
             ("Validity", "A test measures what it claims to measure.")],
       mistakes=["Describing a method in general when one session is asked for.", "Giving vascular adaptations when muscular ones are asked for."]),

    Note("injury", [
        ("Injury and recovery", [
            "<b>Acute</b> injuries happen suddenly (fractures, dislocations, sprains, strains, concussion); <b>chronic</b> injuries develop over time (tendinopathy, stress fractures, shin splints).",
            "Prevention: screening, protective equipment, <b>warm-up</b> (increases muscle temperature and elasticity, synovial fluid, nerve conduction), flexibility training, taping and bracing, correct technique.",
            "Rehabilitation: proprioceptive training, strength training, <b>hyperbaric chambers</b> (more oxygen in plasma speeds healing), <b>cryotherapy</b> (cold reduces swelling and pain), hydrotherapy, ice baths, massage, compression garments, sleep and nutrition.",
            "Responding: SALTAPS on-field assessment, concussion protocols (HIA), RICE/PRICE.",
        ]),
        (W, [
            "Be specific: 'warm-up increases range of motion, reducing the risk of <b>muscle strains</b>' – 'less injury' alone is too vague.",
            "Discuss limits too: warm-ups and cool-downs reduce but do not prevent injury; distinguish dynamic and static stretching in warm-ups.",
            "Keep to the question's focus – if it asks about prevention, avoid long descriptions of rehabilitation technology.",
        ]),
    ], keys=[("Hyperbaric chamber", "Pressurised chamber increasing oxygen absorbed into plasma."), ("Cryotherapy", "Use of cold to treat injury and aid recovery.")],
       mistakes=["Giving 'reduces injury' without naming the injury or mechanism.", "Discussing only positives in an evaluate question."]),

    Note("linear-motion", [
        ("Newton and motion", [
            "<b>Newton's first law</b> (inertia): a body stays at rest or constant velocity unless acted on by a net external force. <b>Second</b>: F = ma; acceleration is proportional to net force. <b>Third</b>: every action has an equal and opposite reaction (ground reaction force).",
            "Forces: weight, reaction, friction, air resistance. <b>Net force</b> = resultant of all forces; balanced forces give constant velocity, unbalanced forces give acceleration.",
            "<b>Centre of mass</b>: the point where mass is concentrated; stability increases with a lower centre of mass, larger base of support, line of gravity central over the base, greater mass.",
            "Measures: distance, displacement, speed (distance ÷ time), velocity (displacement ÷ time), acceleration ((v – u) ÷ t), <b>momentum</b> = mass × velocity.",
            "Impulse = force × time; force–time graphs show positive and negative impulse; area under the graph = impulse.",
            "Free-body diagrams: arrows from the centre of mass for weight, from the contact point for reaction and friction; length shows size.",
        ]),
        (W, [
            "Refer to <b>net force</b> explicitly: 'reaction force is greater than weight, creating an upward net force, so the jumper accelerates upwards'.",
            "Stability: 'the line of gravity falls from the centre of mass; stability increases when it falls in the centre of the base of support'.",
            "Show formula, substitution and units in calculations.",
        ]),
    ], keys=[("Net force", "Sum of all forces acting on a body."), ("Impulse", "Force × time; equals change in momentum."), ("Inertia", "Resistance of a body to a change in its state of motion.")],
       mistakes=["Omitting 'net force' when the question asks for it.", "Drawing free-body diagram arrows from the wrong points."]),

    Note("levers-angular", [
        ("Levers and angular motion", [
            "<b>First class</b> (fulcrum in the middle): neck extension. <b>Second class</b> (load in the middle): plantar flexion at the <b>ball of the foot</b> – mechanical advantage. <b>Third class</b> (effort in the middle): elbow flexion, knee extension – mechanical disadvantage but a large range of motion and speed.",
            "Mechanical advantage = effort arm ÷ load arm.",
            "<b>Moment of inertia</b> depends on mass and its distribution from the axis of rotation. <b>Angular momentum</b> = moment of inertia × angular velocity and is conserved in flight.",
            "Ice skater or diver: tucking decreases moment of inertia and increases angular velocity; extending does the opposite.",
        ]),
        (W, [
            "In evaluating levers, give both the advantage and disadvantage of each class with a sporting example.",
            "State the fulcrum location precisely: the ball of the foot for the second-class lever, not the ankle joint.",
            "Explain moment of inertia factors (mass, distribution) rather than just naming them.",
        ]),
    ], keys=[("Mechanical advantage", "Effort arm longer than load arm, so a small effort moves a large load."), ("Angular momentum", "Quantity of rotation: moment of inertia × angular velocity.")],
       mistakes=["Placing the second-class lever fulcrum at the ankle.", "Only giving one side of the lever evaluation."]),

    Note("projectiles-fluids", [
        ("Projectiles and fluids", [
            "Horizontal distance depends on <b>speed of release</b>, <b>angle of release</b> (45° when release and landing heights are equal; less when release height is higher), <b>height of release</b> and aerodynamic factors.",
            "Flight paths: parabolic when weight dominates (shot put); non-parabolic when air resistance is large (shuttlecock).",
            "<b>Drag</b> depends on velocity, cross-sectional area, shape/streamlining and surface characteristics.",
            "<b>Bernoulli principle</b>: air travelling faster over a longer surface creates lower pressure, generating <b>lift</b> (discus at an angle of attack; inverted aerofoil on cars gives downforce).",
            "<b>Magnus effect</b>: spin creates a pressure difference; topspin dips (lower pressure below), backspin floats (lower pressure above), sidespin swerves.",
        ]),
        (W, [
            "Use the terms 'velocity of airflow' and 'pressure gradient' rather than 'faster/slower air'.",
            "Do not mix up Bernoulli (shape/angle of attack) and Magnus (spin).",
        ]),
    ], keys=[("Angle of attack", "Most favourable angle of release for a projectile to gain lift."), ("Magnus effect", "Spin creates a pressure difference that makes a ball swerve.")],
       mistakes=["Confusing Bernoulli and Magnus principles.", "Explaining backspin incorrectly (it creates lift)."]),
]
