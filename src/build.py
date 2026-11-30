#!/usr/bin/env python3
"""Builds the static site into the repository root. Run: python3 src/build.py"""
import json, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
G = "https://lh7-us.googleusercontent.com/sitesv-images-rt/"
AVATAR = G + "APXyLQdt7AZmspLp9owtACZQ4pgpLKBsXUIcaLJvNJKh3VZZV0_0qp6n8cIddgG_1MXZxwumSUvkf9l5Gy-ihuwkCKmMn6b1MCaOqE1QP4HgXSHGlDdf5m0aE0gIt1oF0iiM2V4fwEo0p800nav2WhznlvEVklNWPXEeWPzqh2hYh3BDybW_Jk-MzZF5ziTyFBY=w16383"
FIELD = [
 ("APXyLQc4LlCQLfLkHBdDIwSp8QT9imULHsbflxFOEG59KFPbOiUN_wNZsBWxEjoLDus9GbSUKkD5hn5fZ38VvzOx_f_D3C1KQziibL2XhJ5VtYUq7qgkghHo9HhWXGjb4AboXqRl1xrAICOXsCFJdVv0Ub68PD-dGyEKktHv8ZLzhPYzyyZLy_dimFSxt2FYIytAAUJaa6c9y73dmMJykx2CxtTf_QhRJtdpmHtcb64iSDU", "Measuring foliar and soil CH₄ and N₂O fluxes from street trees in downtown Toronto (Toronto Biochar Street Tree Experiment)"),
 ("APXyLQcBcgzHlh0r1h-yxX1UL9iGTNYIqf3RWXXxSaacgPpesmWPGe1AOS1OlDmv6krEs8ExIbOHyJyoXKEo2Jec2-G4DW398EljeDNX5oncOAM-VYG5dElp__-GbAfy63Zg1gBjCKZWFtVdst1v_OLNH_gbHppbHMi625HALuX5SiqZ2JAVTKK2NPVLHgpFXtztLGM7QO43jS_pdtD33Kg19ByntM8AdV_94O3RAUTgBkA", "Foliar gas exchange in temperate trees, Downsview Park, Ontario"),
 ("APXyLQens7pSuMclra9jWnt51U0l2G3EPhESlVFoB4r7CuqJXYyWonyEU3REOht3oIgCRsHciGE7v-tZRdV4nlhkqq8rcDDMwc2zPIeww1ra1IWgQo9teDZtags1R45o8N915OHF-7krTURmT1ELZIXOVYLUFW2J61bb_r_Ai7HZITwULEwRA6S0_l7ADSG2pp1UDae9KmlGuP33otR-uCPCnf7asvwRDJl2PjO_Tf2GNfE", "Greenhouse light-response experiment for foliar CH₄ and N₂O emissions"),
 ("APXyLQcY2A-rj-41Sa2Y5KOgcsl2ZOcVALyA02QKtnrP4cdfjaHgjc4u-km-Hsg86cpVtzGRGWBU3cacGqcdBDm4a0xoFHSM68wtft13IKYYQ_WDvR5DRa4odUe-c6i1g2D1XAmovR1Txuzrud6EneunvRzWJfk91AOe_6GnIFtHZHByRz8Qlk9OAl_HEJEHlXXd7KpWI8dl1PHoyNPF79AKLjJeDNWJaWIy7X0Z3jYUNgs", "Foliar gas exchange in tropical trees, Lawachara National Park, Bangladesh"),
 ("APXyLQf8db9aYVuac5aajFgmAcJ_meEw6LDzoDbd2UkI6aHBCHLPsGVHe0I9sHmfonoWzauPz2s1Y1MdO4VjbHyorZlC6FbDkY1PZRLdWUJwTsdpb52sq0G27gmjLX-_WVO4WZKhH_4fdtoXzzSmKK8EXq1hwaKhhrbQC1tPgeQstFVY52hsjEYkiLekXmNlNKuAlP9_0389wbpNzSmI8RR9dQ4P5F8BdlKgmVUCMA", "Soil GHG exchange in deep tropical soils, Lawachara, Bangladesh"),
]
GALLERY = """APXyLQfX4OSxGGKBNAYg7CqQyQvI4lYtFtHy19xIkwU6QahAh1sajKZ-CbHYeiVX4F3VA8PDN5DXpBxLjGRJPMUyQMhUbwfl8nA_kNczI8FF5rY9ERxqyYiGyWQCG_zhyEXLahJGtTqWWXR4qJFo7GoYrpOdf8TwYN8OkOKFmlfTNO5qD-qIOI-JT83-nPXbDYOZxTbM4faCQDXSs2wafnElWSwB_zZ8FPiKxd-8wa_-Jn4
APXyLQcJIAA_OmZ4yHhXyclZzNaX1GEcRHcI2WJu_0Fa1JzW7xY2JVqzLEfRvoFBA-V7vb4Ah36wuZdqdROUvU80y-o-MkpED6wHPqFylmhve0hMGLDksNzEtxO1AqRLjcE2BbjZ3tLYLqK9r8BPk6ezPsvbxgbORjUjqO6XbhxAo8sONw-MRkZSd4VJ1eIzPmV7pYM89S7fzE9rd30TPrL9IagIt8vSa_hcap-hEKAkbyk
APXyLQfucouTojVzgLAKLvQCa-Vl2_o3AOJJZgJQUBHfPl-ugTIEErR4vNwOPh6zAhC6DM4t-d0OtaB1ov-ZmX3HYTSK9Ne_l_TrbJa3pmpnDWn4cP23wD6H-PbFJXp97OMUgcHsyp-jGkeoLF0A5rYBB3XVkf-yJ0qnTowd3HyzllN6tAaOlGBE033_GuhT-zHiMx0bbdLIP2aU1A7SvL423U7JX1qktcEt4DqeOnyLwgs
APXyLQfkzmjXFUH6J-UfdEFnvnEI6XniK9uinj8AXTbvbTMr3F9hJ12WhDPgmnK9siVnvxP45rribKfufyXN-0uI-EPNOGpr4e7W7QtVLcaktC4D6dbCJpXsdRmbpiCNYVLroVReDEe675xx5SA4g8usdcxGlsiWsLL-ByLWZ73g-DT4_El6K3D0dBy8V3dZfY64wYrjfNJP_hswE2kTrzXhjyLLxrA3IwGJs7g7HmG6KU4
APXyLQfCnPgicJm05JoVOjR_fXFjDjft6gzbqb8C8BRac-z8MB6Gm3dDJpz4JOg7Wo2V4UyM8oXlVJrbTU5v4cdI3DVKyDZHMQntLHGFBaRR_FDMQAIMk5stTW-eGF9TYpxd4eVZ4A_qH7qgpNm-sST_Qpug1Shw31KfRgQWvSvDRIG5B7cAXc30rZAE5X4v3HIpzeSo-88o2TnUNZct2JlsY6uJ--jx9gUsccN_D1VH
APXyLQegdaBTCOkmawdBZOwR1RPRERo2VRdKJnOROP14jnVz86zVBAlox1y5o0l5YO3Wa7KJzv69oBpdevqXfteSpEUIshYOHnzScwKNHBTYpSG0SArSBGu-1lNgbG8vMxy1NyljXomcBtEwF8hxBi76tx9YqNl4xWEG1-KVd-QCOOerYgYKtLByrTJ379Zt-_gvvzlcL2Oku3bPyu9DIdh1MqgvfCI3mPIpJ7TVE5ri
APXyLQcxy66SrefkKESI73_LMxpqp68pYrm-8xktwV6Mo-zLBTNBujJ15Tr7FI_v97L1nXC0Zi4NxFtNVhQsDAd5ImQ8mxsf-IMvqcL0NxCofOidc7ZUaQzDt6LA-LsAyD4zh5i-Z2N7erNWc2U8YfhMsGh8IGoGWqbtSza359EOE_RDeBQOWhBgCmfw2dMjobWbz52537xNTd3Lm1jRVeTDWjfdiZaPb0gydHpI0F97rA4
APXyLQcLi9QLYl7zXYhbF2Q_4gELIfBRAgBh8sIR-bTcFdDU6DU-n51wT6kTG3DAOlA7by6MNFwfQnzS2kVzFnMxDpXkA7PAgwvhhp7dxUMyXOi7fOI5lRzd792GY3h_nwpxBpJYDr5xxTXFdPTpmfYAZgflm9_tz0Oz0RZQr1bGKfbx2j6TYZ-RiLlFwt4zORFHwkE80WsfiguAKe2aqvxiJmNIRwfKktS7AkSdF4utuD4
APXyLQebcja3QAAAkujwq8zbnlTnB93fhWeVYZBzdwm_LB-4_k_nRYHryUrAIkTq0iP3m7rlz2iPVOOWYGKaXcaZ3OSJn3vIStlJgqSraO-KDtsSf39ZLbiUNAOL28J3WQ0vVGALRYGY0rcan46aLQdmhCs1Ca-PwZ5S8wbSPKo5hCTPr__5pGG8flQPnvrM_-unJuL2PuLjCsdazHSoy4hFmL_dNjsfIEEx5OlT5Nii
APXyLQe47rN2n_ZbNCg3JaQfdxdj5nBjwNtrYSLiYOIFYRiNPwqTjjnLpOkoyVrdyxn5N9V8Q_SwhW-EeyO68GiU7VOm225AXIy5dweUSEjQyQO_ln5w8wAmniWEizACXRCYcg0ZnwaiN4SGrbBnIfj2aqsYLW0fjCx9YnUIq5G2WHBNYXfTfPkWtBeQpBkJNbVE0edK_OB24hop1gfxawV5kOT_a439abRKD1bFOOfPZMI
APXyLQfYx0BG6PwrQ4DNntWzbd_iGJrs4jdx86RI2Z0hlI-FqxVcOy80K7_tLqi_QMhnLbNkAqIw3mwhjXKBO7kCo5iQ5qlOgsFPS0M_nvyvOq9w5eRVUzdNq2nutrlTbF_LQCeLL4_aEXmqTeY5QjaSy7peNQa5hWsKitQR1NG5Bltd3mNIIkhH4zCQdfOa662Q355TyVlzsH2H00b6msGHuJ5S51uDVph5WKophDyc
APXyLQeEwDEap4YA_NV5pn3n_0OBYAhUKBUNTVNffVy8URldMVrawduJh0rytNfPUFMepsMTdlHmb2AZDgJ1JHu85YOzHbb7I-4ASfhvt1qiTPlw9XUAeqpIZwCyT8fCRVGyjcsHnFRQrfC3Bn2PFsrIH4tskr0LPgigWfMseL1QGPy_QICyUDPmylSEDlcmvoV1QAXYOp3NuH1YHpokDcTT9GGRUv78Se5OSVlKa9Sw
APXyLQfMiIyl84IlAiHzfzZBbI2Dc7QjYdPbu_z_WUnyn05G5lAvpCvqrrHRiUSwK5GrmzkTqb4qz5B7yoqF8b3UP77OCQI6g3IDExdMw7WD6t7CYnMQie5o-T9L5DCiB_9LUbGt09LgmmW7Higs2dGV1wwDkxdp_Wy_hhsqFR4C0He_DuUhIDaBwdwUHXPF08S2AlWfabTQihKq0B1MOduRpOYEkGIdTwzFbYyDCBZuQIY
APXyLQciO8jO0fv6QIWogpXKCO0CVj_woKnun4SpwzwFHKcooL71S92kmmscYZ3jq1Mw37oSCjP1XkCrvHIzNSPACX9m9-cngxkBfdBGbQ_1rVhVIoLWsFCDqOM7VHNzKx4kMM0C15a9P2_t70-6p4kq-MCqB7UMEHq_P-J-mBBX5PFt-Kidl92BBBkdHmOVjU6ZQM9ik_IKk8_3v30mcmsuIRJQF7F0H5Kcgp_A63wAmGc
APXyLQfKCx7pC-j-ESLk6PNWs9n0e5tqACjcAZKenJPFgU0QivGFDYFOybBQj-cMe9Fm7wrZ9UCgq5PGDdiTmiA7oM6IlIKj3UcDTZOimo0_dC7nQHJ8LfIfCJzzyksf-GRojMCudag0JGz68Dr-giClGfd1xFkeGQsdMLRdmiLVehYden7dqtMUQ1KcDZF09GHhesoBRTAlJOwBX5GrBj27CstJShrvIjQY-8_IIHIpXuw
APXyLQfxLZs_VEgVtOHeZ2mWW_5Di6w1bTK45Urh4MZrCu_U9z54-Pk5pTJLbVhVY8t25jYo38xMGgh0OQq-EN1pAB1YiGrzLh9oucQWRekzNs7yKXaLnTDgTXLJ4WniNjJ3LdQlET1tMQKRtivInDju2e1Dg96YXaAJnNjY0SJdWk6Rh4pz9Kl3EpsjTn_N12NtSNzx7dv5szAIpwvpxuHhAC7__b5_8dwbTfyrwU8vvyU
APXyLQdX1ziRyk074vw_oRH-gea6Dr4f5gD0OsU2Z0ZzbthgB5KIWK1Zwnk0jV4LAWksM-0FO6s4iy-H-UcYc9p0yo0TxWKwB3hGrjXhtpN34VOC95tSu4gx_bq_7MIyJD5gQu6lJd7jHCuhRzbgEvj_vwqVQdFoBIWocqzOK97Q_Cd7vmhnrDzZjefW-z9s6vJucOqm8iH-K4kyRJj5D5WClz4zlV1jFtPvBr494aQn0go
APXyLQdLUqJgKSrhElURm7k0_rUMpShKcxeFDd8lwIBggNZvQxAxveuCRuxH7kE7FKrZOyFyVAnXsWW0dSIriiHlU2RHJppE58KkFw5YNqfy3QcNhU3t27IYzgfmZmlk92xfxdzYtpxABo03wN9F3ptncl_Fxg-kk-UmCEp2FYRWv1pmE8Rw0M5ixIvDeAYFIFXaoQISRlz_nN8UgfETDsegSRpt125N3_DoEnsmY_6R
APXyLQdBXdfIlvTFLOArBexGUyy00bi3fpNx6homTyCO3T7jeoYoFJxEasLWWsJcLwWv8dn8nTwXfeywnhtAwvePyV---VNm3PA1PHUqmOGzLD7r3icw_YjaxRvj_TJ6Hp5o-cztliDHNEdKLbZzMnoPko4bAS2k4dZGvNvUkpctaSZ4Q39_rdZXqxvvLZhglvFZP9_1N5bNg3qInSqI6-6bwU9c685go4Kh1-9Ql35Azd8
APXyLQcDSYMzZ10e1rYQV22N841SQ6G2c0Crxem9MovYoJo7N10yBKpH9KHCmITcozwhlKVOR27rRUW70JO9DkCTQJzlfslLVya-VCFg5atuCj-OHR9WfL7n4kLtMbYr9Lm5x8RTwB0uWK2cgc_ShwkZheMLxiFCLW71buLXRd0nNX-kHFJsp5Z4YnXc3MadWoFdLKsvgEDTPPM0LFDmNsKMQOirW6z0aZ1c2DE1oOFUdTg
APXyLQcA4g1l4Oi-rc3kUNwi_hFBuQrrbqNAVWF2BI0p1KWHoS2BbV7Q8ROoVj-sqf8dV3QtAOECO_A560VtcnxOYMKvCLRmOdnlXLJDqBFrjdIsxgVAk-pw1HLRh6l9xgKg6CjRJ0NOkOCPY4b73LXTJ2oWszl-cL0bz_S3QiNBON5Jibn6lSr_1LJk85cmfVI
APXyLQc61UHS-xTVPH7am9xlOuoSieknOjDQok9jGaec3aX4gX0qtjXBONyxyx-gEG0rDQDsv1S1da9tI3gYnxBi9DmKxH20gw3l7A7m9GkXOZ6NPjQ1S4OUuo4hxP_EH52B79SL3QjY00L5guzOVE3Uv6jHa1qI3k60F7pmOSItktwUqrIYUGa7t7htg8P_iPwzxKDg_HyESN-7UxxKYqXo6Np5WGuz7Vc3cizOmbwfkyY""".split()

def img(i, w=1280): return f"{G}{i}=w1280"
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
<meta property="og:image" content="{AVATAR}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,500;8..60,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html"><img src="{AVATAR}" alt="" width="36" height="36">Rezaul Karim</a>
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
<p class="fine">&copy; <span id="yr">2026</span> Rezaul Karim. Field photographs by the Thomas Lab, University of Toronto.</p>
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
<figure><img src="{img(FIELD[0][0])}" alt="{E(FIELD[0][1])}"><figcaption>{E(FIELD[0][1])}</figcaption></figure>
</div></section>

<section class="band soft"><div class="wrap">
<h2>Research themes</h2>
<p class="meta">Four connected lines of work. Details on the <a href="research.html">research page</a>.</p>
<div class="grid3" style="margin-top:22px">{theme_html}</div>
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
<div class="grid3" style="margin-bottom:44px">{theme_html}</div>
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
gal = "".join(f'<button type="button" data-i="{n}" aria-label="Open photo {n+1}"><img src="{img(i, 900)}" data-full="{img(i, 1600)}" alt="Field and lab photograph {n+1}" loading="lazy"></button>' for n, i in enumerate(GALLERY))
galp = f"""
<section class="pagehead"><div class="wrap"><h1>Gallery</h1><p>Fieldwork and lab moments, including soil temperature measurements beneath street trees in Toronto.</p></div></section>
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
