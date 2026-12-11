"""In-depth notes, part 1: applied anatomy and physiology, exercise physiology and biomechanics.
Each topic gets detailed explanation sections and an extended model answer, layered on top of the existing notes."""
from gen.model import Note


def D(topic, sections, model=None, keys=(), mistakes=()):
    secs = list(sections)
    if model:
        secs.append(("Extended answer: " + model[0], model[1]))
    return Note(topic, secs, keys=list(keys), mistakes=list(mistakes))


NOTES = [
    D("skeletal-muscular", [
        ("In depth: joint types and movement planes", [
            "Synovial joints are freely moveable and have articular cartilage (reduces friction, absorbs shock), a synovial membrane that secretes synovial fluid (lubricates and nourishes the cartilage), a joint capsule and ligaments (join bone to bone, give stability).",
            "Ball and socket (shoulder, hip): flexion, extension, abduction, adduction, horizontal flexion/extension, medial and lateral rotation, circumduction. Hinge (elbow, knee, ankle): flexion and extension; the ankle also plantarflexion and dorsiflexion.",
            "Planes and axes: sagittal plane about the transverse axis (flexion/extension – running, a somersault); frontal plane about the sagittal axis (abduction/adduction – a star jump, a cartwheel); transverse plane about the longitudinal axis (rotation – a discus spin, a full twist).",
            "In analysis questions always name the joint, the articulating bones, the movement, the agonist and the type of contraction: e.g. the knee (femur and tibia) extends in the upward phase of a squat; agonist quadriceps, concentric.",
        ]),
        ("In depth: muscle action and contraction types", [
            "Agonist: the muscle producing the movement. Antagonist: lengthens to allow it. Fixator: stabilises the origin so the agonist works efficiently.",
            "Isotonic concentric: the muscle shortens under tension (upward phase of a bicep curl, biceps brachii). Isotonic eccentric: the muscle lengthens under tension, controlling the movement (downward phase of a bicep curl, biceps brachii still the agonist).",
            "Isometric: tension without length change (holding a plank, a gymnast's handstand).",
            "A common trap: in the downward phase of a squat the quadriceps are the agonist working eccentrically – not the hamstrings concentrically – because they control the lowering against gravity.",
            "Key muscle pairs: biceps/triceps (elbow); quadriceps/hamstrings (knee); gastrocnemius and soleus/tibialis anterior (ankle); hip flexors (iliopsoas)/gluteus maximus (hip); anterior deltoid/posterior deltoid (shoulder); pectoralis major/latissimus dorsi.",
        ]),
    ], ("Analyse the knee and ankle in the take-off of a vertical jump (4)", [
        "Knee: extension; agonist quadriceps (rectus femoris, vastus group); antagonist hamstrings; concentric contraction.",
        "Ankle: plantarflexion; agonist gastrocnemius and soleus; antagonist tibialis anterior; concentric contraction.",
        "Both occur in the sagittal plane about the transverse axis.",
        "Mark-scheme tip: one mark per correct element, so list movement, agonist, antagonist and contraction separately for each joint.",
    ]), [("Fixator", "muscle that stabilises the origin of the agonist"), ("Eccentric contraction", "muscle lengthens under tension, controlling movement")],
       ["Calling the hamstrings the agonist in the lowering phase of a squat."]),
    D("neuromuscular", [
        ("In depth: fibre types and recruitment", [
            "Slow oxidative (type I): small motor neurones, slow contraction speed, low force, high fatigue resistance, many mitochondria, high myoglobin and capillary density, high aerobic capacity – marathon running.",
            "Fast oxidative glycolytic (type IIa): larger neurones, fast contraction, high force, moderate fatigue resistance; can be trained to become more aerobic – 800 m, midfield games players.",
            "Fast glycolytic (type IIx): largest neurones, fastest contraction and highest force, low fatigue resistance, high PC and glycogen stores – sprint start, shot put.",
            "Motor unit: one motor neurone and the fibres it supplies; all fibres of a unit are the same type. All-or-none law: if the stimulus reaches threshold, every fibre in the unit contracts fully.",
            "Strength of contraction is graded by spatial summation (recruiting more and larger motor units), wave summation (repeated impulses with no time to relax, leading to tetanic contraction) and by the size of the motor units recruited.",
        ]),
        ("In depth: proprioceptors and PNF", [
            "Muscle spindles detect how far and how fast a muscle is stretched and trigger the stretch reflex (muscle contracts to prevent overstretching).",
            "Golgi tendon organs detect tension; during an isometric contraction they cause autogenic inhibition – the muscle relaxes, allowing a greater stretch.",
            "PNF (contract–relax–contract): passive stretch, isometric contraction for about 10 s, then a further stretch. This overrides the stretch reflex and develops flexibility.",
            "Training effects: endurance training increases mitochondria, myoglobin and capillaries in type I and IIa fibres; strength/power training causes hypertrophy of type IIx and IIa fibres.",
        ]),
    ], ("Explain how the nervous system controls the force of a muscle contraction (4)", [
        "A motor neurone carries an impulse to the motor end plate; if threshold is reached all fibres in the unit contract (all-or-none law).",
        "Spatial summation: more motor units, and larger fast-twitch units, are recruited for greater force.",
        "Wave summation: rapid repeated impulses with no time to relax produce a smooth, sustained tetanic contraction.",
        "Example: a shot putter recruits large fast glycolytic motor units at maximal frequency for peak force.",
    ]), [("Motor unit", "a motor neurone and the muscle fibres it stimulates"), ("Autogenic inhibition", "Golgi tendon organs cause muscle relaxation under high tension")],
       ["Saying a motor unit can contract partly – it contracts fully or not at all."]),
    D("cardiovascular", [
        ("In depth: cardiac control and the cardiac cycle", [
            "The heart is myogenic: the SA node generates the impulse; it spreads across the atria (atrial systole), is delayed at the AV node (lets the atria finish contracting), then passes down the bundle of His and Purkinje fibres so the ventricles contract from the apex upwards (ventricular systole).",
            "The cardiac control centre in the medulla oblongata adjusts heart rate. Chemoreceptors detect rising CO2 / falling pH; baroreceptors detect blood pressure; proprioceptors detect movement. The sympathetic nervous system (accelerator nerve) increases rate; the parasympathetic (vagus nerve) decreases it.",
            "Hormonal control: adrenaline is released before and during exercise – the anticipatory rise – increasing the force and rate of contraction.",
            "Venous return mechanisms: skeletal muscle pump, respiratory pump, pocket valves, smooth muscle in vein walls and gravity (upper body). Starling's law: greater venous return stretches the ventricles more, so they contract with greater force, increasing stroke volume.",
        ]),
        ("In depth: blood redistribution and oxygen transport", [
            "Vascular shunt: during exercise vasodilation of arterioles and opening of pre-capillary sphincters to working muscles; vasoconstriction and closing of sphincters to the gut, kidneys and liver. Controlled by the vasomotor centre.",
            "At rest muscles receive about 15–20% of cardiac output; during maximal exercise about 80–85%.",
            "Oxygen is carried mainly as oxyhaemoglobin (about 97%). The oxyhaemoglobin dissociation curve shifts right during exercise (Bohr shift) because of higher temperature, higher CO2 / lower pH – haemoglobin releases more oxygen to muscles.",
            "a-vO2 difference: the difference in oxygen content between arterial and venous blood; it increases during exercise and after endurance training.",
            "Training adaptations: cardiac hypertrophy, increased stroke volume, lower resting heart rate (bradycardia), more capillaries, more red blood cells and plasma volume.",
        ]),
    ], ("Explain how heart rate increases at the start of exercise (5)", [
        "Anticipatory rise: adrenaline released before exercise stimulates the SA node.",
        "Chemoreceptors detect increased CO2 and lactic acid / decreased pH; proprioceptors detect movement; baroreceptors detect changes in pressure.",
        "Information goes to the cardiac control centre in the medulla oblongata.",
        "Sympathetic stimulation via the accelerator nerve increases the firing rate of the SA node.",
        "Parasympathetic (vagus) stimulation decreases, so heart rate rises.",
    ]), [("Starling's law", "increased venous return increases stretch and force of ventricular contraction, raising stroke volume"),
         ("Bohr shift", "rightward shift of the oxyhaemoglobin curve, releasing more O2 to muscles")],
       ["Saying the brain 'tells the heart to beat faster' without naming the control centre, receptors and nerves."]),
    D("respiratory", [
        ("In depth: mechanics and control of breathing", [
            "Inspiration at rest: diaphragm contracts and flattens, external intercostals contract, ribs lift up and out; thoracic volume increases, pressure falls below atmospheric, air flows in.",
            "Inspiration during exercise: additional muscles – sternocleidomastoid, scalenes, pectoralis minor – increase thoracic volume further.",
            "Expiration at rest is passive (muscles relax). During exercise it is active: internal intercostals and abdominals contract to pull the ribs down and in more forcefully.",
            "Respiratory control centre (medulla): chemoreceptors (CO2, pH), proprioceptors, thermoreceptors and baroreceptors send information. The inspiratory centre increases the rate and depth via the phrenic and intercostal nerves; stretch receptors in the lungs trigger the expiratory centre (Hering–Breuer reflex) to prevent over-inflation.",
        ]),
        ("In depth: gaseous exchange and lung volumes", [
            "Diffusion occurs from high to low partial pressure. At the alveoli pO2 is higher than in the blood, so O2 diffuses in; pCO2 is higher in the blood, so CO2 diffuses out.",
            "At the muscles the gradient is larger during exercise because the muscle uses more O2 and produces more CO2 – a steeper diffusion gradient.",
            "Lung volumes during exercise: tidal volume increases; inspiratory and expiratory reserve volumes decrease; residual volume stays about the same; minute ventilation (VE = TV × f) increases from about 6 L/min to over 100 L/min.",
            "Alveoli adaptations: large surface area, one-cell-thick walls, extensive capillary network, moist surface.",
        ]),
    ], ("Explain how gas exchange at the muscles changes during exercise (4)", [
        "Working muscles consume more O2, lowering pO2 in the muscle and raising pCO2.",
        "This increases the partial pressure gradient, so more O2 diffuses from the blood into the muscle and more CO2 diffuses out.",
        "Higher temperature, CO2 and acidity cause the Bohr shift – oxyhaemoglobin releases more O2.",
        "Myoglobin in the muscle stores O2 and transports it to the mitochondria.",
    ]), [("Minute ventilation", "tidal volume × breathing frequency"), ("Partial pressure", "pressure exerted by one gas in a mixture")],
       ["Saying 'oxygen moves from high to low concentration' without using partial pressure."]),
    D("energy-systems", [
        ("In depth: the three energy systems", [
            "ATP-PC system: anaerobic, in the sarcoplasm; phosphocreatine → phosphate + creatine + energy (catalysed by creatine kinase), used to resynthesise ATP; yields 1 ATP per PC; lasts about 8–10 seconds; no fatiguing by-products. Used in a 100 m sprint, a high jump.",
            "Glycolytic (anaerobic glycolysis): glucose → pyruvate → lactic acid (enzyme phosphofructokinase, PFK; then lactate dehydrogenase); yields 2 ATP per glucose; dominant from about 10 s to 3 min; lactic acid lowers pH and inhibits enzymes, causing fatigue. Used in a 400 m.",
            "Aerobic system: three stages – glycolysis (sarcoplasm, 2 ATP), Krebs cycle (mitochondrial matrix, 2 ATP, CO2 produced), electron transport chain (cristae, 34 ATP, water formed). Fats can be used via beta-oxidation, giving much more ATP but needing more oxygen. Used in a marathon.",
            "Energy continuum: all systems work at once; the dominant one depends on intensity and duration. Games players switch between systems with intensity.",
        ]),
        ("In depth: oxygen consumption and recovery", [
            "Oxygen deficit: at the start of exercise oxygen supply lags demand, so energy comes anaerobically.",
            "EPOC (excess post-exercise oxygen consumption) – fast component (alactacid): restores ATP and PC stores (about 50% in 30 s, full in 3 min) and resaturates myoglobin with oxygen.",
            "Slow component (lactacid): removes lactic acid (converted to pyruvate and oxidised, or to glycogen/glucose via the Cori cycle in the liver), maintains raised heart and breathing rates, and raises body temperature back down.",
            "Implications for training: work–relief ratios (1:3 for ATP-PC, 1:2 for glycolytic), active recovery to speed lactate removal, cool-downs, ice baths, and nutrition (carbohydrate within 30 min).",
            "VO2 max is the maximum volume of oxygen taken in and used per minute; it is increased by aerobic training and depends on genetics, age, sex and body composition.",
        ]),
    ], ("Explain how the energy systems supply energy in a 400 m race (6)", [
        "First 8–10 s: ATP-PC system – PC broken down by creatine kinase to resynthesise ATP rapidly, no fatiguing by-products.",
        "As PC depletes, anaerobic glycolysis becomes dominant: glucose broken down by PFK to pyruvate, then lactic acid; 2 ATP per glucose.",
        "Lactic acid accumulates, lowering pH, inhibiting enzymes and causing fatigue in the final 100 m.",
        "Aerobic system contributes a small proportion, increasing as the race goes on.",
        "Recovery: fast EPOC restores PC and myoglobin; slow EPOC removes lactic acid.",
        "Mark-scheme tip: link each system to a time/phase of the race to earn application marks.",
    ]), [("Phosphofructokinase (PFK)", "the rate-limiting enzyme of glycolysis"), ("Cori cycle", "lactic acid converted to glucose in the liver")],
       ["Describing the energy systems as switching on and off rather than overlapping on a continuum."]),
    D("environment", [
        ("In depth: altitude", [
            "Above about 1,500 m the partial pressure of oxygen falls (the percentage of oxygen stays 21%). The gradient for diffusion at the alveoli is smaller, so haemoglobin saturation falls.",
            "Immediate effects: increased breathing and heart rate, reduced stroke volume (plasma volume falls), reduced VO2 max, earlier onset of anaerobic respiration and fatigue.",
            "Acclimatisation (after 3–4 weeks): more EPO, more red blood cells and haemoglobin, more capillaries and mitochondria, better buffering of lactic acid.",
            "Training methods: live high, train low; altitude tents and chambers; intermittent hypoxic training. Drawbacks: altitude sickness, difficulty training at intensity, benefits lost within weeks of return, cost.",
        ]),
        ("In depth: heat", [
            "Heat is lost by radiation, conduction, convection and evaporation of sweat. In high humidity evaporation is less effective.",
            "Effects of heat: dehydration, reduced plasma volume, increased blood viscosity, reduced stroke volume, cardiovascular drift (heart rate rises to maintain cardiac output), reduced performance, risk of heat exhaustion and heatstroke.",
            "Strategies: acclimatisation (10–14 days), pre-cooling (ice vests, cold drinks), hydration with electrolytes, appropriate clothing, scheduling events at cooler times.",
        ]),
    ], ("Evaluate altitude training for an endurance athlete (6)", [
        "Benefit: increased EPO and red blood cell count increase oxygen-carrying capacity, improving VO2 max at sea level.",
        "Benefit: more capillaries and mitochondria improve oxygen delivery and use.",
        "Limitation: lower pO2 means athletes cannot train at the same intensity – possible detraining.",
        "Limitation: altitude sickness, cost and time away from home.",
        "Limitation: effects are lost within about 4–6 weeks of returning.",
        "Judgement: 'live high, train low' gives the physiological benefit while allowing high-intensity training.",
    ]), [("Cardiovascular drift", "rise in heart rate during prolonged exercise in heat as stroke volume falls")],
       ["Saying there is less oxygen in the air at altitude – the percentage is the same; the partial pressure is lower."]),
]
