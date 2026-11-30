#!/usr/bin/env python3
"""Builds the static site into the repository root. Run: python3 src/build.py"""
import json, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
FIELD = [
 ("photo-15.jpg", "Foliar flux measurements on a Toronto street tree"),
 ("photo-17.jpg", "Leaf chamber measurement on an urban green roof"),
 ("photo-03.jpg", "Foliar gas exchange measurements in the forest canopy"),
 ("photo-06.jpg", "Greenhouse gas flux system on a green roof"),
 ("photo-14.jpg", "Soil measurements beneath a street tree in downtown Toronto"),
 ("photo-19.jpg", "Phyllosphere microbiology in the lab"),
]
GALLERY = [
 ("photo-15.jpg", "Street tree flux measurements, Toronto"),
 ("photo-16.jpg", "Chamber and analyzers on a street tree"),
 ("photo-14.jpg", "Soil measurements beneath a street tree"),
 ("photo-18.jpg", "Soil flux chamber at a street tree pit"),
 ("photo-10.jpg", "Field measurements in a Toronto park"),
 ("photo-11.jpg", "Portable gas analyzers in the field"),
 ("photo-20.jpg", "Flux measurement setup in a temperate forest"),
 ("photo-03.jpg", "Canopy access for foliar measurements"),
 ("photo-04.jpg", "Fieldwork in dense forest understory"),
 ("photo-05.jpg", "Stem chamber mounted on a tree trunk"),
 ("photo-17.jpg", "Leaf chamber on a green roof"),
 ("photo-06.jpg", "Green roof flux system"),
 ("photo-02.jpg", "Soil collar on a green roof plot"),
 ("photo-12.jpg", "Leaf chamber in a controlled experiment"),
 ("photo-09.jpg", "Greenhouse measurements"),
 ("photo-13.jpg", "Mesocosm experiment with gas analyzers"),
 ("photo-01.jpg", "Soil sampling in the field"),
 ("photo-19.jpg", "Microbiology work in the lab"),
 ("photo-07.jpg", "Presenting research"),
 ("photo-08.jpg", "Research event at the University of Toronto"),
]
AVATAR = "favicon.svg"
def img(i, w=1280): return "images/" + i
E = html.escape
PUBS = json.loads((SRC / "pubs.json").read_text())

LINKS = [("Google Scholar", "https://scholar.google.com/citations?user=PLimyIoAAAAJ&hl=en"),
 ("ORCID", "https://orcid.org/0000-0002-1003-3602"),
 ("ResearchGate", "https://www.researchgate.net/profile/Md-Karim-133"),
 ("GitHub", "https://github.com/kmrkarim"),
 ("LinkedIn", "https://www.linkedin.com/in/ronykarim/"),
 ("X", "https://x.com/ronykarim2")]
EMAIL = "rezaul.karim@mail.utoronto.ca"
NAV = [("index.html", "Home"), ("research.html", "Research"), ("publications.html", "Publications"),
 ("teaching.html", "Teaching & awards"), ("news.html", "News"), ("gallery.html", "Gallery"), ("contact.html", "Contact")]

def page(fname, title, desc, body, extra_js=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == fname else ""}>{n}</a>' for h, n in NAV)
    links = "".join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in LINKS)
    full = "Rezaul Karim" if fname == "index.html" else f"{title} | Rezaul Karim"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(full)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(full)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://kmrkarim.ca/images/photo-15.jpg">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,500;8..60,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html"><img src="{AVATAR}" alt="" width="36" height="36" style="border:0;border-radius:8px">Rezaul Karim</a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="main" id="nav" aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<div class="cols">
<div><h3>Rezaul Karim, Ph.D.</h3><p>Postdoctoral Researcher<br>John H. Daniels Faculty of Architecture, Landscape, and Design<br>University of Toronto</p></div>
<div><h3>Contact</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a><br>33 Willcocks Street<br>Toronto, ON M5S 3B3, Canada</p></div>
<div><h3>Profiles</h3><ul style="list-style:none;padding:0;margin:0;line-height:2">{links}</ul></div>
</div>
<p class="fine">&copy; <span id="yr">2026</span> Rezaul Karim.</p>
</div></footer>
<script src="site.js"></script>{extra_js}
</body>
</html>
"""

def authors(a):
    return re.sub(r"(Karim, M\. ?R\.)", r'<b class="me">\1</b>', E(a))

def write(name, s): (ROOT / name).write_text(s)

# ---------- HOME ----------
years = sorted({p["y"] for p in PUBS})
first_author = sum(1 for p in PUBS if p["a"].startswith("Karim"))
hero_svg = """<svg viewBox="0 0 460 420" role="img" aria-label="Leaf exchanging methane and nitrous oxide with the air above a flux chamber trace">
<defs><linearGradient id="lf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8fd3a8"/><stop offset="1" stop-color="#3f8f5f"/></linearGradient>
<linearGradient id="lf2" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#2e7a50"/><stop offset="1" stop-color="#5fae7c"/></linearGradient></defs>
<rect x="18" y="300" width="424" height="100" rx="14" fill="#0b2a1f"/>
<path d="M36 372 C 90 370, 120 366, 150 352 S 210 318, 250 330 S 320 346, 360 322 S 410 312, 424 314" fill="none" stroke="#e4572e" stroke-width="3"/>
<path d="M36 384 C 100 382, 150 380, 200 372 S 300 364, 340 360 S 400 356, 424 354" fill="none" stroke="#7fb6e3" stroke-width="3" stroke-dasharray="6 5"/>
<text x="36" y="324" fill="#cfe3d8" font-size="13" font-family="Inter,sans-serif">Chamber trace</text>
<text x="350" y="300" fill="#f39a7d" font-size="13" font-family="Inter,sans-serif" dy="-6">CH&#8324;</text>
<text x="396" y="300" fill="#a9d0ef" font-size="13" font-family="Inter,sans-serif" dy="-6">N&#8322;O</text>
<path d="M230 288 L230 236" stroke="#2b5d44" stroke-width="7" stroke-linecap="round"/>
<path d="M230 240 C 140 230, 96 150, 128 70 C 200 84, 256 140, 230 240 Z" fill="url(#lf)"/>
<path d="M230 240 C 160 196, 140 130, 128 70" fill="none" stroke="#e6f5ec" stroke-width="2" opacity=".8"/>
<path d="M232 236 C 300 230, 350 170, 336 104 C 280 112, 226 160, 232 236 Z" fill="url(#lf2)"/>
<path d="M232 236 C 286 200, 318 150, 336 104" fill="none" stroke="#e6f5ec" stroke-width="2" opacity=".6"/>
<g class="flux"><path d="M150 62 v-30" stroke="#e4572e" stroke-width="4" stroke-linecap="round"/><path d="M140 40 l10 -12 l10 12" fill="none" stroke="#e4572e" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>
<g class="flux d2"><path d="M318 96 v-30" stroke="#7fb6e3" stroke-width="4" stroke-linecap="round"/><path d="M308 74 l10 -12 l10 12" fill="none" stroke="#7fb6e3" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>
<g class="flux d3"><path d="M200 120 v-30" stroke="#e4572e" stroke-width="4" stroke-linecap="round"/><path d="M190 98 l10 -12 l10 12" fill="none" stroke="#e4572e" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>
</svg>"""

recent = sorted(PUBS, key=lambda p: -p["y"])[:4]
def publi(p):
    return (f'<div class="pub"><div><div class="t">{E(p["t"])}</div><div class="a">{authors(p["a"])} ({p["y"]})</div>'
            f'<div class="j">{E(p["j"])}{", " + E(p["v"]) if p["v"] else ""}</div></div>'
            f'<div class="links"><a href="https://doi.org/{E(p["doi"])}" rel="noopener">DOI</a></div></div>')

themes = [
 ("Foliar CH₄ and N₂O exchange", "Leaf-level fluxes of methane and nitrous oxide across tropical and temperate tree species, measured with dynamic leaf chambers and laser spectroscopy, and linked to leaf traits and phyllosphere microbes.", "#e4572e"),
 ("Urban green infrastructure", "Street trees and green roofs as sources and sinks of greenhouse gases, including the Toronto Biochar Street Tree Experiment across more than 200 city trees.", "#3f88c5"),
 ("Biochar and soil processes", "Biochar amendments as a tool to reduce soil CH₄ and N₂O emissions and improve soil conditions in urban, agricultural and degraded forest systems.", "#5fae7c"),
 ("Forests, mangroves and remote sensing", "Carbon, functional traits and resilience in Bangladesh's hill, swamp and mangrove forests and in protected forests worldwide, using field plots, GIS and satellite data.", "#12372a"),
]
theme_html = "".join(f'<div class="theme"><svg class="ic" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="20" fill="{c}" opacity=".15"/><circle cx="22" cy="22" r="8" fill="{c}"/></svg><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d, c in themes)
photos = "".join(f'<figure><img src="{img(i, 900)}" alt="{E(c)}" loading="lazy"><figcaption>{E(c)}</figcaption></figure>' for i, c in FIELD)

NEWS = [
 ("City trees are leaking greenhouse gases, but U of T researchers say there's a fix", "Daniels Faculty News", "April 2026", "https://www.daniels.utoronto.ca/news/mon-apr-27-2026-all-day/city-trees-are-leaking-greenhouse-gases-u-t-researchers-say-theres-fix"),
 ("Forestry students receive Lawson Climate & Sustainability Award", "Daniels Faculty News", "December 2025", "https://www.daniels.utoronto.ca/news/thu-dec-18-2025-all-day/forestry-students-receive-lawson-climate-sustainability-award"),
 ("Meet the Lawson Climate and Sustainability Award recipients for 2025-2026", "Lawson Climate Institute", "2025", "https://lci.utoronto.ca/meet-the-lawson-climate-and-sustainability-award-recipients-for-2025-2026/"),
]
news_html = "".join(f'<li><a href="{u}" rel="noopener"><strong>{E(t)}</strong></a><div class="meta">{E(s)}, {E(d)}</div></li>' for t, s, d, u in NEWS)

home = f"""
<section class="hero"><div class="wrap">
<div>
<h1>Rezaul Karim</h1>
<div class="role">Postdoctoral Researcher, University of Toronto</div>
<p>I study how trees, soils and urban vegetation exchange methane (CH&#8324;) and nitrous oxide (N&#8322;O) with the atmosphere, from tropical forests in Bangladesh to street trees and green roofs in Toronto.</p>
<div class="chips">{"".join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in LINKS[:4])}</div>
<a class="btn" href="publications.html">Publications</a> <a class="btn ghost" href="contact.html">Get in touch</a>
</div>
<div class="fig">{hero_svg}</div>
</div></section>

<section class="band"><div class="wrap">
<div class="stats">
<div><b>{len(PUBS)}</b><span>peer-reviewed publications</span></div>
<div><b>{first_author}</b><span>as first or sole author</span></div>
<div><b>200+</b><span>street trees in the Toronto biochar experiment</span></div>
<div><b>2</b><span>continents of field sites</span></div>
</div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap lead-photo">
<div>
<h2>About</h2>
<p>I am a Postdoctoral Researcher at the John H. Daniels Faculty of Architecture, Landscape, and Design, University of Toronto. I completed my Ph.D. in Forestry (2026) at the Institute of Forestry and Conservation, University of Toronto, in Professor Sean Thomas' lab, where I worked on emissions and sinks of CH&#8324; and N&#8322;O from tree leaves and stems across forests and urban ecosystems.</p>
<p>I hold an M.Sc. (2019) and a B.Sc. (2017) in Forestry and Environmental Science from Shahjalal University of Science and Technology, Bangladesh. From 2020 to 2022 I worked as a research assistant on several projects that led to peer-reviewed publications. My overarching goal is to understand greenhouse gas fluxes in forest and urban ecosystems and to inform climate change mitigation.</p>
</div>
<figure><img src="images/photo-07.jpg" alt="Rezaul Karim presenting research"><figcaption>Presenting research at the University of Toronto</figcaption></figure>
</div></section>

<section class="band soft"><div class="wrap">
<h2>Research themes</h2>
<p class="meta">Four connected lines of work. Details on the <a href="research.html">research page</a>.</p>
<div class="grid4" style="margin-top:22px">{theme_html}</div>
</div></section>

<section class="band"><div class="wrap">
<h2>Research in action</h2>
<div class="photos" style="margin-top:20px">{photos}</div>
</div></section>

<section class="band soft"><div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(420px,100%),1fr));gap:40px">
<div><h2>Recent publications</h2>{"".join(publi(p) for p in recent)}<p style="margin-top:18px"><a href="publications.html">All {len(PUBS)} publications</a></p></div>
<div><h2>News</h2><ul class="ruled">{news_html}</ul></div>
</div></section>
"""
write("index.html", page("index.html", "Home", "Rezaul Karim, Postdoctoral Researcher at the University of Toronto, studies methane and nitrous oxide fluxes from trees, soils and urban vegetation.", home))

# ---------- PUBLICATIONS ----------
pub_body = f"""
<section class="pagehead"><div class="wrap"><h1>Publications</h1><p>{len(PUBS)} journal articles and book chapters, {min(years)} to {max(years)}. Full citation metrics on <a style="color:#fff" href="{LINKS[0][1]}" rel="noopener">Google Scholar</a>.</p></div></section>
<section class="band"><div class="wrap">
<div class="pubtools">
<label for="q" style="position:absolute;left:-9999px">Search publications</label>
<input id="q" type="search" placeholder="Search title, journal or co-author" autocomplete="off">
<div class="years" id="years"></div>
</div>
<div id="topics" style="margin-bottom:8px"></div>
<div id="list"></div>
</div></section>
"""
pub_js = "<script>window.PUBS=" + json.dumps(PUBS, ensure_ascii=False) + ";</script><script src=\"pubs.js\"></script>"
write("publications.html", page("publications.html", "Publications", "Peer-reviewed publications by Rezaul Karim on foliar methane and nitrous oxide fluxes, biochar, urban trees, mangroves and tropical forests.", pub_body, pub_js))

# ---------- RESEARCH ----------
PROJ = [
 ("Ongoing", "Greenhouse gas flux patterns in soils and trees", "Fluxes of methane and nitrous oxide from forest soils and from urban and degraded environments, and from trees and other plants. Work spans tropical and temperate species and asks how leaf traits, light, soil conditions and phyllosphere microbes control leaf-level exchange.", ""),
 ("Ongoing", "Toronto Biochar Street Tree Experiment", "In collaboration with the City of Toronto, the Thomas Lab tests the effects of biochar on City-managed street trees. The study covers the four species most commonly planted on hard-surface sites in Toronto: hackberry (<i>Celtis occidentalis</i>), honey locust (<i>Gleditsia triacanthos</i>), elm (<i>Ulmus</i> spp., mainly <i>U. americana</i> hybrids) and Kentucky coffee tree (<i>Gymnocladus dioicus</i>). The biochar is produced by pyrolysis of wood waste and supplied by industry partners Titan Clean Energy Projects and Haliburton Biochar. With more than 200 street trees in the downtown core, it is the first large-scale designed experiment of biochar effects on street trees globally.", "City of Toronto, Titan Clean Energy Projects, Haliburton Biochar"),
 ("Ongoing", "Haliburton Forest Mega-Plot, Ontario", "A long-term stand-level plot network that supports scientific understanding of temperate forest ecosystems and helps solve applied management problems.", ""),
 ("Previous", "Protecting ecosystems and livelihoods of the Sundarbans", "The Sundarbans, a UNESCO World Heritage Site shared by India and Bangladesh, is the world's largest mangrove forest and supports 7.2 million people. It faces wildfire, storms, erosion, net area loss and pollution. This project analysed the Indian and Bangladesh Sundarbans and compared them with Indonesian mangroves, linking forest and habitat conservation with livelihood improvement through collaboration among experts from Australia, India, Bangladesh and Indonesia.", "Australia, India, Bangladesh, Indonesia"),
 ("Previous", "Combating climate change with biochar in Bangladesh", "Field and laboratory studies of biochar as a soil amendment in degraded managed ecosystems and agricultural systems of northeastern Bangladesh, including effects on soil physicochemical properties, greenhouse gas fluxes, seed germination and early crop growth.", ""),
 ("Previous", "Tree diversity drives carbon dynamics: implications for REDD+ in Bangladesh", "Bangladesh's REDD+ readiness roadmap overlooked soil carbon fluxes and the link between tree species diversity and carbon pools. This study established 100 randomly placed 20 m &times; 20 m plots in Lawachara National Park to measure tree diversity, above-ground tree carbon, soil organic carbon and soil carbon fluxes, and to quantify how carbon enhancement interacts with diversity conservation.", "Lawachara National Park"),
]
proj_html = "".join(f'<article class="proj"><div class="side"><span class="tag{" on" if s == "Ongoing" else ""}">{s}</span>{("<div style=margin-top:10px>" + E(pt) + "</div>") if pt else ""}</div><div><h3>{E(t)}</h3><p>{d}</p></div></article>' for s, t, d, pt in PROJ)
research = f"""
<section class="pagehead"><div class="wrap"><h1>Research</h1><p>Greenhouse gas exchange between vegetation, soils and the atmosphere, from leaf to landscape.</p></div></section>
<section class="band"><div class="wrap">
<div class="grid4" style="margin-bottom:44px">{theme_html}</div>
<h2>Projects</h2>
{proj_html}
<h2 style="margin-top:48px">Methods</h2>
<p>Dynamic leaf and stem chambers (CS-7000), off-axis integrated cavity output spectroscopy (OA-ICOS) and optical feedback cavity enhanced absorption spectroscopy (OF-CEAS) for CH&#8324; and N&#8322;O fluxes; leaf trait and phyllosphere microbial analyses; remote sensing and GIS; and statistical modelling in R, including structural equation models and phylogenetic signal analysis.</p>
</div></section>
"""
write("research.html", page("research.html", "Research", "Research projects on foliar and soil methane and nitrous oxide fluxes, urban street trees, biochar and tropical forests.", research))

# ---------- TEACHING & AWARDS ----------
AW = [
 ("Lawson Climate and Sustainability Award", "2025-26", "Awarded by the University of Toronto's Lawson Climate Institute to support multidisciplinary research aligned with sustainable innovation, climate policy and sustainable finance. Provides funding, professional development and access to the Lawson Climate Scholars network."),
 ("Jeanne F. Goulding Fellowship", "2023, 2025, 2026", "Merit-based fellowship for graduate research in environmental conservation, pollution control and ecology."),
 ("CGCS Graduate Research Award", "2023", "Competitive award from the Centre for Global Change Science, University of Toronto, supporting research training beyond the core degree, including fieldwork, collaborations and conferences."),
 ("SGS Doctoral Base Funding", "2022-2026", "Multi-year doctoral funding from the School of Graduate Studies, University of Toronto, including full tuition coverage."),
]
COURSES = [("Graduate", "Applied Forest Ecology and Silviculture", "FOR3002HF", "~35"), ("Graduate", "Forest Conservation Biology", "FOR3009HS", "~30"),
 ("Undergraduate", "Conservation of Tropical and Sub-tropical Forests", "FOR201H1S", "~210"), ("Undergraduate", "Forest Products in Sustainable Forestry", "FOR300H1S", "~35"),
 ("Undergraduate", "Conservation of Canada's Forests", "FOR200H1F", "~230")]
rows = "".join(f'<tr><td>{E(n)}</td><td>{c}</td><td>{l}</td><td style="text-align:right">{s}</td></tr>' for l, n, c, s in COURSES)
teach = f"""
<section class="pagehead"><div class="wrap"><h1>Teaching &amp; awards</h1><p>Teaching assistant at the University of Toronto since 2023, and research awards and fellowships.</p></div></section>
<section class="band"><div class="wrap">
<h2>Teaching assistant</h2>
<p class="meta">Faculty of Forestry, University of Toronto, January 2023 onward</p>
<div class="scroll"><table class="stack" style="width:100%;border-collapse:collapse;margin:14px 0 18px">
<thead><tr style="text-align:left;border-bottom:2px solid var(--line)"><th style="padding:10px 8px 10px 0">Course</th><th>Code</th><th>Level</th><th style="text-align:right">Class size</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p>Responsibilities: conducting tutorials and laboratory sessions, grading assignments and final examinations, and holding weekly office hours to assist and mentor students.</p>
</div></section>
<section class="band soft"><div class="wrap">
<h2>Awards and fellowships</h2>
<ul class="ruled">{"".join(f'<li><h3 style="margin-bottom:4px">{E(t)}</h3><div class="meta" style="margin-bottom:6px">{E(y)}</div><p style="margin:0">{E(d)}</p></li>' for t, y, d in AW)}</ul>
</div></section>
<style>.stack td{{padding:12px 8px 12px 0;border-bottom:1px solid var(--line)}}</style>
"""
write("teaching.html", page("teaching.html", "Teaching & awards", "Teaching experience and research awards of Rezaul Karim, University of Toronto.", teach))

# ---------- NEWS ----------
newsp = f"""
<section class="pagehead"><div class="wrap"><h1>News</h1><p>Media coverage and announcements.</p></div></section>
<section class="band"><div class="wrap"><ul class="ruled">{news_html}</ul></div></section>
"""
write("news.html", page("news.html", "News", "News and media coverage of Rezaul Karim's research.", newsp))

# ---------- GALLERY ----------
gal = "".join(f'<button type="button" data-i="{n}" aria-label="Open photo: {E(c)}"><img src="{img(i)}" data-full="{img(i)}" alt="{E(c)}" loading="lazy"></button>' for n, (i, c) in enumerate(GALLERY))
galp = f"""
<section class="pagehead"><div class="wrap"><h1>Gallery</h1><p>Fieldwork, experiments and events.</p></div></section>
<section class="band"><div class="wrap"><div class="gallery" id="gallery">{gal}</div></div></section>
<div class="lightbox" id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><img alt=""><button class="lb-close" aria-label="Close">&times;</button><button class="lb-prev" aria-label="Previous">&#8249;</button><button class="lb-next" aria-label="Next">&#8250;</button></div>
"""
write("gallery.html", page("gallery.html", "Gallery", "Photographs from fieldwork and experiments.", galp))

# ---------- CONTACT ----------
contact = f"""
<section class="pagehead"><div class="wrap"><h1>Contact</h1><p>For collaboration, data requests or student inquiries.</p></div></section>
<section class="band"><div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:40px">
<div><h2>Email</h2><p><a href="mailto:{EMAIL}" style="font-size:19px">{EMAIL}</a></p>
<h2 style="margin-top:28px">Address</h2><p>John H. Daniels Faculty of Architecture, Landscape, and Design<br>University of Toronto<br>33 Willcocks Street<br>Toronto, ON M5S 3B3, Canada</p></div>
<div><h2>Profiles</h2><ul class="ruled">{"".join(f'<li><a href="{u}" rel="noopener"><strong>{n}</strong></a></li>' for n, u in LINKS)}</ul></div>
</div></section>
"""
write("contact.html", page("contact.html", "Contact", "Contact Rezaul Karim, University of Toronto.", contact))

write("404.html", page("404.html", "Page not found", "Page not found.", '<section class="pagehead"><div class="wrap"><h1>Page not found</h1><p>Return to the <a style="color:#fff" href="index.html">home page</a>.</p></div></section>'))
print("built", len(PUBS), "pubs,", len(GALLERY), "gallery photos")
