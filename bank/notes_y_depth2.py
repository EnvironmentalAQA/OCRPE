"""In-depth notes, part 2: diet and ergogenic aids, training, injury and biomechanics."""
from bank.notes_y_depth1 import D

NOTES = [
    D("diet-ergogenic", [
        ("In depth: the balanced diet for performance", [
            "Carbohydrate is the main fuel for high-intensity work; stored as glycogen in muscle and liver. Endurance athletes need about 6–10 g per kg of body mass per day; low glycogen means earlier fatigue ('hitting the wall').",
            "Fat is the main fuel at low intensity and the most energy-dense nutrient (9 kcal per g); it needs more oxygen to break down, so is used during long, steady exercise.",
            "Protein repairs and builds muscle tissue; power athletes need about 1.6–2 g per kg per day; it is a minor fuel only when glycogen is very low.",
            "Vitamins and minerals: iron for haemoglobin (oxygen transport), calcium for bone and muscle contraction, B vitamins for energy release, vitamin C for tissue repair. Fibre slows glucose absorption; water prevents dehydration and helps regulate temperature.",
            "Energy balance: energy intake = energy expenditure keeps weight stable. Basal metabolic rate + thermic effect of food + energy for physical activity = total daily energy expenditure.",
        ]),
        ("In depth: ergogenic aids, how each works and its risks", [
            "Glycogen loading: deplete then high-carbohydrate diet with tapering (or the modified 3-day high-carb version). Increases glycogen stores, delays fatigue. Risks: water retention, weight gain, bloating, irritability in the depletion phase.",
            "Creatine monohydrate: increases phosphocreatine stores, extends the ATP-PC system, faster recovery between repeated sprints. Risks: water retention, cramps, may harm kidneys and liver; little benefit for endurance events.",
            "Caffeine: stimulant of the central nervous system; increases alertness, reduces perception of fatigue, mobilises fat stores (glycogen sparing). Risks: insomnia, anxiety, diuretic effect, gastrointestinal problems.",
            "Bicarbonate (soda loading): increases buffering capacity of the blood, so more lactic acid can be tolerated in 400–1500 m events. Risks: vomiting, diarrhoea, stomach cramps.",
            "Nitrate (beetroot juice): dilates blood vessels, lowers the oxygen cost of exercise, improves endurance. Risks: headaches, stomach upset, red urine.",
            "Physiological aids: blood doping (more red blood cells, but increased blood viscosity, clotting, stroke, infection; illegal), intermittent hypoxic training, cooling aids (ice vests reduce core temperature; risk of ice burn and masking injury pain).",
            "Pharmacological (illegal): anabolic steroids (increase muscle mass and recovery, but liver damage, aggression, acne, heart disease), EPO (more red blood cells; thick blood, heart attack), human growth hormone (muscle growth and fat use; abnormal growth, diabetes).",
        ]),
    ], ("Evaluate the use of creatine and caffeine by a 100 m sprinter (8)", [
        "Creatine increases PC stores, so the ATP-PC system can resynthesise ATP for longer – useful for maintaining top speed to the finish and recovering between rounds.",
        "But: water retention increases body mass, which may reduce acceleration; individual response varies, with some athletes being non-responders.",
        "Caffeine stimulates the central nervous system, improving reaction time at the start and alertness.",
        "But: the main benefit of caffeine is glycogen sparing in endurance events, which is irrelevant to a 10-second sprint; side effects such as anxiety could affect a start.",
        "Both are legal, which matters ethically and for the risk of a doping violation.",
        "Judgement: creatine is the more appropriate aid for a sprinter because it targets the dominant energy system; caffeine has limited relevance.",
        "Mark-scheme tip: 8-mark evaluation questions want a benefit and a limitation for each aid, linked to the event, and a conclusion.",
    ]), [("Glycogen sparing", "using fat as fuel so that glycogen lasts longer"), ("Buffering", "neutralising acid to maintain blood pH")],
       ["Saying creatine is a steroid or illegal.", "Giving generic benefits without linking them to the performer's event."]),
    D("training", [
        ("In depth: planning with the principles of training", [
            "Specificity: training must match the energy system, muscles, movements and skills of the activity. Progressive overload: gradually increase intensity, duration or frequency (FITT). Reversibility: gains are lost when training stops. Recovery: adaptations take place during rest. Variance: prevents boredom and overuse injury. Moderation: avoid overtraining.",
            "Periodisation: macrocycle (a season or year), mesocycle (a block of 4–12 weeks with one focus), microcycle (a week or a few days). Phases: preparation (general then specific fitness), competition (maintain fitness, refine skill, taper), transition (active rest).",
            "Tapering: reduce volume but keep intensity in the 1–3 weeks before competition, so the athlete is fully recovered. Peaking: timing the best performance for the main competition. Double periodisation: two peaks in one season.",
        ]),
        ("In depth: methods of training and how intensity is set", [
            "Continuous training: 20+ minutes at 60–80% of maximum heart rate, develops the aerobic system. Fartlek: varied pace and terrain, works aerobic and anaerobic systems. Interval training: work periods with set relief periods; variables are duration of work, intensity, duration of rest, number of repetitions.",
            "HIIT: short maximal bursts with short recovery; improves both aerobic and anaerobic capacity in less time. Circuit training: stations targeting different components. Weight training: strength endurance (high reps, low weight, e.g. 3 x 15–20 at 50–60% 1RM) or maximum strength (low reps, heavy, e.g. 3 x 1–6 at 80–100% 1RM). Plyometrics: eccentric then rapid concentric contraction, develops power through the stretch-shortening cycle.",
            "Flexibility: static (active or passive), ballistic (bouncing, only for advanced performers), PNF (isometric contraction then a further stretch; uses the autogenic inhibition of the Golgi tendon organ).",
            "Intensity: heart rate training zones from the Karvonen formula (resting HR + % of heart-rate reserve); Borg RPE scale (6–20; RPE x 10 ≈ heart rate); % of 1RM for strength.",
            "Fitness tests: VO2 max (multi-stage fitness test, Cooper 12-minute run, direct gas analysis); strength (grip dynamometer, 1RM); power (vertical jump, Wingate); flexibility (sit and reach); speed (30 m sprint). Discuss validity and reliability: direct gas analysis is valid but costly; the bleep test is practical but motivation affects results.",
        ]),
    ], ("Design a mesocycle for a games player in the pre-season phase (6)", [
        "Focus on aerobic base early (continuous and fartlek), progressing to anaerobic and game-specific work (interval training, HIIT with sport-specific drills).",
        "Apply progressive overload: increase intensity or repetitions each microcycle, with a lighter recovery week every 3–4 weeks.",
        "Include strength and power work (weights, plyometrics) to match the explosive demands of the game.",
        "Monitor intensity with heart-rate zones or RPE; test fitness at the start and end to check progress.",
        "Build in rest days for adaptation and to avoid overtraining and injury.",
        "Mark-scheme tip: credit is for applying the principles, so justify each choice with the demand of the sport.",
    ]), [("Karvonen formula", "training HR = resting HR + x% (max HR − resting HR)"), ("Taper", "reducing volume before competition while maintaining intensity")],
       ["Confusing macrocycle and mesocycle.", "Naming a training method without giving how intensity, duration and rest are set."]),
    D("injury", [
        ("In depth: types of injury and acute treatment", [
            "Acute injuries happen suddenly (fractures, dislocations, strains, sprains, concussion). Chronic injuries develop over time through overuse (tendinopathy, stress fractures, shin splints, tennis elbow).",
            "Fractures: simple (closed), compound (open), greenstick, stress. A sprain is to a ligament; a strain is to a muscle or tendon – a frequent confusion in answers.",
            "Acute management: SALTAPS on-field assessment (see, ask, look, touch, active movement, passive movement, strength) and the RICE or PRICE protocol (protect, rest, ice, compression, elevation). Concussion: SCAT5 assessment; remove from play – 'if in doubt, sit them out'.",
        ]),
        ("In depth: prevention, rehabilitation and recovery", [
            "Prevention: screening (posture, cardiac, musculoskeletal), protective equipment, a proper warm-up (pulse raiser, mobility, dynamic stretching, skill rehearsal), correct technique and training load, taping and bracing.",
            "Rehabilitation: proprioceptive training (wobble boards, balance work), strength training, hyperbaric chambers (more oxygen dissolved in plasma speeds healing), cryotherapy (whole-body or ice baths reduce inflammation), hydrotherapy (water supports body weight, reducing load while allowing movement).",
            "Recovery: compression garments (improve venous return and lactate removal), massage and foam rollers, cold-water immersion, cooling aids, sleep and nutrition (protein for repair, carbohydrate for glycogen, hydration).",
        ]),
    ], ("Explain how a games player might recover from a hamstring strain (6)", [
        "Immediate: PRICE to reduce swelling and pain; stop playing.",
        "Early rehabilitation: hydrotherapy to allow movement without full body-weight loading.",
        "Cryotherapy and massage to reduce inflammation and improve blood flow.",
        "Progressive strengthening (eccentric hamstring exercises) and proprioceptive work to restore control.",
        "Sleep and protein intake to support tissue repair; graded return to sport-specific drills before a match.",
    ]), [("SALTAPS", "on-field injury assessment sequence"), ("Proprioception", "awareness of the position of body parts")],
       ["Calling a ligament injury a strain."]),
    D("linear-motion", [
        ("In depth: Newton's laws applied", [
            "First law (inertia): a body remains at rest or in uniform motion unless acted on by an external force – the sprinter stays in the blocks until a net force acts; a cyclist keeps moving until friction and air resistance slow them.",
            "Second law (acceleration): F = m × a; the acceleration is proportional to the force applied and in the direction of the force – the harder a footballer kicks the ball, the greater its acceleration.",
            "Third law (reaction): for every action there is an equal and opposite reaction – a sprinter pushes back and down on the blocks, the blocks push forward and up on the sprinter (ground reaction force).",
        ]),
        ("In depth: quantities, forces and graphs", [
            "Scalar: size only (distance, speed, mass). Vector: size and direction (displacement, velocity, acceleration, force, momentum). Speed = distance ÷ time; velocity = displacement ÷ time; acceleration = change in velocity ÷ time; momentum = mass × velocity.",
            "Vertical forces: weight (mass × 9.8) and reaction. Horizontal forces: friction and air resistance. Friction is increased by spikes and studs, rough surfaces, and a larger normal reaction; air resistance by velocity, frontal cross-sectional area, shape and surface.",
            "Free-body diagrams: draw from the centre of mass (weight) and the point of contact (reaction, friction); arrow lengths show relative size; net force decides acceleration.",
            "Impulse = force × time; equals change in momentum. A positive impulse accelerates (take-off), a negative impulse decelerates (landing, foot-strike). Graphs: the area under a force–time curve is impulse; a sprinter's graph has a larger positive area when accelerating at the start of a race, equal positive and negative areas at constant velocity and a larger negative area when slowing down at the end.",
            "Graphs of motion: the gradient of a distance–time graph is speed; the gradient of a velocity–time graph is acceleration; the area under a velocity–time graph is distance.",
        ]),
    ], ("Use Newton's laws to explain a sprint start (3)", [
        "First law: the sprinter remains at rest in the blocks until a force is applied by the leg muscles.",
        "Second law: the larger the force applied to the blocks, the greater the acceleration away from them.",
        "Third law: the sprinter pushes back on the blocks and an equal and opposite reaction force pushes the sprinter forwards.",
        "Mark-scheme tip: state the law and apply it – a law without the sprint example scores nothing.",
    ]), [("Impulse", "force × time, equal to the change in momentum"), ("Net force", "the resultant of all forces acting")],
       ["Drawing the reaction force arrow from the centre of mass instead of from the point of contact."]),
    D("levers-angular", [
        ("In depth: levers", [
            "First-class lever: fulcrum in the middle (neck extension when heading a ball, elbow extension). Second-class: load in the middle (plantarflexion of the ankle when on the toes). Third-class: effort in the middle (most joints – elbow flexion, knee extension, hip).",
            "Mechanical advantage: when the effort arm is longer than the load arm (second-class), a heavy load can be moved with little effort, but range and speed are small. Mechanical disadvantage: when the load arm is longer (third-class), a large effort is needed but range and speed of movement are large.",
            "Remember the rhyme '1-2-3, F-L-E' for what is in the middle of each class.",
        ]),
        ("In depth: angular motion", [
            "Angular motion: movement around an axis caused by an eccentric force (a force applied outside the centre of mass), producing torque.",
            "Moment of inertia: the resistance of a body to change its state of angular motion; depends on mass and how far the mass is distributed from the axis of rotation. Tucked = low moment of inertia; extended = high.",
            "Angular velocity: the rate of rotation. Angular momentum = moment of inertia × angular velocity, and it is conserved in flight. So when a diver tucks, moment of inertia falls and angular velocity rises; opening out before entry increases moment of inertia and slows the rotation.",
            "Graphs: draw moment of inertia and angular velocity as mirror images, with angular momentum as a flat line.",
        ]),
    ], ("Explain how a trampolinist controls the speed of a somersault (4)", [
        "Angular momentum is generated at take-off by an eccentric force and is conserved during flight.",
        "Tucking reduces the moment of inertia by bringing mass closer to the axis, so angular velocity increases.",
        "Extending the body before landing increases moment of inertia, so angular velocity decreases.",
        "This allows the rotation to be completed and a controlled landing.",
    ]), [("Moment of inertia", "resistance of a body to change in its rotation"), ("Eccentric force", "force applied outside the centre of mass, causing rotation")],
       ["Saying angular momentum increases when the performer tucks; it is conserved."]),
    D("projectiles-fluids", [
        ("In depth: projectile motion", [
            "Factors affecting horizontal distance: speed of release (most important), angle of release, height of release, and aerodynamic factors.",
            "Optimum angle: 45° if release and landing heights are equal; less than 45° when release is above landing (shot put, about 38–42°); more than 45° when release is below landing.",
            "Flight paths: a shot put has a parabolic path because weight dominates and air resistance is small; a shuttlecock has a non-parabolic path because air resistance dominates.",
            "Parallelogram of forces: draw weight and air resistance from the centre of mass and the resultant as the diagonal. Large weight, small air resistance = resultant close to weight.",
        ]),
        ("In depth: fluid mechanics and spin", [
            "Drag is increased by velocity, frontal cross-sectional area, a rough surface and a non-streamlined shape. Cyclists, swimmers and skiers reduce drag with body position, clothing and equipment.",
            "Lift: an aerofoil shape (or angle of attack of a discus or javelin) makes air travel faster over the top, creating lower pressure above (Bernoulli principle) and an upward force that lengthens flight. Racing cars and speed skiers use an inverted aerofoil to push down for grip.",
            "Magnus effect: spin creates a pressure difference across the ball. Topspin: high pressure on top, ball dips (tennis). Backspin: low pressure on top, ball floats further (golf drive). Sidespin: hooks or slices (football free kick).",
            "Spin is created by an eccentric force applied off-centre to the ball.",
        ]),
    ], ("Explain how topspin affects the flight path of a tennis ball (4)", [
        "An eccentric force is applied to the top of the ball, making it rotate forwards.",
        "The top of the ball moves against the airflow, so air slows and pressure is high above the ball.",
        "Air below travels faster, so pressure is lower below the ball.",
        "The ball moves from high to low pressure (Magnus force), so it dips sharply and has a shorter flight.",
    ]), [("Bernoulli principle", "faster-moving air exerts lower pressure"), ("Magnus effect", "pressure difference caused by spin, deflecting the ball")],
       ["Drawing a Magnus diagram with the pressures reversed for topspin."]),
]
