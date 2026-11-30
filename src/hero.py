"""Generates the animated hero illustration: a serrated leaf exchanging gases
with the air, above a soil profile that emits and takes up gases."""
import math

W, H = 480, 440
SURF = 318  # soil surface y


def leaf_outline(L=210, Wd=62, teeth=26):
    """Serrated leaf outline in local coords: base (0,0), tip (L,0)."""
    def half(sign):
        pts = []
        n = teeth * 2
        for k in range(n + 1):
            t = k / n
            # width profile: ovate, widest near 40% length, acuminate tip
            w = Wd * (math.sin(math.pi * t ** 0.85) ** 1.1) * (1 - 0.15 * t)
            if 0.06 < t < 0.97 and k % 2 == 1:
                w += 3.2 * (1 - t * 0.6)  # tooth
            pts.append((L * t, sign * w))
        return pts
    up = half(-1)
    lo = half(1)[::-1]
    pts = up + lo
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
    return d


def veins(L=210, Wd=62):
    out = []
    for side in (-1, 1):
        for i, t in enumerate([0.14, 0.26, 0.38, 0.5, 0.62, 0.73, 0.83]):
            x0 = L * t
            x1 = L * min(t + 0.16, 0.95)
            tt = min(t + 0.16, 0.95)
            w = Wd * (math.sin(math.pi * tt ** 0.85) ** 1.1) * (1 - 0.15 * tt) * 0.86
            cx = (x0 + x1) / 2 - 4
            out.append(f'<path d="M{x0:.1f},0 Q{cx:.1f},{side * w * 0.55:.1f} {x1:.1f},{side * w:.1f}" />')
    return "".join(out)


def bubble(x, y, label, kind, cls, dx, dy, delay, dur):
    fill = {"ch4": "url(#gch4)", "n2o": "url(#gn2o)", "co2": "url(#gco2)"}[kind]
    stroke = {"ch4": "#f2a28a", "n2o": "#9fc8ec", "co2": "#e2e8e4"}[kind]
    txt = {"ch4": "CH₄", "n2o": "N₂O", "co2": "CO₂"}[label]
    return (f'<g transform="translate({x},{y})"><g class="bub {cls}" style="--dx:{dx}px;--dy:{dy}px;animation-delay:{delay}s;animation-duration:{dur}s">'
            f'<circle r="17" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
            f'<circle cx="-6" cy="-7" r="4" fill="#fff" opacity=".55"/>'
            f'<text y="4" text-anchor="middle">{txt}</text></g></g>')


def hero_svg():
    leaf_d = leaf_outline()
    # leaf placed on a petiole from a sapling stem
    leaf_tf = "translate(196,168) rotate(-24)"
    soil_top = f"M0,{SURF} C60,{SURF-6} 110,{SURF+5} 170,{SURF-2} S290,{SURF+6} 350,{SURF-3} S440,{SURF+4} {W},{SURF-2} L{W},{H} L0,{H} Z"
    grass = "".join(
        f'<path d="M{x},{SURF+2} q{-3+i%3*3},-{12+i%4*4} {-6+i%5*3},-{18+i%3*5}" />'
        f'<path d="M{x+3},{SURF+2} q{2+i%2*2},-{10+i%3*4} {5+i%4*2},-{15+i%4*4}" />'
        for i, x in enumerate([18, 52, 88, 150, 205, 262, 300, 352, 398, 446]))
    pebbles = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*0.6:.1f}" fill="#8a7158" opacity=".7"/>'
                      for x, y, rx in [(40, 360, 6), (122, 392, 4), (236, 372, 5), (330, 404, 7), (420, 366, 4), (284, 346, 3), (66, 420, 5)])
    bubbles = "".join([
        # leaf emissions: leave the upper leaf surface, drift up-left
        bubble(250, 128, "ch4", "ch4", "out", -36, -96, 0.0, 4.2),
        bubble(300, 112, "n2o", "n2o", "out", -10, -92, 1.4, 4.2),
        bubble(220, 150, "n2o", "n2o", "out", -48, -84, 2.8, 4.2),
        # leaf uptake: arrive from upper right and enter the leaf
        bubble(330, 150, "ch4", "ch4", "in", 92, -92, 0.7, 4.2),
        bubble(268, 176, "co2", "co2", "in", 116, -46, 2.1, 4.2),
        bubble(345, 118, "co2", "co2", "in", 84, -76, 3.5, 4.2),
        # soil emissions: rise out of the soil surface
        bubble(318, 348, "ch4", "ch4", "out", 6, -110, 0.4, 4.0),
        bubble(398, 352, "n2o", "n2o", "out", -8, -112, 2.0, 4.0),
        # soil uptake: CH4 drawn down into the soil (methanotrophs)
        bubble(80, 372, "ch4", "ch4", "in", 6, -96, 1.0, 3.8),
        bubble(178, 368, "ch4", "ch4", "in", -6, -96, 2.6, 3.8),
    ])
    return f"""<svg viewBox="0 0 {W} {H}" role="img" aria-label="A leaf emits methane and nitrous oxide and takes up methane and carbon dioxide; below it, soil emits methane and nitrous oxide and takes up methane">
<defs>
<linearGradient id="lfTop" x1="0" y1="-1" x2="0" y2="1"><stop offset="0" stop-color="#9ad37a"/><stop offset=".55" stop-color="#5aa548"/><stop offset="1" stop-color="#2f7a34"/></linearGradient>
<linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b3d26"/><stop offset=".35" stop-color="#4a3120"/><stop offset="1" stop-color="#6e5338"/></linearGradient>
<radialGradient id="gch4" cx=".35" cy=".35" r=".8"><stop offset="0" stop-color="#ffb59c" stop-opacity=".95"/><stop offset="1" stop-color="#e4572e" stop-opacity=".85"/></radialGradient>
<radialGradient id="gn2o" cx=".35" cy=".35" r=".8"><stop offset="0" stop-color="#bfe0fb" stop-opacity=".95"/><stop offset="1" stop-color="#3f88c5" stop-opacity=".85"/></radialGradient>
<radialGradient id="gco2" cx=".35" cy=".35" r=".8"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/><stop offset="1" stop-color="#9aa8a1" stop-opacity=".9"/></radialGradient>
<clipPath id="leafClip"><path d="{leaf_d}"/></clipPath>
</defs>
<!-- soil profile -->
<path d="{soil_top}" fill="url(#soil)"/>
<path d="M0,{SURF+34} C90,{SURF+40} 200,{SURF+28} 300,{SURF+38} S420,{SURF+30} {W},{SURF+36}" fill="none" stroke="#7a5a3c" stroke-width="1.5" stroke-dasharray="4 6" opacity=".7"/>
{pebbles}
<path d="M{W-8},{SURF-2}" />
<g fill="none" stroke="#6fae55" stroke-width="2" stroke-linecap="round">{grass}</g>
<text x="12" y="{H-12}" class="lbl soil">Soil</text>
<!-- sapling stem and roots -->
<path d="M128,{SURF+2} C126,270 140,230 160,205 S188,176 196,168" fill="none" stroke="#5c4a32" stroke-width="7" stroke-linecap="round"/>
<path d="M150,214 C168,196 176,176 172,150" fill="none" stroke="#5c4a32" stroke-width="4" stroke-linecap="round"/>
<g transform="translate(172,152) rotate(-118) scale(.42)"><path d="{leaf_d}" fill="url(#lfTop)" stroke="#2c6a2e" stroke-width="3" stroke-linejoin="round"/><path d="M0,0 C70,-2 140,-1 206,0" fill="none" stroke="#e9f6df" stroke-width="4" opacity=".85"/><g fill="none" stroke="#e9f6df" stroke-width="2.2" opacity=".6">{veins()}</g></g>
<g fill="none" stroke="#8b6b49" stroke-width="2.4" stroke-linecap="round" opacity=".9">
<path d="M128,{SURF+2} C122,340 108,356 92,376"/><path d="M128,{SURF+2} C134,344 150,360 170,372"/><path d="M128,{SURF+4} C127,352 126,380 124,404"/><path d="M110,352 C100,356 94,366 90,372" stroke-width="1.4"/>
</g>
<!-- leaf -->
<g transform="{leaf_tf}">
<path d="{leaf_d}" fill="url(#lfTop)" stroke="#2c6a2e" stroke-width="1.4" stroke-linejoin="round"/>
<g clip-path="url(#leafClip)"><path d="M0,0 L210,0 L210,80 L0,80 Z" fill="#1f5a28" opacity=".16"/></g>
<path d="M-12,2 C-6,1 -2,0 0,0" stroke="#5c4a32" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M0,0 C70,-3 140,-2 206,0" fill="none" stroke="#e9f6df" stroke-width="2.4" opacity=".9"/>
<g fill="none" stroke="#e9f6df" stroke-width="1.1" opacity=".75">{veins()}</g>
</g>
<text x="372" y="34" class="lbl">Air</text>
{bubbles}
</svg>"""
