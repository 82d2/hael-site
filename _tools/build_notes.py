"""Builds the notes from the text below into their own folders: the sourced
notes (the water, the cycle, fasting for beginners) and the guides to the app.
Shared page: the home page's book styling, a running head back home, the
question as the title, the short answer first, sources and a not-medical-
advice line at the foot. Run: python3 _tools/build_notes.py"""
import json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import shell
from notes import pmdd, pcos, endometriosis, menopause, moon, research_gap, pregnancy, newer

ROOT = pathlib.Path(__file__).resolve().parent.parent
STORE = "https://apps.apple.com/app/id6778956802"
BYLINE = "the maker of hæl"
PUBLISHED = "2026-10-12"
PUBLISHED_TEXT = "october 12, 2026"

# the quiet App Store note after each short answer: one true sentence about hæl, and the badge
APPNOTES = {'weight-gain-before-period': ('article-water', 'hæl, a fasting timer for iPhone, reads each morning against the water your body usually carries on those days, never against yesterday.'), 'intermittent-fasting-menstrual-cycle': ('article-cycle', 'hæl, a fasting timer for iPhone, suggests hours for each phase of the cycle, and keeps them a suggestion, never a rule.'), 'intermittent-fasting-for-beginners': ('article-beginners', 'hæl, a fasting timer for iPhone, sets the hours on a dial and writes a new page for each stretch of the fast, with no badges and no coaching.'), 'how-to-use-hael': ('guide-use', 'hæl is a fasting timer for iPhone, iPad and Apple Watch.'), 'cycle-syncing-fasting': ('guide-cycle', 'hæl, a fasting timer for iPhone, reads the phase from Apple Health or your last period and suggests the hours for it.')}
# hæl isn't for these times, so this page asks for nothing: no badge, no
# offer, and no App Store banner
NO_ASK = {'intermittent-fasting-pregnancy-breastfeeding'}
def APPNOTE(slug):
    ct, text = APPNOTES[slug]
    if slug in NO_ASK:
        return (f'<aside class="appnote" aria-label="hæl"><img class="ai" src="/images/app/icon-day.png" width="56" height="56" alt="">\n'
                f'<div><p>{text}</p></div></aside>')
    store = f"https://apps.apple.com/app/apple-store/id6778956802?pt=129001731&amp;ct={ct}&amp;mt=8"
    return (f'<aside class="appnote" aria-label="hæl"><img class="ai" src="/images/app/icon-day.png" width="56" height="56" alt="">\n'
            f'<div><p>{text} the timer is free for good. the hours by phase and monday’s letter are in the full witness: <a href="/fourteen-days/">fourteen days free</a>, then by the year until cancelled.</p>\n<a class="ab" href="{store}"><img src="/images/app-store-badge.svg" width="120" height="40" alt="Download hæl on the App Store"></a></div></aside>')


import html as _html, re as _re

def _plain(fragment):
    """Text of an HTML fragment: footnote marks and tags out, entities read."""
    fragment = _re.sub(r"<sup>.*?</sup>", "", fragment, flags=_re.S)
    return _html.unescape(_re.sub(r"<[^>]+>", "", fragment)).strip()

def questions(body):
    """The page's own questions and the paragraph that answers each: every
    h2 that ends in a question mark, with the first paragraph after it."""
    out = []
    for q, a in _re.findall(r"<h2>([^<]*\?)</h2>\s*<p>(.*?)</p>", body, flags=_re.S):
        q, a = _plain(q), _plain(a)
        if q and a:
            out.append((q[0].upper() + q[1:], a))
    return out

# The notes, in the order and the groups the hub shows them (/notes/).
GROUPS = [
    ("beginning", "fasting, and hæl, from the first day", ["intermittent-fasting-for-beginners", "how-to-use-hael", "cycle-syncing-fasting"]),
    ("the cycle", "what the cycle does to hunger, weight and the hours", ["intermittent-fasting-menstrual-cycle", "fasting-on-your-period", "weight-gain-before-period", "intermittent-fasting-birth-control", "menstrual-cycle-moon"]),
    ("conditions and life stages", "what research says for each, and what it doesn't", ["pmdd-intermittent-fasting", "pcos-intermittent-fasting", "endometriosis-intermittent-fasting", "intermittent-fasting-pregnancy-breastfeeding", "intermittent-fasting-menopause"]),
    ("the research", "how much fasting research has studied women, and what it found", ["intermittent-fasting-women-research", "intermittent-fasting-cortisol-women"]),
]
GROUP_OF = {slug: name for name, _, slugs in GROUPS for slug in slugs}

def page(slug, title, description, kicker, h1, short, body, sources, headline, published=PUBLISHED, published_text=PUBLISHED_TEXT, guide=False, og_image=None, modified=None):
    url = f"https://hael.app/{slug}/"
    ld = {
        "@type": "Article",
        "@id": url + "#article",
        "headline": headline,
        "description": description,
        "url": url,
        "mainEntityOfPage": url,
        "datePublished": published,
        "dateModified": modified or published,
        "inLanguage": "en",
        "author": {"@type": "Organization", "@id": "https://hael.app/#org", "name": "KI-GEN Studios LLC"},
        "publisher": {"@type": "Organization", "@id": "https://hael.app/#org", "name": "KI-GEN Studios LLC",
                      "logo": "https://hael.app/icon-192x192.png"},
        "image": "https://hael.app" + (og_image or "/og-image.png"),
    }
    if sources:
        ld["citation"] = [s["cite"] for s in sources]
    group = GROUP_OF.get(slug)
    ld["isPartOf"] = {"@type": "WebSite", "@id": "https://hael.app/#website"}
    graph = [ld, {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "hæl", "item": "https://hael.app/"},
        {"@type": "ListItem", "position": 2, "name": "the notes", "item": "https://hael.app/notes/"},
        {"@type": "ListItem", "position": 3, "name": headline, "item": url}]}]
    faq = questions(body)
    if faq:
        graph.append({"@type": "FAQPage", "@id": url + "#questions", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    ld = {"@context": "https://schema.org", "@graph": graph}
    src = "\n".join(f'    <li id="s{i}">{s["html"]}</li>' for i, s in enumerate(sources, 1))
    # The App Store box inside the text becomes the closing line, with Apple's badge.
    body = body.replace('<div class="aside">', '<div class="closing">').replace(
        f'<a class="download" href="{STORE}">hæl on the App Store</a>', '' if slug in NO_ASK else shell.BADGE)
    same = [o for o in NOTES if o["slug"] != slug and GROUP_OF.get(o["slug"]) == GROUP_OF.get(slug)][:3]
    others = [(f"/{o['slug']}/", o["h1"] + " →") for o in same] + [("/notes/", "all the notes →")]
    sources_html = (f"""<section class="sources" aria-labelledby="sources">
  <h2 id="sources">sources</h2>
  <ol>
{src}
  </ol>
</section>""" if sources else "")
    note = ("hæl observes; it does not diagnose or treat anything, and nothing here is medical advice. if something about your body worries you, see a doctor."
            if guide else
            "this page explains what research says; it is not medical advice, and hæl does not diagnose or treat anything. if something about your body worries you, see a doctor.")
    extra = f"""
<meta property="article:published_time" content="{published}">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=4)}
</script>"""
    article = f"""{shell.title_block(kicker, h1, f"by {BYLINE} · {published_text}")}
<article class="text">
<div class="short"><span>the short answer</span><p>{short}</p></div>
{APPNOTE(slug)}
{body}
{sources_html}
<p class="note">{note}</p>
</article>
{shell.more(others + [("/", "← hæl, the fasting timer")])}"""
    return shell.page(
        head_html=shell.head(title=title, description=description, path=f"/{slug}/",
                             og_type="article", og_title=headline, extra=extra, banner=slug not in NO_ASK,
                             **({"og_image": og_image, "og_image_alt": f"{h1}. what the research shows, from hæl."} if og_image else {})),
        body=article, current=f"/{slug}/")

def n(i):
    return f'<sup><a href="#s{i}">{i}</a></sup>'

# ---------------------------------------------------------------- the water
WEIGHT_SOURCES = [
    {"cite": "Kanellakis S, et al. Changes in body weight and body composition during the menstrual cycle. American Journal of Human Biology. 2023;35(11):e23951.",
     "html": 'Kanellakis S, et al. <a href="https://doi.org/10.1002/ajhb.23951">Changes in body weight and body composition during the menstrual cycle</a>. <i>American Journal of Human Biology</i>, 2023.'},
    {"cite": "White CP, Hitchcock CL, Vigna YM, Prior JC. Fluid retention over the menstrual cycle: 1-year data from the Prospective Ovulation Cohort. Obstetrics and Gynecology International. 2011;2011:138451.",
     "html": 'White CP, Hitchcock CL, Vigna YM, Prior JC. <a href="https://doi.org/10.1155/2011/138451">Fluid retention over the menstrual cycle: 1-year data from the Prospective Ovulation Cohort</a>. <i>Obstetrics and Gynecology International</i>, 2011.'},
    {"cite": "Benton MJ, Hutchins AM, Dawes JJ. Effect of menstrual cycle on resting metabolism: a systematic review and meta-analysis. PLoS ONE. 2020;15(7):e0236025.",
     "html": 'Benton MJ, Hutchins AM, Dawes JJ. <a href="https://doi.org/10.1371/journal.pone.0236025">Effect of menstrual cycle on resting metabolism: a systematic review and meta-analysis</a>. <i>PLoS ONE</i>, 2020.'},
    {"cite": "Cleveland Clinic. Do you gain weight when on your period?",
     "html": 'Cleveland Clinic. <a href="https://health.clevelandclinic.org/do-you-gain-weight-when-on-your-period">Do you gain weight when on your period?</a>'},
]

WEIGHT_BODY = f"""
            <h2>how much weight do you gain before your period?</h2>
            <p>less than it feels like, on average. a 2023 study that weighed women through a cycle found them about 0.45 kg (one pound) heavier during their period than at a point earlier in the cycle, and the whole difference was water held outside the cells. fat and muscle didn't change.{n(1)}</p>
            <p>an average hides a lot. some women see almost nothing on the scale; others see a few pounds that come and go on the same days every month. your own pattern says more than any study can, which is why it's worth watching across two or three cycles before reading anything into a single morning.</p>

            <h2>why does it happen?</h2>
            <p>the main explanation is water. estrogen and progesterone both affect how the kidneys hold on to salt, and where salt stays, water stays with it. as the hormones shift late in the cycle, many women carry extra fluid, which shows up as bloating, tender breasts, puffy fingers, and a higher number on the scale.{n(4)}</p>
            <p>appetite plays a part too. resting metabolism may run slightly higher in the luteal phase, the two weeks after ovulation, though the effect is small and newer studies find it smaller still.{n(3)} many women notice more hunger in those days, and a fuller gut also weighs something.</p>

            <h2>when does it peak, and when does it go?</h2>
            <p>later than most people think. a year-long study of 62 women and 765 cycles found that fluid retention climbed through the second half of the cycle and peaked on the first day of the period, not in the days before it. it was lowest in the middle of the follicular phase, roughly a week after the period ends.{n(2)}</p>
            <p>so the number often keeps rising for a day or two after bleeding starts, and settles over the following week. if you weigh yourself on day one of your period, you are likely weighing yourself at the wettest point of the month.</p>

            <h2>is it fat?</h2>
            <p>no. putting on a pound of fat takes days of eating well beyond what the body uses. a pound that appears over three days and leaves over five is water. in the 2023 study, body fat stayed flat across the cycle while the water came and went.{n(1)}</p>

            <h2>what about birth control, or no period?</h2>
            <p>hormonal birth control that stops ovulation flattens the natural rise and fall of estrogen and progesterone, so the pattern may be smaller, different, or tied to the pill-free week instead. not every study finds a cycle effect even in women with natural cycles. if you don't have a cycle, or it isn't regular, comparing a morning with the same point last month is fairer than comparing it with yesterday.</p>

            <h2>how to read the scale across a cycle</h2>
            <ul>
                <li>weigh at the same time, ideally in the morning before eating, so the only thing changing is you.</li>
                <li>compare a morning with the same day of your last cycle, not with yesterday. day 24 against day 24 tells you something; day 24 against day 10 mostly tells you about water.</li>
                <li>look at the trend over weeks. a single morning is noise.</li>
                <li>expect the highest number around the first day of your period and the lowest about a week after it ends.</li>
            </ul>
            <p>swelling that comes on suddenly, swelling in only one leg, or swelling with breathlessness or chest pain is not cycle water. see a doctor, urgently for the last two.</p>

            <div class="aside">
                <p>this is what the body ledger in hæl is built on. it learns where your body carries water across the cycle and reads each morning against that, with last cycle beside it for comparison. it doesn't call a luteal morning a setback, because it isn't one.</p>
                <a class="download" href="{STORE}">hæl on the App Store</a>
            </div>
"""

# ---------------------------------------------------------------- the cycle
FAST_SOURCES = [
    {"cite": "Cienfuegos S, Corapi S, Gabel K, et al. Effect of intermittent fasting on reproductive hormone levels in females and males: a review of human trials. Nutrients. 2022;14(11):2343.",
     "html": 'Cienfuegos S, et al. <a href="https://doi.org/10.3390/nu14112343">Effect of intermittent fasting on reproductive hormone levels in females and males: a review of human trials</a>. <i>Nutrients</i>, 2022.'},
    {"cite": "Kalam F, Akasheh RT, Cienfuegos S, et al. Effect of time-restricted eating on sex hormone levels in premenopausal and postmenopausal females. Obesity. 2023;31(Suppl 1):57-62.",
     "html": 'Kalam F, et al. <a href="https://pubmed.ncbi.nlm.nih.gov/?term=Kalam+time-restricted+eating+sex+hormone+premenopausal+postmenopausal">Effect of time-restricted eating on sex hormone levels in premenopausal and postmenopausal females</a>. <i>Obesity</i>, 2023.'},
    {"cite": "Gordon CM, Ackerman KE, Berga SL, et al. Functional hypothalamic amenorrhea: an Endocrine Society clinical practice guideline. Journal of Clinical Endocrinology and Metabolism. 2017;102(5):1413-1439.",
     "html": 'Gordon CM, et al. <a href="https://www.endocrine.org/guidelines-and-clinical-practice/clinical-practice-guidelines/hypothalamic-amenorrhea">Functional hypothalamic amenorrhea: an Endocrine Society clinical practice guideline</a>. <i>Journal of Clinical Endocrinology and Metabolism</i>, 2017.'},
    {"cite": "Benton MJ, Hutchins AM, Dawes JJ. Effect of menstrual cycle on resting metabolism: a systematic review and meta-analysis. PLoS ONE. 2020;15(7):e0236025.",
     "html": 'Benton MJ, Hutchins AM, Dawes JJ. <a href="https://doi.org/10.1371/journal.pone.0236025">Effect of menstrual cycle on resting metabolism: a systematic review and meta-analysis</a>. <i>PLoS ONE</i>, 2020.'},
]

FAST_BODY = f"""
            <h2>does intermittent fasting affect your period?</h2>
            <p>in the trials so far, mostly not in the ways people fear. a 2022 review of human studies found that fasting didn't clearly change estrogen or the pituitary hormones that drive ovulation. androgens such as testosterone fell in premenopausal women with obesity, which may help in polycystic ovary syndrome.{n(1)} in an eight-week trial of eating within four to six hours a day, most sex hormones held steady; DHEA, an adrenal hormone, fell by about a seventh and stayed within the normal range.{n(2)}</p>
            <p>the honest caveat is how thin this is. the trials are small, short, and mostly in women with obesity. almost none followed lean women with regular cycles through several months, and none tested fasting timed to the phases of the cycle.</p>

            <h2>can fasting stop your period?</h2>
            <p>yes, if it adds up to too little food. the body treats a long shortfall of energy, especially with heavy exercise, stress, or weight loss, as a reason to pause ovulation. doctors call this functional hypothalamic amenorrhea.{n(3)} the risk comes from eating too little overall, not from the clock: a fast followed by enough food is a different thing from a fast that becomes a way of eating less and less.</p>
            <p>a missed period, cycles getting much longer, or bleeding stopping for three months or more is a reason to stop fasting and see a doctor. so is a fast that starts to feel like something you can't stop.</p>

            <h2>can you fast during your period?</h2>
            <p>there's no evidence that a fast is harmful during a period for a healthy woman. what changes is how it feels. cramps, low energy, and poor sleep make any fast harder, and a heavy period is a good reason to eat enough iron. a shorter fast, or none, on the first heavy days is a reasonable choice; so is your usual one, if it feels fine.</p>

            <h2>should you fast less in the luteal phase?</h2>
            <p>this is the core of "cycle syncing", and no trial has tested it. what is known: resting metabolism may rise a little after ovulation, though newer studies find the effect small,{n(4)} and many women feel hungrier and less patient in the week before a period. a long fast in those days is likely to feel harder.</p>
            <p>so shortening a fast in the late luteal phase is a sensible way to keep the practice easy to live with. it isn't a medical rule, and anyone selling it as one, in either direction, is overstating the evidence.</p>

            <h2>what is cycle syncing, for fasting?</h2>
            <p>it means matching the length of a fast to the phase of the cycle: longer in the follicular phase, between the period and ovulation, when many women find fasting easier; shorter in the days before a period. it is a practical idea built on how the cycle feels, not on proven hormonal effects. treat it as a way to listen, not a prescription.</p>

            <h2>is intermittent fasting safe for women?</h2>
            <p>for most healthy adult women, shorter daily fasts such as 12 to 16 hours appear to be well tolerated in studies so far. some women should not fast without a doctor's advice:</p>
            <ul>
                <li>during pregnancy or breastfeeding, or while trying to conceive</li>
                <li>with a current or past eating disorder</li>
                <li>with diabetes, or on medicines that lower blood sugar</li>
                <li>under 18</li>
                <li>with a missed or irregular period that hasn't been looked into</li>
            </ul>

            <h2>does any of this apply on birth control?</h2>
            <p>hormonal birth control that stops ovulation also flattens the phases, so there is no luteal phase to time a fast around. fasting by the hours alone, and by how you feel, makes more sense than following a cycle chart.</p>

            <div class="aside">
                <p>hæl takes this approach. connect Apple Health or enter your last period, and it suggests the hours of a fast for the phase you are in, shorter late in the cycle, longer after it. it suggests; it doesn't insist, and if a cycle doesn't apply to you, it keeps the hours alone. it also stops at forty-eight hours to say a longer fast needs a doctor.</p>
                <a class="download" href="{STORE}">hæl on the App Store</a>
            </div>
"""


# ---------------------------------------------------------------- fasting for beginners (2026-11-02)
BEGIN_SOURCES = [
    {"cite": "de Cabo R, Mattson MP. Effects of intermittent fasting on health, aging, and disease. New England Journal of Medicine. 2019;381(26):2541-2551.",
     "html": 'de Cabo R, Mattson MP. <a href="https://doi.org/10.1056/NEJMra1905136">Effects of intermittent fasting on health, aging, and disease</a>. <i>New England Journal of Medicine</i>, 2019.'},
    {"cite": "Lowe DA, et al. Effects of time-restricted eating on weight loss and other metabolic parameters in women and men with overweight and obesity: the TREAT randomized clinical trial. JAMA Internal Medicine. 2020;180(11):1491-1499.",
     "html": 'Lowe DA, et al. <a href="https://doi.org/10.1001/jamainternmed.2020.4153">Effects of time-restricted eating on weight loss and other metabolic parameters in women and men with overweight and obesity: the TREAT randomized clinical trial</a>. <i>JAMA Internal Medicine</i>, 2020.'},
    {"cite": "Liu D, et al. Calorie restriction with or without time-restricted eating in weight loss. New England Journal of Medicine. 2022;386(16):1495-1504.",
     "html": 'Liu D, et al. <a href="https://doi.org/10.1056/NEJMoa2114833">Calorie restriction with or without time-restricted eating in weight loss</a>. <i>New England Journal of Medicine</i>, 2022.'},
    {"cite": "Cienfuegos S, et al. Effects of 4- and 6-h time-restricted feeding on weight and cardiometabolic health: a randomized controlled trial in adults with obesity. Cell Metabolism. 2020;32(3):366-378.e3.",
     "html": 'Cienfuegos S, et al. <a href="https://doi.org/10.1016/j.cmet.2020.06.018">Effects of 4- and 6-h time-restricted feeding on weight and cardiometabolic health: a randomized controlled trial in adults with obesity</a>. <i>Cell Metabolism</i>, 2020.'},
]

BEGIN_BODY = f"""
            <h2>what is intermittent fasting?</h2>
            <p>intermittent fasting means eating within a window of the day and not eating for the rest of it. the food itself doesn't have to change. the common forms are named by their hours: 12:12 is twelve hours without food and twelve with it, 14:10 and 16:8 narrow the window, and 18:6 narrows it again. 5:2 is a different idea: two days a week of very little food, five of ordinary eating.</p>
            <p>part of the interest is what happens as a fast goes on. once the sugar stored in the liver runs low, the body turns more to fat and makes ketones from it, a change researchers call the metabolic switch. it usually comes somewhere between twelve and thirty-six hours, depending on how much the liver had stored.{n(1)} that is one reason two fasts of the same length can feel so different.</p>

            <h2>what is 16:8?</h2>
            <p>sixteen hours without food and an eight-hour window to eat, every day or most days. a common version is to finish dinner by 8 pm and eat again at noon, so the night does most of the work. it is the schedule studied most, and the one most people mean when they say intermittent fasting.</p>

            <h2>does intermittent fasting work for weight loss?</h2>
            <p>it helps when it makes eating a little less easier; the timing alone does little. in a twelve-week trial of 116 adults, those eating within eight hours lost about 0.9 kg and those eating three meals across the day about 0.7 kg, a difference too small to count.{n(2)} in a year-long trial, two groups ate the same calories, one of them within an eight-hour window. the window group lost 8.0 kg and the other 6.3 kg, and again the difference wasn't significant.{n(3)}</p>
            <p>shorter windows change more, mostly by changing how much people eat. adults who ate within four or six hours for eight weeks ate about 550 fewer calories a day without counting, and lost about 3% of their weight.{n(4)} most of these trials were in adults with obesity, so results may differ for others. the honest summary: a window is a structure, and a structure can make an ordinary goal easier to keep. it isn't a metabolic shortcut.</p>

            <h2>how to start intermittent fasting</h2>
            <ol>
                <li>start with twelve hours, most of them overnight: dinner by 8 pm, breakfast at 8 am. for many people this is already close to how they eat.</li>
                <li>lengthen slowly. add an hour every few days, toward fourteen, then sixteen if it still feels fine. there is nothing to win by getting there fast.</li>
                <li>keep drinking. water, black coffee and plain tea have almost no calories, so most people keep them during a fast.</li>
                <li>eat enough inside the window. fasting that turns into eating too little overall is where the real risks are, including to the <a href="/intermittent-fasting-menstrual-cycle/">menstrual cycle</a>.</li>
                <li>keep rest days. a day without a fast is part of the practice, not a lapse from it.</li>
                <li>end a fast that feels wrong. dizziness, faintness or a racing heart are reasons to eat, not to push on.</li>
            </ol>

            <h2>what breaks a fast?</h2>
            <p>anything with real calories: food, milk in coffee, juice, a sweet drink. water, black coffee and plain tea don't. sugar-free gum and sweeteners are argued about; the amounts are tiny, and what matters more is whether they make the fast easier or harder to keep.</p>

            <h2>how long is too long?</h2>
            <p>daily fasts of twelve to sixteen hours are what most of the research covers. fasts of a day or more are a different practice with different risks, and anything past forty-eight hours should be supervised by a doctor.</p>

            <h2>who shouldn't fast?</h2>
            <p>some people should not fast without a doctor's advice:</p>
            <ul>
                <li>during pregnancy or breastfeeding, or while trying to conceive</li>
                <li>with a current or past eating disorder</li>
                <li>with diabetes, or on medicines that lower blood sugar</li>
                <li>under 18</li>
                <li>with a missed or irregular period that hasn't been looked into</li>
            </ul>

            <h2>intermittent fasting for women</h2>
            <p>the trials above included women, but few looked at the menstrual cycle. what is known, and what isn't, is in <a href="/intermittent-fasting-menstrual-cycle/">intermittent fasting and the menstrual cycle</a>. if the scale is part of it, <a href="/weight-gain-before-period/">why weight goes up before a period</a> explains the number that rises every month.</p>

            <div class="aside">
                <p>hæl is a fasting timer built for this. set the hours on a dial, begin, and the ring keeps time while a new line is written for each stretch of the fast. no badges, no coaching, and it says plainly when a fast runs long enough to need a doctor. <a href="/how-to-use-hael/">how hæl works, step by step</a>.</p>
                <a class="download" href="{STORE}">hæl on the App Store</a>
            </div>
"""

# ---------------------------------------------------------------- the guide to the app (2026-11-02)
# Every step is 4.5.3's own (main): the dial (hours on the first turn, days
# past the top), begin and rest, the goal capsule opening the edit sheet (the
# start back up to seven days, never into the fast before), the 48-hour
# warning, end fast, the ledger, the notifications, the free and the full
# witness as the invitation draws them. No price: offers live on the store.
USE_BODY = f"""
            <h2>1. set the hours</h2>
            <p>home opens on the dial. turn it to choose how long the fast will be; the number in the middle is the goal, in hours. turn past the top and it counts in days.</p>

            <h2>2. begin</h2>
            <p>press begin. the ring fills as the hours pass, and beneath it are the time and the stretch of the fast you are in: the threshold, at hour six. each stretch has its own writing, so the words under the ring change as the fast goes on.</p>
            <p>a fast can also be set for later. when its hour comes hæl says so, if notes are on, and the fast begins with a tap. Siri opens hæl with the hours ready, and begin is still yours to press.</p>

            <h2>3. change the goal, or when it began</h2>
            <p>under the ring are the goal and the time the fast will end. tap either to change it: the start to the minute, the end in whole hours. if you forgot to press begin, move the start back to when you really stopped eating. it can go back up to three days, but never into the fast before. if a fast was ended by mistake and begun again within the hour, the ledger offers to combine the two into one.</p>

            <h2>4. long fasts</h2>
            <p>set a goal of forty-eight hours or more and hæl first shows a page saying that fasts this long should be medically supervised. it says so once, plainly, and leaves the choice with you.</p>

            <h2>5. end the fast</h2>
            <p>press end fast whenever you are ready, at the goal or before it. the fast goes into the ledger as it was kept.</p>

            <h2>6. rest days</h2>
            <p>under begin is rest. press it on a day you won't fast, and the ledger keeps the day as rest rather than a gap.</p>

            <h2>7. the ledger</h2>
            <p>the ledger, at the foot of home, opens on this week: a thread with a bead for each day a fast ended, a pearl for the fast under way, and each night's moon beneath. touch a day to read it. under the week every fast is written in words, with the times it began and ended.</p>

            <h2>8. the rhythm</h2>
            <p>once a fast of an hour or more is in the ledger, press set a rhythm there, then choose the days and one window for eating. the fast is the hours before the window opens. with notes on, hæl says when the window closes, and waits: no fast begins without a tap, and a night let pass leaves no mark. a rhythm can be changed or let go at any time, and it is free.</p>

            <h2>9. notifications</h2>
            <p>if you allow them, hæl sends one quiet line for a fast's hour at most, and one when it reaches its goal. with a rhythm set, it says when the window closes, once more if the evening goes unanswered, and when the window opens. a letter is announced when it comes. there are no badges to earn and no reminders to do better.</p>

            <h2>10. the watch and the home screen</h2>
            <p>the watch shows the fast in progress, and widgets keep it on the home and lock screens. hæl also runs on iPad.</p>

            <h2>the full witness</h2>
            <p>the timer, the ledger, the rhythm, the daily greeting and rest days are free and complete. the full witness adds the cycle: the ring in the colour of the phase, hours suggested for each phase, weight read against the cycle, a letter each monday about the week you kept, and a reading each month and each season. it comes by the year, with fourteen days first, or by the month; or once, for good, from settings. <a href="/cycle-syncing-fasting/">how hæl reads the cycle</a>.</p>

            <div class="aside">
                <p>hæl is on the App Store for iPhone, iPad and Apple Watch, with no account to make.</p>
                <a class="download" href="{STORE}">hæl on the App Store</a>
            </div>
"""

# ---------------------------------------------------------------- the cycle, in the app (2026-11-02)
# The hours are CycleTracker.Phase.typicalHours on main; the rest is the
# site's own FAQ and the full witness as 4.5.3 gates it.
CYCLE_BODY = f"""
            <h2>set it up</h2>
            <p>when you first open hæl, it asks when your last period began, or whether a cycle applies to you at all. you can also connect Apple Health: with your permission, hæl reads and writes period starts and weight there, so a period logged in another app reaches hæl too.</p>

            <h2>the hours for each phase</h2>
            <p>hæl suggests a range of hours for the phase you are in:</p>
            <ul>
                <li>menstrual: twelve to fourteen hours</li>
                <li>follicular: sixteen to eighteen hours</li>
                <li>ovulation: sixteen to twenty hours</li>
                <li>luteal: fourteen to sixteen hours</li>
            </ul>
            <p>the ranges follow how a fast tends to feel in each phase: shorter while bleeding and in the days before a period, longer in the stretch after it. no trial has tested fasting by phase, so hæl keeps them a suggestion and never a rule; the dial still turns to any length. what the research does and doesn't show is in <a href="/intermittent-fasting-menstrual-cycle/">intermittent fasting and the menstrual cycle</a>.</p>

            <h2>the ring takes the colour of the phase</h2>
            <p>with the full witness open, the ring on home wears the colour of the phase you are in, and the writing during a fast follows the phase too.</p>

            <h2>weight, read against the cycle</h2>
            <p>log a morning weight in form, or let it come from Apple Health. the body ledger learns where your weight usually sits on each day of the cycle and reads each morning against that, with the same point of last cycle beside it, never against yesterday. <a href="/weight-gain-before-period/">why weight goes up before a period</a> explains what it is reading.</p>

            <h2>without a cycle</h2>
            <p>on hormonal birth control, after menopause, or whenever a cycle doesn't apply, turn cycle tracking off in settings. the ring keeps the hours alone, and the body ledger compares each morning with the same time last month.</p>

            <h2>where it is kept</h2>
            <p>your cycle and your weight stay on your phone, in your own iCloud, and in Apple Health if you connect it. there is no account and no server of ours.</p>

            <h2>what is free</h2>
            <p>the timer, the ledger and rest days are free. fasting by the cycle is part of the full witness, which comes by the year, with fourteen days first, or by the month; or once, for good, from settings. <a href="/how-to-use-hael/">how to use hæl, step by step</a>.</p>

            <div class="aside">
                <p>hæl is on the App Store for iPhone, iPad and Apple Watch.</p>
                <a class="download" href="{STORE}">hæl on the App Store</a>
            </div>
"""

NOTES = [
    dict(slug="weight-gain-before-period",
         title="Why Does Weight Go Up Before Your Period? | hæl",
         description="weight often rises a pound or so before a period, and it is water, not fat. what studies show: how much, why, when it peaks, and how to read the scale.",
         kicker="the water",
         h1="why does weight go up before a period?",
         headline="Why does weight go up before a period?",
         short="it is mostly water. hormones late in the cycle make the body hold extra fluid, adding about a pound on average, sometimes more. it peaks around the first day of the period and is gone about a week later. it isn't fat, and it isn't a setback.",
         body=WEIGHT_BODY, sources=WEIGHT_SOURCES),
    dict(slug="intermittent-fasting-menstrual-cycle",
         title="Intermittent Fasting and the Menstrual Cycle | hæl",
         description="does intermittent fasting affect your period? can you fast on your period or in the luteal phase? honest answers, with what the research does and doesn't show.",
         kicker="the cycle",
         h1="intermittent fasting and the menstrual cycle",
         headline="Intermittent fasting and the menstrual cycle: what the evidence shows",
         short="small trials of daily fasting in women have mostly not found harm to reproductive hormones, but they are short and few. the real risk to the cycle is eating too little overall, which can stop periods. shorter fasts late in the cycle are a sensible choice; no study proves they're required.",
         body=FAST_BODY, sources=FAST_SOURCES),

    dict(slug="intermittent-fasting-for-beginners",
         title="Intermittent Fasting for Beginners: How to Start 16:8 | hæl",
         description="what intermittent fasting is, how 16:8 works, what breaks a fast, and how to start gently. what the trials show, and who shouldn't fast.",
         kicker="the hours",
         h1="intermittent fasting for beginners",
         headline="Intermittent fasting for beginners: how to start, and what the research shows",
         short="intermittent fasting means eating within a window and not eating for the rest of the day. 16:8, sixteen hours without food and eight with it, is the common schedule. start at twelve hours and lengthen slowly. in trials it helps mostly by making it easier to eat a little less; it isn't a shortcut, and it isn't for everyone.",
         body=BEGIN_BODY, sources=BEGIN_SOURCES, published="2026-11-02", published_text="november 2, 2026"),
    dict(slug="how-to-use-hael",
         title="How to Use hæl: A First Fast, Step by Step | hæl",
         description="a step-by-step guide to hæl, the fasting timer for iPhone: setting the hours, beginning and ending a fast, rest days, the ledger, the rhythm, and the full witness.",
         kicker="a guide",
         h1="how to use hæl",
         headline="How to use hæl, the fasting timer, step by step",
         short="turn the dial to the hours you want and press begin. the ring keeps time, and the words beneath it change with each stretch of the fast. change the goal or the start by tapping it; end the fast when you choose, and the ledger keeps it. the timer, the ledger and rest days are free.",
         body=USE_BODY, sources=[], published="2026-11-02", published_text="november 2, 2026", modified="2026-12-24", guide=True),
    dict(slug="cycle-syncing-fasting",
         title="Cycle Syncing Your Fasts in hæl: Phases and Hours | hæl",
         description="how hæl suggests fasting hours for each phase of the cycle, connects to Apple Health, and reads weight against it. and how it works without a cycle.",
         kicker="a guide",
         h1="cycle syncing your fasts, in hæl",
         headline="Cycle syncing your fasts in hæl: phases, hours and Apple Health",
         short="tell hæl when your last period began, or connect Apple Health, and it knows the phase you are in. it suggests a range of hours for each phase, shorter around the period and before it, longer after it, and reads your weight against the same point of the cycle. it is part of the full witness, and every suggestion stays a suggestion.",
         body=CYCLE_BODY, sources=[], published="2026-11-02", published_text="november 2, 2026", guide=True),
]

# The notes on the full spectrum (v5, 2026-11): each written in _tools/notes/,
# with its own share image in /images/notes/.
for mod, prefix in ((pmdd, "PMDD"), (pcos, "PCOS"), (endometriosis, "ENDO"),
                    (menopause, "MENO"), (research_gap, "GAP"), (moon, "MOON"), (pregnancy, "PREG")):
    note = dict(getattr(mod, prefix + "_NOTE"))
    app = getattr(mod, prefix + "_APPNOTE")
    for k in ("APPNOTES", "appnote"):
        note.pop(k, None)
    note.setdefault("body", getattr(mod, prefix + "_BODY"))
    note["sources"] = [{"html": x["html"], "cite": x["cite"]} for x in getattr(mod, prefix + "_SOURCES")]
    note["published"], note["published_text"] = "2026-11-06", "november 6, 2026"
    note["og_image"] = f"/images/notes/{note['slug']}.png"
    APPNOTES[note["slug"]] = app
    NOTES.append(note)

# Nov 29, 2026: the period, the pill, cortisol (_tools/notes/newer.py)
for meta, body, sources, app in newer.NOTES:
    note = dict(meta, body=body, sources=[{"html": x["html"], "cite": x["cite"]} for x in sources],
                published="2026-11-29", published_text="november 29, 2026")
    APPNOTES[note["slug"]] = app
    NOTES.append(note)

for note in NOTES:
    d = ROOT / note["slug"]; d.mkdir(exist_ok=True)
    (d / "index.html").write_text(page(**note), encoding="utf-8")
    print("built", d / "index.html")


# ---------------------------------------------------------------- the hub, about, llms.txt, sitemap
BY_SLUG = {n["slug"]: n for n in NOTES}

def first_sentence(text):
    end = text.find(". ")
    return text if end < 0 else text[:end + 1]

def hub():
    sections = []
    items = []
    for name, line, slugs in GROUPS:
        entries = []
        for slug in slugs:
            n = BY_SLUG.get(slug)
            if not n:
                continue
            items.append(f"https://hael.app/{slug}/")
            entries.append(f'<li><a href="/{slug}/">{n["h1"]}</a><span>{first_sentence(n["description"])}</span></li>')
        sections.append(f'<h2>{name}</h2>\n<p class="gline">{line}</p>\n<ul class="notes">\n' + "\n".join(entries) + "\n</ul>")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": "https://hael.app/notes/#page", "url": "https://hael.app/notes/",
         "name": "Notes on intermittent fasting, the menstrual cycle and women's health",
         "description": HUB_DESCRIPTION, "inLanguage": "en",
         "isPartOf": {"@type": "WebSite", "@id": "https://hael.app/#website"},
         "about": ["Intermittent fasting", "Menstrual cycle", "Women's health"]},
        {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i, "url": u} for i, u in enumerate(items, 1)]}]}
    extra = f"""
<style>.text ul.notes{{list-style:none;padding:0;margin:14px 0 34px}}.text ul.notes li{{padding:14px 0;margin:0;border-top:1px solid var(--rule)}}.text ul.notes li::before{{content:none}}.text ul.notes li:last-child{{border-bottom:1px solid var(--rule)}}.text ul.notes a{{font-size:21px;color:var(--ink);text-decoration:none}}.text ul.notes a:hover{{color:var(--rose)}}.text ul.notes span{{display:block;margin-top:4px;font-size:16px;line-height:1.5;color:var(--soft)}}.text p.gline{{font-style:italic;color:var(--soft);font-size:16px;margin-top:2px}}</style>
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=4)}
</script>"""
    meta = 'written by the maker of hæl, every claim sourced. <a href="/about/">how they\'re written</a>'
    title = shell.title_block("the notes", "notes on fasting, the cycle and women's health", meta)
    groups_html = "\n".join(sections)
    body = f"""{title}
<article class="text">
<div class="short"><span>in short</span><p>{HUB_SHORT}</p></div>
{groups_html}
<p class="note">these notes explain what research says; they are not medical advice. if something about your body worries you, see a doctor.</p>
</article>
{shell.more([("/", "← hæl, the fasting timer"), ("/about/", "how these notes are written →")])}"""
    return shell.page(head_html=shell.head(title="Notes on Intermittent Fasting and the Menstrual Cycle | hæl",
                                           description=HUB_DESCRIPTION, path="/notes/", extra=extra),
                      body=body, current="/notes/")

HUB_DESCRIPTION = "sourced notes on intermittent fasting for women: the cycle, the period, weight, the pill, PMDD, PCOS, endometriosis, pregnancy and menopause."
HUB_SHORT = ("short, sourced answers to what women ask about fasting. each note starts with the short answer, then what the studies found, how strong the evidence is, and who shouldn't fast. "
             "they're written by the maker of hæl, a fasting timer for iPhone, and kept up to date as research changes.")

def about():
    body = f"""{shell.title_block("about", "how these notes are written", "the maker of hæl")}
<article class="text">
<div class="short"><span>in short</span><p>each note answers one question that women ask about fasting, with the short answer first and every claim linked to its source. none of it is medical advice, and none of it is written to sell anything.</p></div>
<h2>who writes them</h2>
<p>the notes are written by the maker of hæl, a fasting timer for iPhone made by KI-GEN Studios LLC. the maker isn't a doctor. that's why every claim points to the study, guideline or review it comes from, and why the notes say plainly where research is thin.</p>
<h2>how they're sourced</h2>
<ul>
<li>peer-reviewed trials, systematic reviews and meta-analyses first; clinical guidelines from bodies such as the Endocrine Society, ACOG and the WHO; then reputable health organisations.</li>
<li>each source is listed at the foot of the note, numbered where it's used, with a link to the original.</li>
<li>when the evidence is small, short, or only in animals, the note says so, and says what it would take to know more.</li>
<li>no claim is made that hæl does more than it does. hæl observes; it doesn't diagnose or treat anything.</li>
</ul>
<h2>how they're kept up to date</h2>
<p>each note carries the date it was published and the date it last changed. when a new trial or guideline changes an answer, the note changes, and the date with it.</p>
<h2>corrections</h2>
<p>if something in a note is wrong or out of date, write to <a href="mailto:hello@hael.app">hello@hael.app</a>. corrections are made and dated.</p>
<h2>what isn't here</h2>
<p>there are no ads, no affiliate links, no tracking and no analytics on this site. the notes link to hæl on the App Store, and to nothing else that's sold.</p>
</article>
{shell.more([("/notes/", "all the notes →"), ("/", "← hæl, the fasting timer")])}"""
    ld = {"@context": "https://schema.org", "@type": "AboutPage", "url": "https://hael.app/about/",
          "name": "How the notes on hael.app are written", "isPartOf": {"@type": "WebSite", "@id": "https://hael.app/#website"},
          "publisher": {"@type": "Organization", "@id": "https://hael.app/#org", "name": "KI-GEN Studios LLC"}}
    extra = f"""
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=4)}
</script>"""
    return shell.page(head_html=shell.head(title="How These Notes Are Written | hæl",
                                           description="how the notes on hael.app are written and sourced: who writes them, what counts as evidence, how they're kept up to date, and how to send a correction.",
                                           path="/about/", extra=extra), body=body, current="/about/")

def llms():
    lines = ["# hæl", "",
             "> hæl (hael) is an intermittent fasting timer for iPhone, iPad and Apple Watch, shaped by the menstrual cycle. It suggests fasting hours for each phase of the cycle, reads morning weight against the same point of the last cycle, and writes a short passage for each stretch of a fast. No account, no ads, no server: records stay on the phone and in the user's own iCloud. Made by KI-GEN Studios LLC.", "",
             "Key facts:",
             "- Platform: iPhone, iPad, Apple Watch. App Store: https://apps.apple.com/app/id6778956802",
             "- Price: the fasting timer, the ledger and rest days are free. The full witness (cycle-aware suggestions, the body ledger, weekly letters, monthly and seasonal readings) is $49.99 a year with fourteen days free first, $7.99 a month, or $129.99 once.",
             "- Privacy: no account. Nothing about fasting, weight, the cycle or Apple Health leaves the phone. No ads, no tracking.",
             "- Apple Health: reads period dates and weight; can write period starts and weight. Fasts are not written to Health as workouts.",
             "- Not medical advice: hæl observes; it does not diagnose or treat anything. It shows a medical-supervision note for fasts of 48 hours or more.", ""]
    for name, line, slugs in GROUPS:
        lines.append(f"## {name[0].upper() + name[1:]}")
        for slug in slugs:
            n = BY_SLUG.get(slug)
            if n:
                lines.append(f"- [{n['headline']}](https://hael.app/{slug}/): {n['short']}")
        lines.append("")
    lines += ["## About", "- [How these notes are written](https://hael.app/about/): sourcing, updates and corrections.",
              "- [Privacy policy](https://hael.app/privacy/)", "- [Support](https://hael.app/support/)", ""]
    return "\n".join(lines)

def sitemap():
    fixed = [("", "2026-12-24"), ("notes/", "2026-11-29"), ("about/", "2026-11-29"), ("privacy/", "2026-10-18"),
             ("consumer-health-data/", "2026-10-18"), ("terms/", "2026-10-18"), ("press/", "2026-11-03"), ("support/", "2026-12-24"), ("fourteen-days/", "2026-12-24")]
    urls = fixed + [(n["slug"] + "/", n.get("modified") or n.get("published", PUBLISHED)) for n in NOTES]
    body = "\n".join(f"    <url>\n        <loc>https://hael.app/{u}</loc>\n        <lastmod>{d}</lastmod>\n    </url>" for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n'

for d, text in (("notes", hub()), ("about", about())):
    (ROOT / d).mkdir(exist_ok=True)
    (ROOT / d / "index.html").write_text(text, encoding="utf-8")
    print("built", ROOT / d / "index.html")
(ROOT / "llms.txt").write_text(llms(), encoding="utf-8")
(ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
print("built llms.txt, sitemap.xml")
