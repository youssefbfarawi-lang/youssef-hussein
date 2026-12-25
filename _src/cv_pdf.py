"""Prints one A4 CV per profile into assets/. Needs Playwright (npm) and @fontsource/unbounded.
Usage: UNB=/path/to/unbounded-latin-400-normal.woff2 python3 _src/cv_pdf.py"""
import os, subprocess, tempfile
from pathlib import Path
from profiles import PROFILES
from profiles_more import MORE
from profile_both import BOTH

ROOT = Path(__file__).resolve().parent.parent
F = (ROOT / "assets/fonts").as_uri()
LINKS = {"Instagram": "instagram.com/youssefhussein.ai", "Facebook": "facebook.com/youssefhusseinai",
         "LinkedIn": "linkedin.com/in/youssef-hussein-", "Behance": "behance.net/Youssef_Hussein"}
SOFT = ["Creative Thinking", "Attention to Detail", "Time Management", "Problem Solving", "Teamwork", "Open to Feedback",
        "Effective Communication", "Negotiation", "Flexibility"]
LANGS = [("Arabic", "Native", 100), ("English", "Intermediate", 62), ("German", "Beginner", 25)]
CSS = """@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;width:210mm;height:297mm;display:grid;grid-template-columns:66mm 1fr;font:400 10.4pt/1.5 Sat;color:#2b2d3a;-webkit-print-color-adjust:exact}
h1{font:400 25pt/1.1 Unb;letter-spacing:-1.2pt;margin:0;color:#0c0d16}h3{display:flex;align-items:center;gap:10px;font:400 11.5pt/1.2 Unb;letter-spacing:-.4pt;margin:0 0 9px;color:#0c0d16}
h3::after{content:"";flex:1;height:1px;background:#d9dbe6}a{color:inherit;text-decoration:none}aside{background:#0c0d1c;color:#fff;padding:12mm 9mm;display:flex;flex-direction:column;gap:9mm}
aside h3{color:#fff}aside h3::after{background:#34364d}aside img{width:36mm;height:36mm;border-radius:50%;border:2.5px solid #3055fc}aside p{margin:0 0 7px;font-size:9pt;letter-spacing:-.1pt;line-height:1.4;overflow-wrap:anywhere}aside small{display:block;font-size:8pt;color:#a9adc6}
.pill{display:flex;flex-wrap:wrap;gap:5px}.pill span{border:1px solid #464961;border-radius:20px;padding:2px 9px;font-size:8.6pt}.l{display:flex;justify-content:space-between;font-size:9.6pt}.l small{font-size:8.4pt}.b{height:3px;background:#34364d;margin:3px 0 9px}.b i{display:block;height:100%;background:#3055fc}
main{padding:13mm 12mm 10mm 11mm;display:flex;flex-direction:column;gap:GAP}.role{font:700 10.5pt Sat;color:#3055fc;margin-top:6px}main p{margin:0}.lead{font-weight:700;color:#0c0d16;margin-bottom:4px}
.t{display:grid;grid-template-columns:37mm 1fr;gap:6px;padding:PAD 0;border-bottom:1px solid #eceef4}.t:last-child{border:0}.t span{color:#6b6f85;font-size:9.4pt}.t b{color:#0c0d16}ul{margin:0;padding-left:15px}li{margin-bottom:4px}li::marker{color:#3055fc}"""


def html(P):
    C = P["cv"]
    roomy = len(C["time"]) + len(C["skills"]) < 12
    css = CSS.replace("GAP", "10mm" if roomy else "5.2mm").replace("PAD", "7px" if roomy else "2.5px") + ("" if roomy else "main{padding-top:11mm;padding-bottom:6mm}ul{columns:2;column-gap:22px}li{break-inside:avoid}")
    train = " &amp; training" if any(x[0] == "study" for x in C["time"]) else ""
    exp = f'<section><h3>Experience{train}</h3>' + "".join(f'<div class="t"><span>{w}</span><div><b>{b}</b> · {t}</div></div>' for _, w, b, t in C["time"]) + "</section>" if C["time"] else ""
    find = "".join(f'<p><b>{n}</b><br><a href="https://{LINKS[n]}">{LINKS[n]}</a></p>' for n in P["social"] if n in LINKS)
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>Youssef Hussein | {P["role"]}</title><style>
@font-face{{font-family:Unb;src:url({Path(os.environ["UNB"]).as_uri()})}}@font-face{{font-family:Sat;src:url({F}/satoshi-400.woff2)}}@font-face{{font-family:Sat;font-weight:700;src:url({F}/satoshi-700.woff2)}}{css}</style>
<aside><img src="{(ROOT / 'assets/img/avatar.jpg').as_uri()}">
<div><h3>Contact</h3><p><small>Phone</small><a href="tel:+201007249310">+20 100 724 9310</a></p><p><small>Email</small><a href="mailto:youssefbfarawi@gmail.com">youssefbfarawi@gmail.com</a></p><p><small>Location</small>Nasr City, Cairo</p></div>
<div><h3>Find me</h3><p><b>Portfolio</b><br><a href="https://{C["site"]}">{C["site"]}</a></p>{find}</div>
<div><h3>Soft skills</h3><div class="pill">{"".join(f"<span>{x}</span>" for x in SOFT)}</div></div>
<div><h3>Languages</h3>{"".join(f'<div class="l"><b>{a}</b><small>{b}</small></div><div class="b"><i style="width:{w}%"></i></div>' for a, b, w in LANGS)}</div></aside>
<main><header><h1>Youssef Hussein</h1><div class="role">{P["role"]}</div></header>
<section><h3>About me</h3><p class="lead">{C["lead"]}</p><p>{C["about"]}</p></section>
{exp}
<section><h3>Technical skills</h3><ul>{"".join(f"<li>{x}</li>" for x in C["skills"])}</ul></section>
<section><h3>Education</h3><p class="lead">Modern University for Technology and Information (MTI)</p><p>Faculty of Mass Communication · New Media · Expected graduation: 2026</p></section>
<section><h3>Courses</h3><p>{" · ".join(C["courses"])}</p></section></main></html>"""


for P in {**PROFILES, **MORE, **BOTH}.values():
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(html(P))
    out = ROOT / "assets" / P["cv"]["file"]
    subprocess.run(["node", "-e", "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});"
        "const p=await b.newPage();await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);"
        "await p.pdf({path:process.argv[2],preferCSSPageSize:true,printBackground:true});await b.close()})()", f.name, str(out)], check=True)
    os.unlink(f.name)
    print(out.name)
