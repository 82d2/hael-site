"""Builds /get/: the link to share (Joy, Dec 8). Messages, WhatsApp and the
rest preview a pasted App Store link with Apple's own card, the icon alone on
grey, which nothing on our side can change. A hael.app link is previewed with
our image (images/share/hael.jpg). The page doesn't redirect on its own: a
preview that followed the redirect would show Apple's card again. One tap on
the badge, or the banner Safari shows, opens the App Store.
Run: python3 _tools/build_get.py"""
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import shell

ROOT = pathlib.Path(__file__).resolve().parent.parent
DESC = "a fasting timer for iPhone that observes instead of coaching. shaped by the menstrual cycle, no account, no ads."

BODY = f"""{shell.title_block("hæl, for iphone", "a fasting timer that observes instead of coaching.", "shaped by the menstrual cycle. no account, no ads.")}
<article class="text">
<p style="text-align:center"><img src="/images/share/phone.jpg" width="460" height="630" alt="hæl on an iPhone: the ring at fourteen hours, and the page it writes for the hour." style="width:min(300px,70%);height:auto;border-radius:22px"></p>
<p>hæl keeps the time of a fast and writes a short page for each stretch of it. it suggests the hours for each phase of the cycle and reads weight against the cycle rather than against yesterday. free to begin.</p>
</article>
{shell.closing("hæl is a cycle-aware intermittent fasting timer for iPhone. no account, no ads, nothing asked of you.")}
{shell.more([("/", "← more about hæl"), ("/how-to-use-hael/", "how to use hæl")])}"""

html = shell.page(head_html=shell.head(title="hæl: fasting, observed · for iPhone", description=DESC, path="/get/",
                                       og_title="hæl: fasting, observed",
                                       og_image_alt="hæl on an iPhone: a fasting timer that observes instead of coaching."),
                  body=BODY, current="/get/")
d = ROOT / "get"; d.mkdir(exist_ok=True)
(d / "index.html").write_text(html, encoding="utf-8")
print("built", d / "index.html")
