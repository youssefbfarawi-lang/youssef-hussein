"""Builds the site pages from the saved templates in this folder.

Pages: index.html (hub with two doors), ai.html, design.html, about.html,
and their Arabic versions under ar/. Run from the repo root:  python3 _src/build.py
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


def nav(cur):
    items = [("index", "./", "Home"), ("ai", "ai.html", "AI Ads"), ("design", "design.html", "Design"),
             ("about", "about.html", "About"), ("faq", "./#faq", "FAQs")]
    links = "\n    ".join(
        f'<a href="{h}"{" aria-current=\"page\"" if k == cur else ""}>{t}</a>' for k, h, t in items)
    dot = '<span class="dot-arrow"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9"/></svg></span>'
    return f'''<header class="nav">
  <a class="logo" href="./" aria-label="Youssef Hussein, home"><img src="assets/img/logo.png" alt="يوسف حسين" width="66" height="66"></a>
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
    h = re.sub(r'assets/site\.css\?v=\w+', f"assets/site.css?v={ver('assets/site.css')}", h)
    return h


def page(cur, title, desc, path, main, intro=False):
    body = (f'<body data-palette="{"about" if cur == "about" else "home"}">\n' + (INTRO if intro else "") + STAGE
            + nav(cur) + "\n" + main + "\n" + CV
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
        name = re.search(r"<h3>(.*?)</h3>", c).group(1).replace("&amp;", "&")
        c = c.replace("<article ", "<a ", 1).replace("</article>", "</a>")
        c = c.replace('class="card svc', 'class="card svc link', 1)
        c = c.replace("<a class", f'<a href="{wa("Hi Youssef, I am interested in " + name)}" {EXT} class', 1)
        c = c.replace("</ul>", f'</ul>\n      <span class="svc-go">Ask about this <span class="arr">{ARROW}</span></span>', 1)
        out.append(c)
    return f'<div class="svc-grid n{len(out)}">{"".join(out)}</div>'


def work_grid(kind, items, link, link_label):
    cells = "".join(
        f'<a class="wk {kind} rv" style="--rd:{i * 0.06:.2f}s" href="{link}" {EXT} data-slot="{kind}-{i + 1}">'
        f'<span class="wk-media"><span class="wk-glow"></span><span class="wk-play" aria-hidden="true">{ARROW}</span></span>'
        f'<span class="wk-cap"><b>{t}</b><small>{link_label}</small></span></a>'
        for i, t in enumerate(items))
    return f'<div class="wk-grid {kind}">{cells}</div>'


PLAY = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.4-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z"/></svg>'

# AI work: (file stem, orientation, product, type)
AI_WORK = [
    ("ai-skincare", "h", "Luxury skincare", "AI video ad"),
    ("ai-earbuds", "h", "Wireless earbuds", "AI video ad"),
    ("ai-perfume", "v", "Arabian perfume", "AI video ad"),
    ("ai-oud-perfume", "v", "Oud perfume", "AI video ad"),
    ("ai-soda", "v", "Soda drink", "AI video ad"),
    ("ai-headphones", "v", "Headphones", "AI video ad"),
    ("ai-ugc-app", "v", "Health app", "AI UGC ad"),
    ("ai-mascara", "v", "Luxury mascara", "AI video ad"),
    ("ai-ugc-tumbler", "v", "Tumbler cup", "AI UGC ad"),
    ("ai-mouse", "v", "Gaming mouse", "AI video ad"),
]


def video_grid(items):
    def cell(i, stem, o, title, kind):
        return (f'<button class="wk vid {o} rv" style="--rd:{(i % 4) * 0.06:.2f}s" type="button" data-video="assets/work/{stem}.mp4" data-title="{title}" aria-label="{title}, {kind}">'
                f'<span class="wk-media"><video muted loop playsinline preload="none" poster="assets/work/{stem}.jpg" data-src="assets/work/{stem}.mp4"></video>'
                f'<span class="wk-play" aria-hidden="true">{PLAY}</span></span>'
                f'<span class="wk-cap"><b>{title}</b><small>{kind}</small></span></button>')
    hs = [x for x in items if x[1] == "h"]
    vs = [x for x in items if x[1] == "v"]
    h = "".join(cell(i, *x) for i, x in enumerate(hs))
    v = "".join(cell(i, *x) for i, x in enumerate(vs))
    return f'<div class="wk-videos"><div class="wk-row-h">{h}</div><div class="wk-row-v">{v}</div></div>'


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
    cells = "".join(
        f'<a class="wk dz rv" style="--rd:{(i % 3) * 0.06:.2f}s" href="{u}" {EXT}>'
        f'<span class="wk-media"><img src="{BE_IMG}{img}" alt="{t}" width="808" height="632" loading="lazy" decoding="async">'
        f'<span class="dz-go"><span>View on Behance</span><span class="arr">{ARROW}</span></span></span>'
        f'<span class="wk-cap"><b>{t}</b><small>{k}</small></span></a>'
        for i, (u, img, t, k) in enumerate(items))
    return f'<div class="dz-grid">{cells}</div>'


def chips(items):
    return '<div class="skills tools">' + "".join(
        f'<span data-split style="--sd:{i * 0.03:.2f}s">{t}</span>' for i, t in enumerate(items)) + "</div>"


def page_hero(kind, eyebrow, title, lede, primary_text, primary_href, secondary_text):
    g = "" if kind == "ai" else " m"
    return f'''<section class="phero gut {kind}" id="top">
  <div class="stars"></div>
  <span class="eyebrow rv" style="--rb:6px">{eyebrow}</span>
  <h1 class="phero-t" data-split>{title}</h1>
  <p class="lede" data-words style="--sd:.4s">{lede}</p>
  <div class="cta-row rv" style="--rd:.7s"><a class="gbtn{g}" href="{primary_href}" {EXT}><span class="halo"></span>{primary_text}</a><a class="obtn" href="#work">{secondary_text}</a></div>
</section>'''


# ---------- hub home ----------
DOORS = f'''<div class="doors rv" style="--rd:.8s">
    <a class="door ai" href="ai.html"><span class="door-bg" aria-hidden="true"></span>
      <span class="door-k">01 · AI production</span>
      <span class="door-t">AI Ads</span>
      <span class="door-p">Video ads, UGC ads and product photos made with AI.</span>
      <span class="door-go">See AI work <span class="arr">{ARROW}</span></span></a>
    <a class="door design" href="design.html"><span class="door-bg" aria-hidden="true"></span>
      <span class="door-k">02 · Design</span>
      <span class="door-t">Graphic Design</span>
      <span class="door-p">Social media designs, brand identities and logos.</span>
      <span class="door-go">See design work <span class="arr">{ARROW}</span></span></a>
  </div>
  <button class="cv-link rv" style="--rd:1s" type="button" data-cv aria-haspopup="dialog">My CV</button>'''

hero = re.sub(r'<div class="cta-row rv".*?</div>\n', DOORS + "\n", HERO, count=1, flags=re.S)
home_main = "<main>\n" + "\n".join([hero, STATEMENT, STATS, EXPERIENCE, FAQ, CTA, FOOTER]) + "\n</main>"

# ---------- AI page ----------
ai_cards = [c for c in SVC_CARDS if " ai " in c[:40] or "svc ai" in c[:40]]
ai_main = "<main>\n" + "\n".join([
    page_hero("ai", "AI Ads", "Ads that stop the scroll",
              "Cinematic product ads, UGC-style ads and product photos, made with AI from your real product photos.",
              "Start a project", wa("Hi Youssef, I want an AI ad for my product"), "See the work"),
    f'<section class="block gut" id="work"><div class="wrap">\n  {eyebrow_head("Selected work", "Recent AI ads")}\n  '
    + video_grid(AI_WORK)
    + f'\n  <div class="wk-more rv"><a class="more-btn ai" href="{INSTA}" {EXT}><span class="mb-ic"><svg width="18" height="18" viewBox="0 0 256 256" fill="none" stroke="currentColor" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"><circle cx="128" cy="128" r="40"/><rect x="32" y="32" width="192" height="192" rx="48"/><circle cx="180" cy="76" r="6" fill="currentColor"/></svg></span><span class="mb-t">More on Instagram</span><span class="arr">{ARROW}</span></a></div>\n</div></section>',
    f'<section class="block gut svc-sec" id="services"><div class="wrap">\n  {eyebrow_head("Services", "What I can make for you", "Pick a service and send me a message. I reply on WhatsApp.")}\n  {service_cards(ai_cards, "ai")}\n</div></section>',
    f'<section class="block gut" id="tools"><div class="wrap">\n  <h2 class="h-sec" data-split data-sb>AI tools I use</h2>\n  '
    + chips(["Higgsfield", "Magnific", "Google Flow", "Nano Banana Pro", "Seedance 2.0", "Kling", "Seedream", "Midjourney", "Adobe Premiere Pro"]) + "\n</div></section>",
    CTA, FOOTER]) + "\n</main>"

# ---------- Design page ----------
design_cards = [c for c in SVC_CARDS if "svc design" in c[:45]]
design_cards.append(design_cards[-1]
    .replace("Brand Identity &amp; Logos", "Print Design")
    .replace("Clean, timeless logos and visual identities that stay consistent everywhere, from print to screen.",
             "Company folders, business cards, flyers and menus, ready for print.")
    .replace("<li>Logos</li><li>Brand guides</li><li>Print</li>", "<li>Folders</li><li>Business cards</li><li>Flyers</li>"))
design_main = "<main>\n" + "\n".join([
    page_hero("design", "Graphic Design", "Designs that make brands look the part",
              "Social media designs, brand identities and print, built on three years of design work.",
              "Start a project", wa("Hi Youssef, I need a design for my brand"), "See the work"),
    f'<section class="block gut" id="work"><div class="wrap">\n  {eyebrow_head("Selected work", "Recent design work")}\n  '
    + design_grid(DESIGN_WORK)
    + f'\n  <div class="wk-more rv"><a class="more-btn design" href="{BEHANCE}" {EXT}><span class="mb-ic"><svg width="18" height="18" viewBox="0 0 256 256" fill="none" stroke="currentColor" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"><path d="M160 80h56M24 72h68a32 32 0 0 1 0 64H24zM24 136h80a32 32 0 0 1 0 64H24zM152 160h80a40 40 0 1 0-12 28.6"/></svg></span><span class="mb-t">More on Behance</span><span class="arr">{ARROW}</span></a></div>\n</div></section>',
    f'<section class="block gut svc-sec" id="services"><div class="wrap">\n  {eyebrow_head("Services", "What I can design for you", "Pick a service and send me a message. I reply on WhatsApp.")}\n  {service_cards(design_cards, "design")}\n</div></section>',
    f'<section class="block gut" id="tools"><div class="wrap">\n  <h2 class="h-sec" data-split data-sb>Design tools I use</h2>\n  '
    + chips(["Adobe Photoshop", "Adobe Illustrator", "Adobe InDesign", "Adobe After Effects"]) + "\n</div></section>",
    CTA, FOOTER]) + "\n</main>"

# ---------- About ----------
about_main = ABOUT_MAIN

PAGES = {
    "index.html": ("index", "Youssef Hussein", "AI ads creator and graphic designer: AI video ads, AI UGC ads, AI product photography, social media design and branding.", "", home_main, True),
    "ai.html": ("ai", "AI Ads | Youssef Hussein", "AI video ads, AI UGC ads and AI product photography made from your real product photos.", "ai", ai_main, False),
    "design.html": ("design", "Graphic Design | Youssef Hussein", "Social media design, brand identity, logos and print design by Youssef Hussein.", "design", design_main, False),
    "about.html": ("about", "About Youssef Hussein", "Youssef Hussein, AI ads creator and graphic designer based in Egypt: profile, experience and how I work.", "about", about_main, False),
}

for name, (cur, title, desc, path, main, intro) in PAGES.items():
    en = page(cur, title, desc, path, main, intro)
    (ROOT / name).write_text(en.replace("@@LANGSW@@", langsw(True, "ar/" + name)))
    a = ar.translate(en, STATEMENT, STATEMENT_AR, None)
    a = a.replace("@@LANGSW@@", langsw(False, "../" + name))
    a = a.replace(f'href="{SITE}{path}">\n<link rel="alternate" hreflang="en"', f'href="{SITE}ar/{path}">\n<link rel="alternate" hreflang="en"', 1)
    a = ar.arabic_whatsapp(a)
    a = re.sub(r'(data-video|poster|data-src)="assets/', r'\1="../assets/', a)
    (ROOT / "ar" / name).write_text(a)
    left = ar.leftovers(a)
    if left:
        print("untranslated in ar/" + name + ":", left)
print("built")
