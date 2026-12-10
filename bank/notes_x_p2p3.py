"""Fuller revision notes for H555 Paper 2 (psychology) and Paper 3 (socio-cultural), aimed at exam answers (merged by build.py)."""
from gen.model import Note

W = "How to word it for the marks"

NOTES = [
    Note("skill-classification", [
        ("Classification and transfer", [
            "Characteristics of skill: learned, goal-directed, efficient, aesthetic, fluent, consistent.",
            "Continua (justify each placement): <b>difficulty</b> (simple–complex: information, decisions), <b>environmental influence</b> (open–closed), <b>pacing</b> (self-paced–externally paced), <b>continuity</b> (discrete–serial–continuous), <b>muscular involvement</b> (gross–fine), <b>organisation</b> (low–high: how easily the skill can be broken into subroutines).",
            "Transfer: <b>positive</b> (one skill helps another – overarm throw to tennis serve), <b>negative</b> (one hinders – badminton wrist action into tennis), <b>zero</b>, <b>bilateral</b> (limb to limb), <b>proactive</b> (earlier skill affects later), <b>retroactive</b> (new skill affects an earlier one).",
            "Coaches promote positive transfer by making practice realistic, pointing out similarities, ensuring the first skill is well learned, and rewarding transfer.",
        ]),
        (W, [
            "Classify with a reason: 'a penalty kick is <b>self-paced</b> because the taker decides when to start the run-up'.",
            "Define transfer without repeating the word ('positive transfer is when one skill <b>helps the learning</b> of another').",
            "Don't mix up proactive (earlier → later) and retroactive (later → earlier).",
        ]),
    ], keys=[("Open skill", "Affected by the environment; decisions needed."), ("Low organisation", "Easily broken into subroutines."), ("Bilateral transfer", "Transfer from one limb to the other.")],
       mistakes=["Placing a skill on a continuum without justification.", "Repeating the word being defined."]),

    Note("practice-guidance", [
        ("Practice and learning", [
            "Methods: <b>whole</b> (high organisation, fast skills – golf swing), <b>part</b> (low organisation, complex – swimming strokes), <b>whole-part-whole</b>, <b>progressive part</b> (chaining – triple jump).",
            "Types: <b>massed</b> (no rest; fit, experienced performers, discrete skills), <b>distributed</b> (rest intervals; beginners, dangerous or complex skills), <b>fixed</b> (closed skills, grooving), <b>varied</b> (open skills, builds schema), mental practice.",
            "Stages of learning: <b>cognitive</b> (understanding, many errors, extrinsic feedback), <b>associative</b> (practice, fewer errors, starting to use intrinsic feedback), <b>autonomous</b> (automatic, consistent, attention to the environment).",
            "Guidance: visual (demonstrations – cognitive), verbal (associative/autonomous), manual (physical shaping), mechanical (aids such as floats, harnesses).",
            "Feedback: intrinsic (kinaesthetic, from proprioceptors) and extrinsic; positive and negative; knowledge of results and knowledge of performance; terminal and concurrent.",
            "Learning plateaus and how to overcome them (goal setting, variety, rest).",
        ]),
        (W, [
            "Match the method to the skill's classification: 'whole practice suits a <b>high-organisation</b> skill because subroutines are closely linked'.",
            "Intrinsic feedback is 'information from <b>proprioceptors/kinaesthesis</b>', not just 'from within'.",
            "Know high and low organisation precisely; examiners saw them the wrong way round.",
        ]),
    ], keys=[("Varied practice", "Changing practice conditions to build schema."), ("Knowledge of performance", "Feedback about the quality of the movement.")],
       mistakes=["Getting high and low organisation the wrong way round.", "Defining intrinsic feedback without mentioning proprioceptors."]),

    Note("learning-theories", [
        ("Theories", [
            "<b>Operant conditioning</b> (Skinner): trial and error shaped by <b>positive reinforcement</b> (praise), <b>negative reinforcement</b> (removing an unpleasant stimulus such as criticism when the correct response occurs) and <b>punishment</b> (to weaken a response).",
            "<b>Bandura's observational learning</b>: Attention, Retention, Motor reproduction, Motivation → matching performance. Demonstrations should be accurate, from a significant other, and repeated.",
            "<b>Social development theory</b> (Vygotsky): learning through social interaction; zone of proximal development; more knowledgeable other.",
            "<b>Insight learning</b> (Gestalt): learning the whole problem, using past experience and thinking.",
        ]),
        (W, [
            "Focus on benefits when asked: 'positive reinforcement strengthens the S–R bond, increasing the chance the correct response is repeated'.",
            "For Bandura, name each stage and apply it to a sport.",
        ]),
    ], keys=[("Negative reinforcement", "Removing an unpleasant stimulus when the correct response is shown."), ("Zone of proximal development", "Gap between what a learner can do alone and with help.")],
       mistakes=["Treating negative reinforcement as punishment.", "Describing theories instead of evaluating benefits."]),

    Note("information-processing", [
        ("Models", [
            "<b>Whiting's model</b>: input data from display → receptor systems → perceptual mechanism → translatory mechanism → effector mechanism → muscular system → output data, with feedback.",
            "<b>Working memory model</b> (Baddeley and Hitch): central executive, phonological loop, visuospatial sketchpad, episodic buffer; links with long-term memory.",
            "Ensuring storage in long-term memory: chunking, association, practice, simplicity.",
            "<b>Reaction time</b> = time from stimulus onset to the start of the response; movement time; response time. <b>Hick's law</b>: reaction time increases with the number of choices. <b>Psychological refractory period</b>: a second stimulus slows reaction (dummies, fakes).",
            "<b>Schema theory</b> (Schmidt): recall schema (initial conditions, response specifications) and recognition schema (sensory consequences, response outcomes).",
        ]),
        (W, [
            "Use specific components in order when describing a model.",
            "If the question asks about learning, write about how memory helps learning – not performance or the multi-store model.",
        ]),
    ], keys=[("Hick's law", "Choice reaction time increases as the number of choices increases."), ("Schema", "Generalised set of rules for adapting movements.")],
       mistakes=["Writing about the multi-store model when the working memory model is required.", "Confusing reaction time with response time."]),

    Note("personality-attitudes", [
        ("Personality and attitudes", [
            "<b>Trait theory</b>: personality is innate and stable (extroversion, neuroticism). <b>Social learning</b>: learned from significant others. <b>Interactionist</b> (Hollander): psychological core, typical responses, role-related behaviour. B = f(P × E).",
            "Attitudes: <b>triadic model</b> – cognitive (beliefs), affective (feelings), behavioural (actions).",
            "Changing attitudes: <b>persuasive communication</b> (credible persuader, clear message, receptive audience, situation) and <b>cognitive dissonance</b> (create conflict in one component so the person changes the attitude).",
        ]),
        (W, [
            "If the question asks how to change an attitude, answer with persuasive communication or cognitive dissonance – not how attitudes form.",
            "Evaluate trait theory: it ignores the environment, so poor at predicting behaviour.",
        ]),
    ], keys=[("Cognitive dissonance", "Psychological discomfort when beliefs conflict, motivating change."), ("Interactionist approach", "Behaviour depends on personality and environment.")],
       mistakes=["Describing attitude formation when asked about changing attitudes.", "Describing triadic components when asked about strategies."]),

    Note("arousal-anxiety", [
        ("Theories and management", [
            "<b>Drive theory</b>: performance increases with arousal (best for well-learned, simple skills). <b>Inverted U</b>: performance rises to an optimal level of arousal then falls. <b>Catastrophe theory</b>: with high cognitive anxiety, past the optimum performance drops dramatically. <b>Zone of optimal functioning</b> (Hanin): individual range. <b>Peak flow</b> experience.",
            "Anxiety: <b>somatic</b> (physical) and <b>cognitive</b> (worry); <b>state</b> and <b>trait</b>; competitive trait anxiety.",
            "Measuring anxiety: questionnaires (SCAT, CSAI-2), observation, physiological tests – with strengths and weaknesses.",
            "Management: cognitive (imagery, mental rehearsal, positive self-talk, thought stopping) and somatic (progressive muscle relaxation, biofeedback, centring, breathing control).",
        ]),
        (W, [
            "State the relationship precisely: 'as arousal increases, performance increases <b>up to an optimal level</b> of arousal'.",
            "Refer to 'over-arousal' rather than anxiety or pressure when that is what the theory describes.",
        ]),
    ], keys=[("Somatic anxiety", "Physical symptoms of anxiety."), ("Catastrophe theory", "Sudden performance drop when high cognitive anxiety meets over-arousal.")],
       mistakes=["Saying 'arousal and performance both increase' instead of stating the effect of arousal on performance.", "Not referring to the optimal level."]),

    Note("aggression-motivation", [
        ("Aggression, motivation, social facilitation", [
            "Aggression (intent to harm, outside the rules) vs <b>assertion</b> (forceful within the rules).",
            "Theories: <b>instinct</b>, <b>frustration–aggression</b>, <b>aggressive cue</b> (Berkowitz), <b>social learning</b>. Control: punishment, role models, stress management, reward non-aggression.",
            "Motivation: intrinsic and extrinsic; tangible and intangible rewards.",
            "<b>Social facilitation</b> (Zajonc): presence of others raises arousal; helps experts and simple skills; inhibits novices. <b>Evaluation apprehension</b> (Cottrell).",
        ]),
        (W, [
            "Evaluate theories with both supporting and opposing points (e.g. social learning: some see aggression but are not aggressive).",
            "Apply strategies to a performer and situation.",
        ]),
    ], keys=[("Assertion", "Forceful behaviour within the rules with no intent to harm."), ("Evaluation apprehension", "Anxiety from being judged by others.")],
       mistakes=["Calling legal hard tackles aggression."]),

    Note("groups-leadership", [
        ("Groups and leadership", [
            "<b>Tuckman</b>: forming, storming, norming, performing.",
            "<b>Cohesion</b>: task and social (Carron's antecedents: environmental, personal, leadership, team).",
            "<b>Steiner</b>: actual productivity = potential productivity – losses due to faulty processes (motivation losses, coordination losses). <b>Ringelmann effect</b>: average individual performance falls as group size rises. <b>Social loafing</b>.",
            "Leadership: emergent vs prescribed; autocratic, democratic, laissez-faire. <b>Fiedler's contingency model</b>; <b>Chelladurai's multi-dimensional model</b> (required, preferred and actual behaviour).",
        ]),
        (W, [
            "Use Steiner to answer the question rather than describe it: 'coordination losses arise because players have not practised moves together'.",
            "Strategies: give individual responsibility, measure individual performance, team-building, rewards.",
        ]),
    ], keys=[("Social loafing", "Individual effort falls when in a group."), ("Ringelmann effect", "Individual performance falls as group size increases.")],
       mistakes=["Describing Steiner's model instead of applying it."]),

    Note("goals-attribution", [
        ("Goals, attribution and confidence", [
            "Goals: outcome, performance and process. SMARTER principles.",
            "<b>Weiner's model</b>: locus of causality (internal/external) and stability (stable/unstable). <b>Self-serving bias</b>: success to internal, failure to external. <b>Learned helplessness</b> from internal, stable failure. <b>Attribution retraining</b>.",
            "<b>Bandura's self-efficacy</b>: performance accomplishments, vicarious experiences, verbal persuasion, emotional arousal. <b>Vealey's sport confidence</b> model.",
            "Home field advantage and leadership influence confidence.",
        ]),
        (W, [
            "When asked how goal setting helps, explain benefits (motivation, focus, confidence) rather than listing SMART principles.",
            "Use specific personal examples: 'remembering scoring a penalty in the last game increases self-efficacy'.",
        ]),
    ], keys=[("Learned helplessness", "Belief that failure is inevitable."), ("Self-efficacy", "Situation-specific confidence.")],
       mistakes=["Writing SMART principles when benefits are asked for.", "Giving general examples that do not match the source."]),

    Note("pre-industrial", [
        ("Pre-industrial and industrial", [
            "Pre-industrial (pre-1780): popular recreation (mob football, cock fighting) – local, simple rules, violent, occasional, rural; two-tier class system (upper class: real tennis, hunting; lower class: mob games).",
            "Industrial (1780–1900): urbanisation, factory work, lack of space and time; later the Factory Acts and Saturday half-day.",
            "<b>Rational recreation</b>: codified, regular, respectable; public schools and church promoted it; transport (railways) and communication spread it.",
            "Public schools: athleticism, muscular Christianity; old boys spread sports nationally and through the Empire.",
        ]),
        (W, [
            "Use correct periodisation and avoid claiming the upper class always had more time (agricultural calendars affected everyone).",
            "Don't confuse 19th-century spread through public schools with modern globalisation.",
        ]),
    ], keys=[("Rational recreation", "Organised, codified sport developed in the 19th century."), ("Athleticism", "Physical endeavour with moral integrity.")],
       mistakes=["Confusing globalisation with the spread of games through public schools."]),

    Note("post-war-global", [
        ("Modern sport", [
            "Post-1950: growth of elite sport, professionalisation, commercialisation, and the media; the <b>golden triangle</b> of sport, media and sponsorship.",
            "Women in sport: greater participation and coverage, though pay gaps and media bias remain.",
            "Globalisation of sport: international events, global audiences, migrating players.",
        ]),
        (W, [
            "Make direct point-by-point comparisons between eras: 'in the 1980s few elite sportswomen were sponsored, but by the 21st century sponsorship is more widespread'.",
            "Focus on elite women's sport when asked about it – not presenters or pundits.",
        ]),
    ], keys=[("Golden triangle", "Relationship between sport, media and sponsorship.")],
       mistakes=["Giving several examples of the same point.", "Describing rather than comparing eras."]),

    Note("equal-opportunities", [
        ("Sociology and participation", [
            "Terms: society, socialisation (primary, secondary), social control, social change, stratification, social action theory.",
            "Barriers for under-represented groups: women, ethnic minorities, disabled people, lower socio-economic groups – stereotyping, discrimination, cost, lack of role models, media coverage.",
            "Solutions: Sport England, This Girl Can, Activity Alliance, funding, role models, accessible facilities.",
        ]),
        (W, [
            "Link each barrier to a solution and explain how it overcomes the barrier.",
            "Use sociological terms precisely.",
        ]),
    ], keys=[("Stratification", "Division of society into layers by class or status."), ("Socialisation", "Learning the norms and values of society.")],
       mistakes=["Listing barriers without solutions."]),

    Note("ethics-violence", [
        ("Ethics and violence", [
            "<b>Amateurism</b> and the Olympic oath; <b>sportsmanship</b> (fair play) vs <b>gamesmanship</b> (bending rules); the <b>win ethic</b>.",
            "Deviance: positive (over-conformity) and negative (cheating, violence).",
            "Causes of player violence: frustration, provocation, importance of the match, crowd; and of spectator violence: alcohol, hooliganism, segregation. Solutions: policing, CCTV, all-seater stadiums, punishments.",
        ]),
        (W, [
            "Give causes and implications for players, spectators and the sport.",
        ]),
    ], keys=[("Gamesmanship", "Bending the rules to gain an advantage."), ("Positive deviance", "Over-conformity, e.g. training too hard.")],
       mistakes=["Calling gamesmanship cheating."]),

    Note("drugs", [
        ("Drugs in sport", [
            "Reasons: physiological, psychological, social (pressure to win, financial rewards).",
            "Consequences: health risks, bans, loss of reputation and sponsorship; damage to the sport's image.",
            "Solutions: WADA, testing (in and out of competition), the biological passport, whereabouts rule, education.",
            "Arguments for legalising and against.",
        ]),
        (W, [
            "Evaluate testing: strengths (deterrent) and weaknesses (cost, new drugs).",
        ]),
    ], keys=[("WADA", "World Anti-Doping Agency."), ("Biological passport", "Long-term record of an athlete's blood and urine values.")],
       mistakes=["Discussing reasons without consequences."]),

    Note("law-commercialisation", [
        ("Law and media", [
            "Uses of the law: contracts, image rights, spectator safety, negligence, assault cases.",
            "Commercialisation: sponsorship, TV rights, merchandising; benefits and drawbacks for performers, spectators and sport.",
            "Media: TV, newspapers, internet, social media; positive and negative impacts.",
        ]),
        (W, [
            "Give one point per mark; avoid giving several examples of the same point.",
        ]),
    ], keys=[("Image rights", "Rights to use a performer's image commercially.")],
       mistakes=["Repeating the same point with different examples."]),

    Note("values-technology", [
        ("Values and technology", [
            "Olympic values: excellence, friendship, respect; Olympic aims: peace, international understanding, education – don't confuse aims with values.",
            "Technology: equipment, facilities, analysis (limb kinematics, force plates, GPS), injury treatment; positive and negative impacts on fairness and access.",
        ]),
        (W, [
            "Describe technology when asked to describe; evaluate only when asked.",
            "Know what limb kinematics is (study of movement of limbs using sensors or video).",
        ]),
    ], keys=[("Limb kinematics", "Study of limb movement to analyse technique."), ("Olympic values", "Excellence, friendship, respect.")],
       mistakes=["Mixing up Olympic aims with Olympic values."]),
]
