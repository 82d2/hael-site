"""Three notes written Nov 29, 2026, for Joy's review: fasting on your
period, fasting and the pill, and fasting and cortisol. Same shape as the
other modules: each has _SOURCES, _BODY, _APPNOTE and _NOTE. Sources were
checked against PubMed, the journals and the NHS pages on Nov 29.
Run `python3 _tools/notes/newer.py` to check footnotes, lengths and dashes."""

STORE = "https://apps.apple.com/app/id6778956802"


def n(i):
    return f'<sup><a href="#s{i}">{i}</a></sup>'


# ---------------------------------------------------------------- fasting on your period
PERIOD_SOURCES = [
    # 1
    {"cite": "Tucker JAL, McCarthy SF, Bornath DPD, Khoja JS, Hazell TJ. The effect of the menstrual cycle on energy intake: a systematic review and meta-analysis. Nutrition Reviews. 2025;83(3):e866-e876.",
     "html": 'Tucker JAL, et al. <a href="https://doi.org/10.1093/nutrit/nuae093">The effect of the menstrual cycle on energy intake: a systematic review and meta-analysis</a>. <i>Nutrition Reviews</i>, 2025.'},
    # 2
    {"cite": "Ohara K, Okita Y, Kouda K, Mase T, Miyawaki C, Nakamura H. Cardiovascular response to short-term fasting in menstrual phases in young women. BMC Women's Health. 2015;15:67.",
     "html": 'Ohara K, et al. <a href="https://doi.org/10.1186/s12905-015-0224-z">Cardiovascular response to short-term fasting in menstrual phases in young women</a>. <i>BMC Women\'s Health</i>, 2015.'},
    # 3
    {"cite": "Yavangi M, Amirzargar MA, Amirzargar N, Dadashpour M. Does Ramadan fasting has any effects on menstrual cycles? Iranian Journal of Reproductive Medicine. 2013;11(2):145-150.",
     "html": 'Yavangi M, et al. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3941357/">Does Ramadan fasting has any effects on menstrual cycles?</a> <i>Iranian Journal of Reproductive Medicine</i>, 2013.'},
    # 4
    {"cite": "Gordon CM, Ackerman KE, Berga SL, et al. Functional hypothalamic amenorrhea: an Endocrine Society clinical practice guideline. Journal of Clinical Endocrinology and Metabolism. 2017;102(5):1413-1439.",
     "html": 'Gordon CM, et al. <a href="https://www.endocrine.org/guidelines-and-clinical-practice/clinical-practice-guidelines/hypothalamic-amenorrhea">Functional hypothalamic amenorrhea: an Endocrine Society clinical practice guideline</a>. <i>Journal of Clinical Endocrinology and Metabolism</i>, 2017.'},
    # 5
    {"cite": "NHS. How and when to take ibuprofen.",
     "html": 'NHS. <a href="https://www.nhs.uk/medicines/ibuprofen-for-adults/how-and-when-to-take-ibuprofen/">How and when to take ibuprofen</a>.'},
    # 6
    {"cite": "NHS. Iron deficiency anaemia.",
     "html": 'NHS. <a href="https://www.nhs.uk/conditions/iron-deficiency-anaemia/">Iron deficiency anaemia</a>.'},
]

PERIOD_BODY = f"""
            <h2>is it safe to fast on your period?</h2>
            <p>for most healthy women who already fast, yes, and nothing about the period itself makes a usual fast harmful. but no trial has tested fasting during the days of bleeding as such. what research there is looks at the cycle as a whole, so the honest answer is built from a few small studies and from what bleeding asks of the body.</p>

            <h2>are you hungrier on your period?</h2>
            <p>usually less than in the week before it. a 2025 meta-analysis of fifteen studies found women ate about 168 calories a day more in the luteal phase, the two weeks after ovulation, than in the half of the cycle that begins with the period.{n(1)} the studies were small and measured intake in different ways, so it's a tendency, not a rule. many women find a fast easier in the days of the period and its first week after than in the days just before it.</p>

            <h2>does fasting change your period?</h2>
            <p>a daily fast of twelve to sixteen hours, with enough to eat in the window, isn't known to. in one small study, seven women fasted for twelve hours in each half of the cycle, and their heart rate and stress measures settled, if anything, during the fast.{n(2)}</p>
            <p>longer and stricter fasting is different. in a study of eighty students, irregular periods were more common during Ramadan, which is a month of fasting from dawn to sunset without food or water, especially in those who fasted for more than fifteen days.{n(3)} and eating too little overall, over weeks, can stop periods altogether. the Endocrine Society names low energy availability as a cause of missed periods, and the answer to it is eating enough, not fasting differently.{n(4)}</p>

            <h2>what about cramps and painkillers?</h2>
            <p>this is the most practical reason to shorten a fast on the first days of a period. ibuprofen, the usual choice for period pain, is best taken with a meal, a snack or a glass of milk, because it can upset an empty stomach.{n(5)} if you need it, end the fast or take it with food in your window, rather than on an empty stomach in the middle of a fast.</p>

            <h2>what about heavy periods?</h2>
            <p>heavy periods are one of the most common causes of iron deficiency anaemia, and its first signs are tiredness, breathlessness, a racing heart and feeling faint.{n(6)} fasting doesn't cause anaemia, but it can make lightheadedness on a heavy day worse. if you feel faint, dizzy or unusually breathless while fasting, eat, sit down, and if it keeps happening, ask a doctor to check your iron.</p>

            <h2>how to fast on your period</h2>
            <ul>
                <li>keep to the length you're used to, or shorten it. the period isn't the time to try a longer fast for the first time.</li>
                <li>drink water through the fast. bleeding and heat pads both take fluid.</li>
                <li>if you need ibuprofen, take it with food, inside your eating window.</li>
                <li>eat iron-rich food in your window on heavy days: meat, fish, beans, lentils, leafy greens.</li>
                <li>take a day off fasting when it helps. a rest day isn't a broken streak.</li>
            </ul>
            <p>don't fast through your period if you've had an eating disorder, are pregnant or trying to conceive, have missed periods for three months or more, or have heavy bleeding with dizziness. see a doctor for bleeding that soaks a pad or tampon every hour or two, or periods that last more than seven days.</p>

            <div class="aside">
                <p>hæl suggests a shorter range of hours in the days of the period than after it, and keeps the choice yours. a day of rest is part of the practice, never a gap in it. <a href="/cycle-syncing-fasting/">how hæl reads the cycle</a>.</p>
                <a class="download" href="{STORE}">hæl on the App Store</a>
            </div>
"""

PERIOD_APPNOTE = ("article-period", "hæl, a fasting timer for iPhone, suggests shorter fasts in the days of the period and keeps a day of rest as rest.")

PERIOD_NOTE = dict(
    slug="fasting-on-your-period",
    title="Can You Fast on Your Period? What the Research Says | hæl",
    description="can you do intermittent fasting on your period? what research shows about hunger, cramps, painkillers, heavy bleeding and iron, and when to rest.",
    kicker="the days of the period",
    h1="can you fast on your period?",
    headline="Can you fast on your period? What the research says",
    short="for most healthy women who already fast, yes. no trial has tested fasting during the period itself, but hunger tends to be lower then than in the week before it. the practical limits are painkillers, which are best taken with food, and heavy bleeding, which can leave you lightheaded. shorten the fast or rest when you need to.",
)

# ---------------------------------------------------------------- fasting and the pill
PILL_SOURCES = [
    # 1
    {"cite": "NHS. Combined pill.",
     "html": 'NHS. <a href="https://www.nhs.uk/contraception/methods-of-contraception/combined-pill/">Combined pill</a>.'},
    # 2
    {"cite": "NHS. The progestogen-only pill.",
     "html": 'NHS. <a href="https://www.nhs.uk/conditions/contraception/the-pill-progestogen-only/">The progestogen-only pill</a>.'},
    # 3
    {"cite": "NHS. What if I'm on the pill and I'm sick or have diarrhoea?",
     "html": 'NHS. <a href="https://www.nhs.uk/conditions/contraception/pill-sick-vomit-diarrhoea/">What if I\'m on the pill and I\'m sick or have diarrhoea?</a>'},
    # 4
    {"cite": "NHS. What to do if you're sick or have diarrhoea when taking the progestogen-only pill.",
     "html": 'NHS. <a href="https://www.nhs.uk/contraception/methods-of-contraception/progestogen-only-pill/sickness-or-diarrhoea/">What to do if you\'re sick or have diarrhoea when taking the progestogen-only pill</a>.'},
    # 5
    {"cite": "Cienfuegos S, Corapi S, Gabel K, et al. Effect of intermittent fasting on reproductive hormone levels in females and males: a review of human trials. Nutrients. 2022;14(11):2343.",
     "html": 'Cienfuegos S, et al. <a href="https://doi.org/10.3390/nu14112343">Effect of intermittent fasting on reproductive hormone levels in females and males: a review of human trials</a>. <i>Nutrients</i>, 2022.'},
]

PILL_BODY = f"""
            <h2>does intermittent fasting affect the pill?</h2>
            <p>no study has found that daily fasting makes the pill less effective, and there's no known reason it would. what protects you is taking the pill on time, every day, and keeping it down. both still apply when you fast, and that is where the practical questions are.{n(1)}</p>

            <h2>can you take the pill while fasting?</h2>
            <p>yes. most contraceptive pills don't need to be taken with food; check the leaflet in your pack to be sure. a sip of water doesn't break a fast, so take the pill at your usual time, inside the fast or out of it. what matters is the clock, not the meal.</p>
            <p>the window is tighter for some pills than others. a traditional progestogen-only pill is late after three hours, and a desogestrel pill after twelve.{n(2)} if your fasting schedule moves your day around, set the pill's time by the clock, not by your first meal.</p>

            <h2>what if fasting makes you feel sick?</h2>
            <p>a long fast can bring on nausea, and being sick is what can stop the pill working. if you're sick within three hours of a combined pill, take another straight away. within two hours of a traditional progestogen-only pill, or three to four hours of a desogestrel or drospirenone pill, the NHS advises taking another and checking whether you need extra protection.{n(3)}{n(4)} vomiting or diarrhoea lasting more than a day counts as missed pills.{n(3)} if fasting makes you sick, it's a reason to shorten the fast, not to push on.</p>

            <h2>does fasting by the cycle work on the pill?</h2>
            <p>not in the same way. the combined pill stops ovulation, so there's no follicular or luteal phase for the hours to follow, and the bleed in the pill-free week is a withdrawal bleed, not a period.{n(1)} the hormone shifts that cycle-based fasting is built around aren't there. some progestogen-only pills stop ovulation too; others don't. if you're on hormonal contraception, fasting by a steady schedule makes more sense than fasting by phase.</p>

            <h2>does fasting change your hormones on the pill?</h2>
            <p>the trials of daily fasting in women have mostly not found harmful changes in reproductive hormones, but they are small and few, and most didn't separate women on the pill from women with natural cycles.{n(5)} there's no evidence either way that fasting changes how the pill works on your body.</p>

            <h2>what to keep in mind</h2>
            <ul>
                <li>take the pill at the same time every day, with water, whether you're fasting or not.</li>
                <li>if a fast makes you sick, follow the missed-pill rules on your pack and use condoms until you're covered again.</li>
                <li>on the combined pill, follow a steady schedule rather than the phases of a cycle you don't have.</li>
                <li>if your bleeding pattern changes in a way you didn't expect, or a bleed stops altogether, ask a doctor or a pharmacist.</li>
            </ul>

            <div class="aside">
                <p>on hormonal contraception, cycle tracking in hæl can be turned off in settings. the ring keeps the hours alone, and the body ledger compares each morning with the same time last month. <a href="/cycle-syncing-fasting/">how hæl reads the cycle</a>.</p>
                <a class="download" href="{STORE}">hæl on the App Store</a>
            </div>
"""

PILL_APPNOTE = ("article-pill", "hæl, a fasting timer for iPhone, works with a cycle or without one: on the pill, cycle tracking turns off and the ring keeps the hours alone.")

PILL_NOTE = dict(
    slug="intermittent-fasting-birth-control",
    title="Intermittent Fasting and Birth Control: The Pill and Fasting | hæl",
    description="does intermittent fasting affect the pill? taking it while fasting, being sick on a fast, and why cycle syncing works differently on hormonal birth control.",
    kicker="the pill",
    h1="intermittent fasting and birth control",
    headline="Intermittent fasting and birth control: what to know about the pill",
    short="fasting isn't known to make the pill less effective. take it at the same time every day with water, fasting or not. the real risk is being sick on a long fast, which can stop the pill being absorbed, and the combined pill stops ovulation, so fasting by the phases of the cycle doesn't apply to it.",
)

# ---------------------------------------------------------------- fasting and cortisol
CORT_SOURCES = [
    # 1
    {"cite": "Chawla S, Beretoulis S, Deere A, Radenkovic D. The window matters: a systematic review of time restricted eating strategies in relation to cortisol and melatonin secretion. Nutrients. 2021;13(8):2525.",
     "html": 'Chawla S, et al. <a href="https://doi.org/10.3390/nu13082525">The window matters: a systematic review of time restricted eating strategies in relation to cortisol and melatonin secretion</a>. <i>Nutrients</i>, 2021.'},
    # 2
    {"cite": "Ohara K, Okita Y, Kouda K, Mase T, Miyawaki C, Nakamura H. Cardiovascular response to short-term fasting in menstrual phases in young women. BMC Women's Health. 2015;15:67.",
     "html": 'Ohara K, et al. <a href="https://doi.org/10.1186/s12905-015-0224-z">Cardiovascular response to short-term fasting in menstrual phases in young women</a>. <i>BMC Women\'s Health</i>, 2015.'},
    # 3
    {"cite": "Mazurak N, Günther A, Grau FS, et al. Effects of a 48-h fast on heart rate variability and cortisol levels in healthy female subjects. European Journal of Clinical Nutrition. 2013;67(4):401-406.",
     "html": 'Mazurak N, et al. <a href="https://doi.org/10.1038/ejcn.2013.32">Effects of a 48-h fast on heart rate variability and cortisol levels in healthy female subjects</a>. <i>European Journal of Clinical Nutrition</i>, 2013.'},
    # 4
    {"cite": "Hamidovic A, Karapetyan K, Serdarevic F, Choi SH, Eisenlohr-Moul T, Pinna G. Higher circulating cortisol in the follicular vs. luteal phase of the menstrual cycle: a meta-analysis. Frontiers in Endocrinology. 2020;11:311.",
     "html": 'Hamidovic A, et al. <a href="https://doi.org/10.3389/fendo.2020.00311">Higher circulating cortisol in the follicular vs. luteal phase of the menstrual cycle: a meta-analysis</a>. <i>Frontiers in Endocrinology</i>, 2020.'},
    # 5
    {"cite": "Endocrine Society. Adrenal fatigue.",
     "html": 'Endocrine Society. <a href="https://www.endocrine.org/patient-engagement/endocrine-library/adrenal-fatigue">Adrenal fatigue</a>.'},
    # 6
    {"cite": "Gordon CM, Ackerman KE, Berga SL, et al. Functional hypothalamic amenorrhea: an Endocrine Society clinical practice guideline. Journal of Clinical Endocrinology and Metabolism. 2017;102(5):1413-1439.",
     "html": 'Gordon CM, et al. <a href="https://www.endocrine.org/guidelines-and-clinical-practice/clinical-practice-guidelines/hypothalamic-amenorrhea">Functional hypothalamic amenorrhea: an Endocrine Society clinical practice guideline</a>. <i>Journal of Clinical Endocrinology and Metabolism</i>, 2017.'},
]

CORT_BODY = f"""
            <h2>does intermittent fasting raise cortisol in women?</h2>
            <p>the research doesn't show that daily fasting does. cortisol is the body's main stress hormone, and it also wakes you: it peaks in the hour after waking and falls through the day. a 2021 review of fourteen studies of time-restricted eating found mixed effects on cortisol, depending mostly on which meal was skipped, and no consistent rise.{n(1)} the studies were small and short, and few were in women only, so "it doesn't raise cortisol" is a fair reading, not a proven one.</p>

            <h2>what did studies in women find?</h2>
            <p>the few there are point in different directions, by the length of the fast. in a small study of seven young women, a twelve-hour fast lowered salivary cortisol in the luteal phase and settled heart rate in both halves of the cycle.{n(2)} in sixteen women who fasted for forty-eight hours under supervision, the daily cortisol curve shifted and heart rate variability fell in a way that looks like stress.{n(3)} a daily window and a two-day fast are not the same thing to the body.</p>

            <h2>does cortisol change across the cycle?</h2>
            <p>a little. a 2020 meta-analysis found cortisol slightly higher in the follicular phase than in the luteal phase, a small effect.{n(4)} it's too small to plan fasts around, and it isn't a reason to avoid fasting in either half of the cycle.</p>

            <h2>is "adrenal fatigue" from fasting real?</h2>
            <p>no. the Endocrine Society says there's no scientific proof that adrenal fatigue is a real medical condition, and no test that can detect it.{n(5)} tiredness, poor sleep and low mood are real, and worth taking to a doctor, but they're not evidence that fasting has worn out your adrenal glands. a different, real condition, adrenal insufficiency, is diagnosed with blood tests.</p>

            <h2>when is fasting a stress on the body?</h2>
            <p>when it adds up to eating too little. undereating over weeks, often with hard training, poor sleep or other stress, can stop periods altogether; the Endocrine Society calls this functional hypothalamic amenorrhea, and the answer is to eat more.{n(6)} long fasts, of two days or more, are a stress in their own right.{n(3)}</p>

            <h2>signs to ease off</h2>
            <ul>
                <li>periods becoming irregular, lighter or stopping.</li>
                <li>sleep getting worse, or waking in the night hungry or wired.</li>
                <li>feeling cold, low, or unusually tired through the day.</li>
                <li>training feeling much harder than usual.</li>
            </ul>
            <p>any of these is a reason to shorten the fast, eat more in the window, or take rest days, and to see a doctor if periods stop for three months or more.</p>

            <div class="aside">
                <p>hæl keeps fasts to the hours you choose, says plainly that fasts over forty-eight hours should be medically supervised, and treats a day of rest as part of the practice. <a href="/intermittent-fasting-for-beginners/">intermittent fasting for beginners</a>.</p>
                <a class="download" href="{STORE}">hæl on the App Store</a>
            </div>
"""

CORT_APPNOTE = ("article-cortisol", "hæl, a fasting timer for iPhone, keeps fasts to the hours you choose and counts a day of rest as part of the practice.")

CORT_NOTE = dict(
    slug="intermittent-fasting-cortisol-women",
    title="Does Intermittent Fasting Raise Cortisol in Women? | hæl",
    description="does intermittent fasting raise cortisol in women? what studies of daily windows and longer fasts found, the cycle, adrenal fatigue, and signs to ease off.",
    kicker="the research",
    h1="intermittent fasting and cortisol in women",
    headline="Does intermittent fasting raise cortisol in women? What studies show",
    short="studies of daily fasting windows haven't found a consistent rise in cortisol, the body's stress hormone, though they are small and few in women. a two-day fast does act as a stress. adrenal fatigue isn't a recognised condition. the real risk is eating too little overall, which can stop periods.",
)

NOTES = [(PERIOD_NOTE, PERIOD_BODY, PERIOD_SOURCES, PERIOD_APPNOTE),
         (PILL_NOTE, PILL_BODY, PILL_SOURCES, PILL_APPNOTE),
         (CORT_NOTE, CORT_BODY, CORT_SOURCES, CORT_APPNOTE)]

if __name__ == "__main__":
    import re
    for note, body, sources, _ in NOTES:
        assert len(note["description"]) < 160, (note["slug"], len(note["description"]))
        used = sorted({int(m) for m in re.findall(r'href="#s(\d+)"', body)})
        assert used == list(range(1, len(sources) + 1)), (note["slug"], used)
        for bad in ("—", "–", "!"):
            assert bad not in body + note["short"] + note["description"], (note["slug"], bad)
        print("ok:", note["slug"], len(sources), "sources, description", len(note["description"]), "chars,",
              len(re.sub(r"<[^>]+>", " ", body).split()), "words")
