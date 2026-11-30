#!/usr/bin/env python3
"""Builds the page shells. Content lives in data/*.json and is edited with Pages CMS
(https://app.pagescms.org); the pages read those files in the browser, so content edits
need no build. Run this only after changing layout: python3 src/build.py"""
import hashlib, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from hero import hero_svg

NAV = [("index.html", "Home"), ("research.html", "Research"), ("publications.html", "Publications"),
       ("teaching.html", "Teaching & awards"), ("news.html", "News"), ("gallery.html", "Gallery"), ("contact.html", "Contact")]


def V(f): return hashlib.md5((ROOT / f).read_bytes()).hexdigest()[:8]


def page(fname, title, desc, body):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == fname else ""}>{n}</a>' for h, n in NAV)
    full = "Rezaul Karim" if fname == "index.html" else f"{title} | Rezaul Karim"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://kmrkarim.ca/images/about.jpg">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,500;8..60,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={V('style.css')}">
</head>
<body data-page="{fname[:-5]}">
<header class="top"><div class="wrap">
<a class="brand" href="index.html"><img src="images/avatar.jpg" alt="" width="36" height="36" data-bind="avatar">Rezaul Karim</a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="main" id="nav" aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<div class="cols">
<div><h3 data-bind="name">Rezaul Karim</h3><p data-bind="title"></p></div>
<div><h3>Contact</h3><p><a data-bind="email-link"></a><br><span data-bind="address" style="white-space:pre-line"></span></p></div>
<div><h3>Profiles</h3><ul id="footer-links" style="list-style:none;padding:0;margin:0;line-height:2"></ul></div>
</div>
<p class="fine">&copy; <span id="yr">2026</span> Rezaul Karim.</p>
</div></footer>
<script src="site.js?v={V('site.js')}"></script>
</body>
</html>
"""


def head(t, sub_id):
    return f'<section class="pagehead"><div class="wrap"><h1>{t}</h1><p id="{sub_id}"></p></div></section>'


PAGES = {
 "index.html": ("Home", "Rezaul Karim, Postdoctoral Researcher at the University of Toronto, studies methane and nitrous oxide fluxes from trees, soils and urban vegetation.", f"""
<section class="hero"><div class="wrap">
<div>
<h1 data-bind="name">Rezaul Karim</h1>
<div class="role" data-bind="title"></div>
<p data-bind="tagline"></p>
<div class="chips" id="hero-links"></div>
<a class="btn" href="publications.html">Publications</a> <a class="btn ghost" href="contact.html">Get in touch</a>
</div>
<div class="fig">{hero_svg()}</div>
</div></section>
<section class="band"><div class="wrap"><div class="stats" id="stats"></div></div></section>
<section class="band" style="padding-top:0"><div class="wrap lead-photo">
<div><h2>About</h2><div id="about"></div></div>
<figure><img id="about-photo" alt="Portrait of Rezaul Karim" style="aspect-ratio:4/3;object-position:center 30%"></figure>
</div></section>
<section class="band soft"><div class="wrap">
<h2>Research themes</h2>
<p class="meta">Details on the <a href="research.html">research page</a>.</p>
<div class="grid4" id="themes" style="margin-top:22px"></div>
</div></section>
<section class="band"><div class="wrap"><h2>Research in action</h2><div class="photos" id="field" style="margin-top:20px"></div></div></section>
<section class="band soft"><div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(420px,100%),1fr));gap:40px">
<div><h2>Recent publications</h2><div id="recent"></div><p style="margin-top:18px"><a href="publications.html" id="all-pubs">All publications</a></p></div>
<div><h2>News</h2><ul class="ruled" id="news"></ul></div>
</div></section>"""),
 "publications.html": ("Publications", "Peer-reviewed publications by Rezaul Karim on foliar methane and nitrous oxide fluxes, biochar, urban trees, mangroves and tropical forests.",
  head("Publications", "pub-sub") + """
<section class="band"><div class="wrap">
<div class="pubtools">
<label for="q" style="position:absolute;left:-9999px">Search publications</label>
<input id="q" type="search" placeholder="Search title, journal or co-author" autocomplete="off">
<div class="years" id="years"></div>
</div>
<div id="topics" style="margin-bottom:8px"></div>
<div id="list"></div>
</div></section>"""),
 "research.html": ("Research", "Research projects on foliar and soil methane and nitrous oxide fluxes, urban street trees, biochar and tropical forests.",
  head("Research", "research-sub") + """
<section class="band"><div class="wrap">
<div class="grid4" id="themes" style="margin-bottom:44px"></div>
<h2>Projects</h2><div id="projects"></div>
<h2 style="margin-top:48px">Methods</h2><p data-bind="methods"></p>
</div></section>"""),
 "teaching.html": ("Teaching & awards", "Teaching experience and research awards of Rezaul Karim, University of Toronto.",
  head("Teaching &amp; awards", "teach-sub") + """
<section class="band"><div class="wrap">
<h2 id="t-role">Teaching</h2><p class="meta" id="t-meta"></p>
<div class="scroll"><table class="stack" style="width:100%;border-collapse:collapse;margin:14px 0 18px">
<thead><tr style="text-align:left;border-bottom:2px solid var(--line)"><th style="padding:10px 8px 10px 0">Course</th><th>Code</th><th>Level</th><th style="text-align:right">Class size</th></tr></thead>
<tbody id="courses"></tbody></table></div>
<p id="t-resp"></p>
</div></section>
<section class="band soft"><div class="wrap"><h2>Awards and fellowships</h2><ul class="ruled" id="awards"></ul></div></section>"""),
 "news.html": ("News", "News and media coverage of Rezaul Karim's research.",
  head("News", "news-sub") + '<section class="band"><div class="wrap"><ul class="ruled" id="news"></ul></div></section>'),
 "gallery.html": ("Gallery", "Photographs from fieldwork and experiments.",
  head("Gallery", "gal-sub") + """
<section class="band"><div class="wrap"><div class="gallery" id="gallery"></div></div></section>
<div class="lightbox" id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><img alt=""><button class="lb-close" aria-label="Close">&times;</button><button class="lb-prev" aria-label="Previous">&#8249;</button><button class="lb-next" aria-label="Next">&#8250;</button></div>"""),
 "contact.html": ("Contact", "Contact Rezaul Karim, University of Toronto.",
  head("Contact", "contact-sub") + """
<section class="band"><div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:40px">
<div><h2>Email</h2><p><a data-bind="email-link" style="font-size:19px"></a></p>
<h2 style="margin-top:28px">Address</h2><p data-bind="address" style="white-space:pre-line"></p></div>
<div><h2>Profiles</h2><ul class="ruled" id="contact-links"></ul></div>
</div></section>"""),
 "404.html": ("Page not found", "Page not found.", '<section class="pagehead"><div class="wrap"><h1>Page not found</h1><p>Return to the <a style="color:#fff" href="index.html">home page</a>.</p></div></section>'),
}

for f, (t, d, b) in PAGES.items():
    (ROOT / f).write_text(page(f, t, d, b))
print("built", len(PAGES), "page shells")
