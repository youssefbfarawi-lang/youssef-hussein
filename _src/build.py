"""Builds the site pages from the saved templates in this folder.

Separate profiles. The only link between them is the tiny row of page names
on a page only Youssef opens (hub.html, see "private door" in assets/site.js):
  AI ads:          ai.html, ai-about.html
  Graphic design:  design.html, design-about.html
  Both together:   index.html, about.html  (the main domain)
  Video editing:   video-editing.html, video-editing-about.html
  Social media:    social-media.html, social-media-about.html
  Media buying:    media-buying.html, media-buying-about.html
plus their Arabic versions under ar/. The copy of each profile is in profiles.py.
Run from the repo root:  python3 _src/build.py   (CV PDFs: python3 _src/cv_pdf.py)
"""
import hashlib
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_src"
sys.path.insert(0, str(SRC))
import ar  # noqa: E402

SITE = "https://youssefhussein.com/"
PHONE = "201007249310"
INSTA = "https://www.instagram.com/youssefhussein.ai/"
BEHANCE = "https://www.behance.net/Youssef_Hussein"
EXT = 'target="_blank" rel="noopener"'
ARROW = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9"/></svg>'


def wa(text=""):
    return f"https://wa.me/{PHONE}" + ("?text=" + urllib.parse.quote(text) if text else "")


def ver(path):
    return hashlib.md5((ROOT / path).read_bytes()).hexdigest()[:8]


HOME = (SRC / "tpl-home.html").read_text()
ABOUT = (SRC / "tpl-about.html").read_text()
HOME_AR = (SRC / "tpl-home-ar.html").read_text()


def cut(s, start, end, inclusive=True):
    i = s.index(start)
    j = s.index(end, i) + (len(end) if inclusive else 0)
    return s[i:j]


def section(s, marker):
    """The <section ...> that starts with marker, up to its closing tag (sections are not nested here)."""
    i = s.index(marker)
    j = s.index("</section>", i) + len("</section>")
    return s[i:j]


# ---------- shared pieces from the home template ----------
HEAD = HOME[: HOME.index("<body")]
INTRO = cut(HOME, "<script>try{if(sessionStorage", '<div class="stage"', inclusive=False)
STAGE = cut(HOME, '<div class="stage"', '<header class="nav">', inclusive=False)
CTA = section(HOME, '<section class="cta rv"')
FOOTER = cut(HOME, '<footer class="gut">', "</footer>")
CV = cut(HOME, '<div class="cv" id="cv"', '<script src="assets/site.js', inclusive=False)
HERO = section(HOME, '<section class="hero gut"')
STATEMENT = section(HOME, '<section class="statement gut"')
STATS = section(HOME, '<section class="gut"><div class="stats">')
EXPERIENCE = section(HOME, '<section class="block gut" id="experience-1"')
FAQ = section(HOME, '<section class="block gut" id="faq"')
STATEMENT_AR = section(HOME_AR, '<section class="statement gut"')
ABOUT_MAIN = cut(ABOUT, "<main>", "</main>")
SVC_CARDS = re.findall(r'<article class="card svc.*?</article>', HOME, re.S)

# old contact links (QR code) become a direct WhatsApp chat link
OLD_WA = "https://wa.me/qr/GN5DE5CB6URFF1"


def nav(P, cur):
    home = P["home"]
    at = "" if cur == "home" else home
    items = [("home", home, "Home"), ("work", at + "#work", "Work"), ("services", at + "#services", "Services"),
             ("about", P["about_page"], "About"), ("faq", at + "#faq", "FAQs")]
    if "work" in P and not P["work"]:
        items.pop(1)
    links = "\n    ".join(
        f'<a href="{h}"{" aria-current=\"page\"" if k == cur else ""}>{t}</a>' for k, h, t in items)
    dot = '<span class="dot-arrow"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9"/></svg></span>'
    return f'''<header class="nav">
  <a class="logo" href="{home}" aria-label="Youssef Hussein, home"><img src="assets/img/logo.png" alt="يوسف حسين" width="66" height="66"></a>
  <nav class="links" id="menu" aria-label="Main">
    {links}
    <a class="m-contact" href="{wa()}" {EXT}>Contact {dot}</a>
  </nav>
  <div class="nav-end">
    @@LANGSW@@
    <a class="contact" href="{wa()}" {EXT}>Contact {dot}</a>
    <button class="menu-btn" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span></span><span></span><span></span></button>
  </div>
</header>'''


def langsw(to_ar, href):
    cur = "en" if to_ar else "ar"
    label = "اقرأ الموقع بالعربية" if to_ar else "Read this site in English"
    hl = "ar" if to_ar else "en"
    return (f'<a class="lang-sw" href="{href}" hreflang="{hl}" data-cur="{cur}" aria-label="{label}" title="{label}">'
            f'<i class="knob" aria-hidden="true"></i><span class="opt en" lang="en">EN</span><span class="opt ar" lang="ar">ع</span></a>')


def head(title, desc, path):
    h = HEAD
    h = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", h)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', h)
    h = re.sub(r'<link rel="canonical"[^>]*>\n<link rel="alternate" hreflang="en"[^>]*>\n<link rel="alternate" hreflang="ar"[^>]*>\n',
               f'<link rel="canonical" href="{SITE}{path}">\n<link rel="alternate" hreflang="en" href="{SITE}{path}">\n'
               f'<link rel="alternate" hreflang="ar" href="{SITE}ar/{path}">\n', h)
    h = h.replace("family=Inter:wght@400;500", "family=Inter:wght@300;400;500")
    if path not in ("", "about"):  # only the main profile may appear in search engines
        h = h.replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"', 1)
    h = re.sub(r'assets/site\.css\?v=\w+', f"assets/site.css?v={ver('assets/site.css')}", h)
    return h


def page(P, cur, title, desc, path, main, intro=False):
    body = (f'<body data-palette="{P.get("palette") or ("about" if cur == "about" else "home")}">\n' + (INTRO if intro else "") + STAGE
            + nav(P, cur) + "\n" + main + "\n" + cv(P)
            + f'<script src="assets/site.js?v={ver("assets/site.js")}"></script>\n</body>\n</html>\n')
    return (head(title, desc, path) + body).replace(OLD_WA, wa())


def eyebrow_head(eyebrow, title, intro=None):
    t = f'<div class="head" data-sb><span class="eyebrow rv" style="--rb:6px">{eyebrow}</span><h2 class="h-unb" data-split>{title}</h2></div>'
    if intro:
        t += f'\n  <div class="svc-intro rv"><p>{intro}</p></div>'
    return t


def service_cards(cards, kind):
    """Turn the service cards into WhatsApp links that name the service."""
    out = []
    for c in cards:
        c = re.sub(r'<span class="kind">.*?</span>', "", c)
        name = re.search(r"<h3>(.*?)</h3>", c).group(1).replace("&amp;", "&")
        c = c.replace("<article ", "<a ", 1).replace("</article>", "</a>")
        c = c.replace('class="card svc', 'class="card svc link', 1)
        c = c.replace("<a class", f'<a href="{wa("Hi Youssef, I am interested in " + name)}" {EXT} class', 1)
        c = c.replace("</ul>", f'</ul>\n      <span class="svc-go">Ask about this <span class="arr">{ARROW}</span></span>', 1)
        out.append(c)
    return f'<div class="svc-grid n{len(out)}">{"".join(out)}</div>'


PLAY = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.4-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z"/></svg>'

# AI work: (file stem, orientation, product, type)
AI_WORK = [
    ("ai-perfume", "v", "Arabian perfume", "AI video ad"),
    ("ai-ugc-cream", "v", "Skin cream", "AI UGC ad"),
    ("ai-soda", "v", "Soda drink", "AI video ad"),
    ("ai-ugc-band", "v", "Fitness band", "AI UGC ad"),
    ("ai-ugc-app", "v", "Health app", "AI UGC ad"),
    ("ai-oud-perfume", "v", "Oud perfume", "AI video ad"),
    ("ai-ugc-restaurant", "v", "Restaurant tour", "AI UGC ad"),
    ("ai-headphones", "v", "Headphones", "AI video ad"),
    ("ai-mascara", "v", "Luxury mascara", "AI video ad"),
    ("ai-ugc-shop", "v", "Shop tour", "AI UGC ad"),
    ("ai-mouse", "v", "Gaming mouse", "AI video ad"),
    ("ai-ugc-tumbler", "v", "Tumbler cup", "AI UGC ad"),
]


def video_grid(items):
    def cell(i, stem, o, title, kind):
        return (f'<button class="wk vid {o} rv" style="--rd:{(i % 4) * 0.06:.2f}s" type="button" data-video="assets/work/{stem}.mp4" data-title="{title}" aria-label="{title}, {kind}">'
                f'<span class="wk-media"><video muted loop playsinline preload="none" poster="assets/work/{stem}.jpg" data-src="assets/work/{stem}.loop.mp4"></video>'
                f'<span class="wk-play" aria-hidden="true">{PLAY}</span></span></button>')
    hs = [x for x in items if x[1] == "h"]
    vs = [x for x in items if x[1] == "v"]
    h = "".join(cell(i, *x) for i, x in enumerate(hs))
    v = "".join(cell(i, *x) for i, x in enumerate(vs))
    return f'<div class="wk-videos">{f'<div class="wk-row-h">{h}</div>' if h else ""}<div class="wk-row-v">{v}</div></div>'


# Design work: (Behance project URL, cover file on Behance's image server, title, kind)
BE_IMG = "https://mir-s3-cdn-cf.behance.net/projects/max_808/"
DESIGN_WORK = [
    ("https://www.behance.net/gallery/238228505/The-Man-and-Dinosaur", "27d9b8238228505.Y3JvcCwyODc2LDIyNTAsNTYyLDA.png", "The Man and Dinosaur", "Photo manipulation"),
    ("https://www.behance.net/gallery/250263999/Saudi-Real-Estate-Investment-Social-Media-ADS", "37e850250263999.Y3JvcCwzMTg4LDI0OTQsNDAyLDA.png", "Saudi Bonyan", "Social media ads"),
    ("https://www.behance.net/gallery/231346773/Dawar-sah-ads", "824a51231346773.Y3JvcCwzMTU2LDI0NjksNDM3LDk3Ng.png", "Dawar Sah", "Social media ads"),
    ("https://www.behance.net/gallery/231069359/Trovo-travel-and-tourism-company", "01f2f5231069359.Y3JvcCwxNDgyLDExNTksNjYsNTE.png", "Trovo Travel", "Social media design"),
    ("https://www.behance.net/gallery/236909269/Social-media-designs-for-Advertising-Agency", "1e6f80236909269.Y3JvcCwxNjE2LDEyNjQsMCww.png", "Advertising Agency", "Social media design"),
    ("https://www.behance.net/gallery/231743729/BAKESTAR-Bakery-social-media-design", "cfe476231743729.Y3JvcCwxNjE2LDEyNjQsMCww.png", "BAKESTAR Bakery", "Social media design"),
    ("https://www.behance.net/gallery/224926515/Brand-identity-for-sweets-shop-(SUKARA)", "04f094224926515.Y3JvcCwxNjE2LDEyNjQsMCww.png", "SUKARA Sweets", "Brand identity"),
    ("https://www.behance.net/gallery/202616089/Bakery-Brand-identity", "c998e0202616089.Y3JvcCwxNjE2LDEyNjQsMCww.png", "Bakery", "Brand identity"),
]


def design_grid(items):
    """Slim panels side by side; one is open at a time (site.js opens them on hover, tap and by itself)."""
    cells = "".join(
        f'<a class="dzp{" open" if i == 0 else ""}" style="--i:{i}" href="{u}" {EXT} aria-label="{t}, {k}">'
        f'<img src="{BE_IMG}{img}" alt="" width="808" height="632" loading="lazy" decoding="async">'
        f'<span class="dzp-side" aria-hidden="true">{t}</span>'
        f'<span class="dzp-info" aria-hidden="true"><span><b>{t}</b><small>{k}</small></span><span class="arr">{ARROW}</span></span></a>'
        for i, (u, img, t, k) in enumerate(items))
    return f'<div class="dz-fan" style="--n:{len(items)}">{cells}</div>'


def chips(items):
    return '<div class="skills tools">' + "".join(
        f'<span data-split style="--sd:{i * 0.03:.2f}s">{t}</span>' for i, t in enumerate(items)) + "</div>"


# ---------- two separate profiles ----------
# AI ads:         /        and /about
# Graphic design: /design  and /design-about
# The two never link to each other, and each has its own copy, FAQ, CV and social links.
SVG = {m[0]: m[1] for m in re.findall(r'aria-label="(Facebook|Behance|LinkedIn|Instagram)">(<svg.*?</svg>)', FOOTER, re.S)}
SVG["WhatsApp"] = '<svg width="20" height="20" viewBox="0 0 256 256" fill="none" stroke="currentColor" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"><path d="M45 177A96 96 0 1 1 79 211l-34 10a8 8 0 0 1-10-10z"/><path d="M88 110a28 28 0 0 1 28-28l12 28-12 18a48 48 0 0 0 16 16l18-12 28 12a28 28 0 0 1-28 28 62 62 0 0 1-62-62z"/></svg>'
UP = re.search(r'<button class="totop".*?</button>', FOOTER, re.S).group(0)
FAQ_ITEM = re.search(r'<svg.*?</svg>', FAQ, re.S).group(0)
URL = {"Instagram": INSTA, "Facebook": "https://www.facebook.com/youssefhusseinai/",
       "LinkedIn": "https://www.linkedin.com/in/youssef-hussein-", "Behance": BEHANCE, "WhatsApp": wa()}
from profiles import PROFILES  # noqa: E402
from profiles_more import MORE  # noqa: E402
from profile_both import BOTH  # noqa: E402
PROFILES = {**PROFILES, **MORE, **BOTH}


def statement(rows):
    out = []
    for i, r in enumerate(rows):
        cells = "".join(f'<span class="chip">{x[1:]}</span>' if x[0] == "*" else f"<span>{x}</span>" for x in r)
        out.append(f'  <div class="row rv" style="--rd:{i * 0.06:.2f}s" data-sb>{cells}</div>')
    return '<section class="statement gut" id="experience" aria-label="About me">\n' + "\n".join(out) + "\n</section>"


def hero(P):
    h = re.sub(r'<h1 class="title.*?</h1>', f'<h1 class="title rv" style="--rd:.4s">{P["role"]}</h1>', HERO, flags=re.S)
    h = re.sub(r'(<p class="lede"[^>]*>).*?</p>', lambda m: m.group(1) + P["lede"] + "</p>", h, flags=re.S)
    SECOND = '<a class="obtn" href="#work">See the work</a>' if P.get("work", True) else '<a class="obtn" href="#services">See my services</a>'
    row = (f'<div class="cta-row rv" style="--rd:.8s"><a class="gbtn {P["glow"]}" href="{wa(P["wa"])}" {EXT}><span class="halo"></span>Start a project</a>'
           f'<button class="obtn" type="button" data-cv aria-haspopup="dialog">My CV</button>{SECOND}</div>\n')
    h = re.sub(r'<div class="cta-row rv".*?</div>\n', lambda m: row, h, count=1, flags=re.S)
    return h.replace("data-ticker", f'data-ticker="{P["key"]}"')


def svc_card(i, tone, icon, title, text, tags):
    return (f'<article class="card svc {tone} rv" style="--rd:{(i % 3) * 0.08:.2f}s">\n      <div class="svc-top"><span class="ic">{icon}</span></div>\n'
            f'      <h3>{title}</h3><p>{text}</p>\n      <ul class="svc-tags">' + "".join(f"<li>{t}</li>" for t in tags) + "</ul>\n    </article>")


def experience(P):
    if not P.get("jobs"):
        return ""
    jobs = "".join(
        f'<div class="job" data-sb><div class="role" data-split>{r}</div><div class="co"><span data-split style="--sd:.15s">{c}</span><small data-split style="--sd:.3s">{d}</small></div></div>'
        for r, c, d in P["jobs"])
    return (f'<section class="block gut lined" id="experience-1"><div class="wrap">\n  {eyebrow_head("Experience", "Where I’ve worked")}\n'
            f'  <div class="exp">{jobs}</div>\n</div></section>')


def faq(P):
    q = "".join(
        f'<div class="q rv" style="--rd:{i * 0.04:.2f}s"><button id="fq{i}" aria-expanded="false" aria-controls="fa{i}"><span>{t}</span>{FAQ_ITEM}</button>'
        f'<div class="a" id="fa{i}" role="region" aria-labelledby="fq{i}"><div>{a}</div></div></div>'
        for i, (t, a) in enumerate(P["faq"]))
    return (f'<section class="block gut lined" id="faq"><div class="wrap">\n  {eyebrow_head("FAQs", "Frequently asked questions")}\n'
            f'  <div class="faq">{q}</div>\n</div></section>')


def ending(P):
    """Contact card and footer in one: the blue ribbons run to the very end of the page."""
    if P["social"] == ["WhatsApp"]:  # no social links here; the main button already opens WhatsApp
        soc = ""
    else:
        soc = "".join(f'<a href="{URL[n]}" {EXT} aria-label="{n}">{SVG[n]}</a>' for n in P["social"])
    return f"""<footer class="cta end rv" style="--ry:40px" aria-label="Contact">
  <canvas aria-hidden="true"></canvas>
  <h2 data-split>{P["closing"]}</h2>
  <div class="end-meta"><div class="byline"><img src="assets/img/avatar-mini.jpg" alt="" width="28" height="28">Youssef Hussein - {P["role"]}</div></div>
  <div class="rv" style="--rd:.5s;--ry:10px"><a class="gbtn b go" href="{wa(P["wa"])}" {EXT}><span class="halo"></span>Let's Go</a></div>
  <div class="end-foot">
    {f'<div class="socials">{soc}</div>' if soc else ""}
    <div class="end-pill"><p class="legal">© <span data-year>2026</span> Youssef Hussein</p>
    {UP}</div>
  </div>
</footer>"""


def cv(P):
    C = P["cv"]
    h = re.sub(r'<span class="eyebrow">.*?</span>', f'<span class="eyebrow">{P["role"]}</span>', CV, count=1)
    h = h.replace("Youssef_Hussein_CV.pdf", C["file"])
    h = re.sub(r'<p class="cv-lead">.*?</p>\s*<p>.*?</p>', lambda m: f'<p class="cv-lead">{C["lead"]}</p>\n      <p>{C["about"]}</p>', h, flags=re.S)
    h = re.sub(r'<ul class="cv-list">.*?</ul>', lambda m: '<ul class="cv-list">' + "".join(f"<li>{x}</li>" for x in C["skills"]) + "</ul>", h, flags=re.S)
    h = re.sub(r'<ol class="cv-time">.*?</ol>', lambda m: '<ol class="cv-time">' + "".join(
        f'<li class="cv-ev {k}"><span class="when">{w}</span><div><b>{b}</b><small>{t}</small></div></li>' for k, w, b, t in C["time"]) + "</ol>", h, flags=re.S)
    if not C["time"]:
        h = re.sub(r'<section class="cv-sec cv-in"><h3>Experience &amp; training</h3>.*?</section>', "", h, flags=re.S)
    if not any(x[0] == "study" for x in C["time"]):
        h = h.replace("<h3>Experience &amp; training</h3>", "<h3>Experience</h3>")
    h = re.sub(r'<ol class="cv-courses">.*?</ol>', lambda m: '<ol class="cv-courses">' + "".join(f"<li>{x}</li>" for x in C["courses"]) + "</ol>", h, flags=re.S)
    h = re.sub(r'(<div class="cv-links">).*?(</div>)', lambda m: m.group(1) + "".join(
        f'<a href="{URL[n]}" {EXT}>{SVG[n]}{n}</a>' for n in P["social"]) + m.group(2), h, flags=re.S)
    return h


def about(P):
    A = P["about"]
    h = ABOUT_MAIN[: ABOUT_MAIN.index('<section class="cta rv"')]
    h = h.replace("Your AI Ads Creator", A["your"])
    h = h.replace("AI Ads Creator &amp; Graphic Designer, based in Egypt.", P["role"] + ", based in Egypt.")
    # no WhatsApp icon here: the "Connect with me" button right below already opens WhatsApp
    icons = "<i></i>".join(f'<a href="{URL[n]}" {EXT} aria-label="{n}">{SVG[n]}</a>' for n in P["social"] if n != "WhatsApp")
    h = re.sub(r'\s*<div class="srow">.*?</div>', lambda m: f'<div class="srow">{icons}</div>' if icons else "", h, flags=re.S)
    h = re.sub(r'<p class="bio">.*?</p>', lambda m: f'<p class="bio">{A["bio"]}</p>', h, flags=re.S)
    h = re.sub(r'<p class="sign">.*?</p>', lambda m: f'<p class="sign">{A["sign"]}</p>', h, flags=re.S)
    h = re.sub(r'(<div class="tags" id="about-skills">).*?</div>', lambda m: m.group(1) + "".join(f"<span>{x}</span>" for x in A["tags"]) + "</div>", h, flags=re.S)
    h = re.sub(r'<div class="erows">.*?</div></div>', lambda m: '<div class="erows">' + "".join(
        f'<div class="erow"><span>{r}</span><span class="c">{c}</span><b>{y}</b></div>' for r, c, y in A.get("rows", [])) + "</div>", h, flags=re.S)
    if not A.get("rows"):
        h = re.sub(r'<div class="hr"></div>\s*<div class="erows">.*?</div>(?=\s*</div>\s*</div>\s*</section>)', "", h, flags=re.S)
        h = h.replace(STATS, "")
        h = h.replace("introduction to me, my work and my experience.", "introduction to me and how I work.")
    steps = iter(A["steps"])
    h = re.sub(r'(<span class="eyebrow">Step \d+</span>)<h3>.*?</h3><p>.*?</p>',
               lambda m: (lambda st: f'{m.group(1)}<h3>{st[0]}</h3><p>{st[1]}</p>')(next(steps)), h, flags=re.S)
    return h + ending(P) + "\n</main>"


def more(kind, href, label, icon):
    return (f'\n  <div class="wk-more rv"><a class="more-btn {kind}" href="{href}" {EXT}><span class="mb-ic">{icon}</span>'
            f'<span class="mb-t">{label}</span><span class="arr">{ARROW}</span></a></div>\n</div></section>')


IC_INSTA = '<svg width="18" height="18" viewBox="0 0 256 256" fill="none" stroke="currentColor" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"><circle cx="128" cy="128" r="40"/><rect x="32" y="32" width="192" height="192" rx="48"/><circle cx="180" cy="76" r="6" fill="currentColor"/></svg>'
IC_BE = '<svg width="18" height="18" viewBox="0 0 256 256" fill="none" stroke="currentColor" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"><path d="M160 80h56M24 72h68a32 32 0 0 1 0 64H24zM24 136h80a32 32 0 0 1 0 64H24zM152 160h80a40 40 0 1 0-12 28.6"/></svg>'
IC_PRINT = '<svg width="24" height="24" viewBox="0 0 256 256" fill="none" stroke="currentColor" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"><path d="M68 80V40h120v40"/><path d="M68 176H32V96a16 16 0 0 1 16-16h160a16 16 0 0 1 16 16v80h-36"/><rect x="68" y="148" width="120" height="68"/><circle cx="186" cy="114" r="5" fill="currentColor"/></svg>'

ai_cards = [c for c in SVC_CARDS if "svc ai" in c[:40]]
design_cards = [c for c in SVC_CARDS if "svc design" in c[:45]]
print_card = (design_cards[-1]
    .replace("Brand Identity &amp; Logos", "Print Design")
    .replace("Clean, timeless logos and visual identities that stay consistent everywhere, from print to screen.",
             "Company folders, business cards, flyers and menus, ready for print.")
    .replace("<li>Logos</li><li>Brand guides</li><li>Print</li>", "<li>Folders</li><li>Business cards</li><li>Flyers</li>"))
design_cards.append(re.sub(r"<svg.*?</svg>", lambda m: IC_PRINT, print_card, count=1, flags=re.S))

WORK = {
    "ai": (video_grid(AI_WORK) + "</div></div>" + more("ai", INSTA, "More on Instagram", IC_INSTA)),
    "design": (design_grid(DESIGN_WORK) + more("design", BEHANCE, "More on Behance", IC_BE)),
}
CARDS = {"ai": ai_cards, "design": design_cards}
for _k, _P in MORE.items():
    CARDS[_k] = [svc_card(i, _P["tone"], *x) for i, x in enumerate(_P["services"])]
WORK["social"] = design_grid([x for x in DESIGN_WORK if x[3].startswith("Social media")]) + "\n</div></section>"

# the combined profile shows the work and the services of both jobs
WORK["both"] = (WORK["ai"] + f'\n<section class="block gut" id="design-work"><div class="wrap">\n  {eyebrow_head("Selected work", "Recent design work")}\n  ' + WORK["design"])
CARDS["both"] = [c for c in ai_cards if "Ad Concepts" not in c] + design_cards


def profile_home(P):
    k = P["key"]
    # the AI videos sit in a stage that site.js turns into the scroll wave (plain grid without JS)
    stage = '<div class="hx-track"><div class="hx-stage">' if k in ("ai", "both") else ""
    work = (f'<section class="block gut" id="work"><div class="wrap">\n  {stage}{eyebrow_head("Selected work", P["work_title"]).replace(" data-sb", "") if stage else eyebrow_head("Selected work", P["work_title"])}\n  ' + WORK[k]) if P.get("work", True) else ""
    parts = [
        hero(P), work, statement(P["statement"]),
        STATS if P.get("jobs") else "",
        f'<section class="block gut svc-sec" id="services"><div class="wrap">\n  {eyebrow_head("Services", P["svc_title"], "Pick a service and send me a message. I reply on WhatsApp.")}\n  {service_cards(CARDS[k], k)}\n</div></section>',
        experience(P), faq(P), ending(P)]
    return "<main>\n" + "\n".join(x for x in parts if x) + "\n</main>"


AI, DE = PROFILES["ai"], PROFILES["design"]
# file: (profile, nav key, title, description, clean path, main, intro animation)
PAGES = {
    "ai.html": (AI, "home", "Youssef Hussein | AI Ads Creator", "AI video ads, AI UGC ads and AI product photography made from your real product photos.", "ai", profile_home(AI), True),
    "ai-about.html": (AI, "about", "About Youssef Hussein | AI Ads Creator", "Youssef Hussein, AI ads creator based in Egypt: profile, experience and how I work.", "ai-about", about(AI), False),
    "design.html": (DE, "home", "Youssef Hussein | Graphic Designer", "Social media design, brand identity, logos and print design by Youssef Hussein.", "design", profile_home(DE), True),
    "design-about.html": (DE, "about", "About Youssef Hussein | Graphic Designer", "Youssef Hussein, graphic designer based in Egypt: profile, experience and how I work.", "design-about", about(DE), False),
}

for _P in [*MORE.values(), *BOTH.values()]:
    _h, _a = _P["home"], _P["about_page"]
    _f = "index.html" if _h == "./" else _h
    PAGES[_f] = (_P, "home", _P["title"], _P["desc"], "" if _h == "./" else _h[:-5], profile_home(_P), True)
    PAGES[_a] = (_P, "about", _P["about_title"], _P["about_desc"], _a[:-5], about(_P), False)

for name, (P, cur, title, desc, path, main, intro) in PAGES.items():
    en = page(P, cur, title, desc, path, main, intro)
    (ROOT / name).write_text(en.replace("@@LANGSW@@", langsw(True, "ar/" + name)))
    a = ar.translate(en, statement(P["statement"]), statement(P["statement_ar"]), None)
    a = a.replace("@@LANGSW@@", langsw(False, "../" + name))
    a = a.replace(f'href="{SITE}{path}">\n<link rel="alternate" hreflang="en"', f'href="{SITE}ar/{path}">\n<link rel="alternate" hreflang="en"', 1)
    a = ar.arabic_whatsapp(a)
    a = re.sub(r'(data-video|poster|data-src)="assets/', r'\1="../assets/', a)
    (ROOT / "ar" / name).write_text(a)
    left = ar.leftovers(a)
    if left:
        print("untranslated in ar/" + name + ":", left)
# the private chooser: an empty page, filled by site.js after the password
for name, lang in (("hub.html", "en"), ("ar/hub.html", "ar")):
    src = (ROOT / lang / "ai.html" if lang == "ar" else ROOT / "ai.html").read_text()
    h = src[: src.index("<body")]
    h = re.sub(r'<link rel="canonical"[^>]*>\n|<link rel="alternate"[^>]*>\n|<meta name="description"[^>]*>\n|<link rel="preload" as="image"[^>]*>\n', "", h)
    h = re.sub(r'<meta (?:property="og:|name="twitter:)[^>]*>\n?', "", h)
    h = re.sub(r"<title>.*?</title>", "<title>يوسف حسين</title>" if lang == "ar" else "<title>Youssef Hussein</title>", h)
    js = re.search(r'<script src="[^"]*site\.js[^"]*"></script>', src).group(0)
    (ROOT / name).write_text(h + f'<body data-palette="home">\n{STAGE}<main class="hub" id="hub"></main>\n{js}\n</body>\n</html>\n')
print("built")
