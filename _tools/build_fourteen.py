"""hael.app/fourteen-days/: what the fourteen free days open, and how they go.
Nothing to fill in and nothing kept. The plates are the App Store's own.
Every claim follows the app: hæl's note two days before the year begins is
NotificationManager's trialClosing, the twelve days are TrialReading."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import shell

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS = """
.fd-go{text-align:center;margin-top:34px;padding:0 24px}.fd-go img{height:50px;width:auto;display:block;margin:0 auto}
.fd-go p{max-width:27em;margin:16px auto 0;font-size:15px;line-height:1.5;font-style:italic;color:var(--muted)}
.fd-plates{display:flex;justify-content:safe center;gap:22px;overflow-x:auto;scroll-snap-type:x mandatory;margin-top:64px;padding:4px 24px 26px;scrollbar-width:thin}
.fd-plates figure{flex:0 0 auto;width:min(250px,62vw);scroll-snap-align:center}
.fd-plates img{display:block;width:100%;height:auto;border-radius:14px;box-shadow:0 20px 40px -28px rgba(60,40,40,.45)}
.fd-plates figcaption{margin-top:10px;font-size:14px;font-style:italic;color:var(--muted)}
.fd-days{list-style:none;padding:0!important;margin-top:26px;position:relative}
.fd-days::before{content:"";position:absolute;left:8px;top:-22px;bottom:30px;width:1.6px;background:var(--rose);opacity:.6}
.fd-days li{position:relative;padding:0 0 26px 38px;margin:0!important}
.fd-days li::before{content:"";position:absolute;left:5px;top:12px;width:7px;height:7px;border-radius:50%;background:var(--rose)}
.fd-days strong{display:block;font-weight:400;font-size:21px;line-height:1.4;color:var(--ink)}
"""
DAYS = [
    ("the first day", "the fourteen days begin when you choose the year in hæl. nothing is charged. if you keep a cycle, the ring takes the colour of its phase, and the phase suggests the hours. for someone new to fasting they start at twelve."),
    ("on monday", "a letter about the week you kept, with a question at the end."),
    ("the twelfth day", "hæl reads the days back to you. if notes are allowed, it also says that the year begins in two days."),
    ("up to a day before the end", "cancel in the App Store and nothing is charged. the timer stays free, and every fast you kept stays."),
    ("after the fourteenth", "the year begins, at $49.99, until cancelled."),
]
PLATES = [
    (2, "the cycle", "fasting, in step with your cycle: the ring in the colour of the phase, and the hours it suggests"),
    (3, "the letter", "on monday, a letter for you: your week, read back"),
    (5, "the stories", "an old story kept beside yours: persephone, ungnyeo, penelope, the selkie and inanna"),
]
plates = "".join(f'<figure><img src="/images/plates/plate-{n}.webp?v=52" width="600" height="1304" alt="{alt}"><figcaption>{cap}</figcaption></figure>' for n, cap, alt in PLATES)
days = "".join(f"<li><strong>{d}</strong>{t}</li>" for d, t in DAYS)
body = f"""{shell.title_block("the full witness", "the first fourteen days.", "the timer is free for good. the year begins with fourteen days free, and these are the pages they open.")}
<div class="fd-go">{shell.BADGE}<p>for new subscribers. after fourteen days the year is $49.99, until cancelled. cancel at least a day before they end and nothing is charged.</p></div>
<div class="fd-plates">{plates}</div>
<article class="text">
<h2>how the fourteen days go.</h2>
<ol class="fd-days">{days}</ol>
<p class="note">hæl isn't for pregnancy, breastfeeding or trying to conceive. if you are under 18, have had an eating disorder, have diabetes, or take medicine that affects blood sugar, don't fast without a doctor's advice.</p>
</article>
{shell.closing("the first fast can begin tonight.")}
{shell.more([("/how-to-use-hael/", "how to use hæl →"), ("/#questions", "questions →"), ("/", "← hæl, the fasting timer")])}"""
head = shell.head(title="The First Fourteen Days, Free | hæl", path="/fourteen-days/",
                  description="what hæl's fourteen free days open: the hours each phase suggests, a letter on monday, and an old story beside yours. the timer is free for good.")
out = ROOT / "fourteen-days" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(shell.page(head_html=head.replace("</style>", CSS + "</style>"), body=body, current="/fourteen-days/"))
print("built fourteen-days/index.html")
