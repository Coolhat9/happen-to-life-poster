#!/usr/bin/env python3
"""Builds the 'High Agency for Kids' poster (18x24in) and OG image as SVG.
Fonts: Anton + Poppins (both open-licensed). Based on George Mack's essay https://www.highagency.com/
Run:  python3 build_poster.py  -> poster.svg, og.svg"""
import sys, os
from PIL import ImageFont
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
GF = "/usr/share/fonts/truetype/google-fonts"
FONTS = {"anton": f"{GF}/ofl/anton/Anton-Regular.ttf", "pb": f"{GF}/Poppins-Bold.ttf",
         "pm": f"{GF}/Poppins-Medium.ttf", "pr": f"{GF}/Poppins-Regular.ttf"}
_c = {}
def font(k, s):
    key = (k, s)
    if key not in _c: _c[key] = ImageFont.truetype(FONTS[k], s)
    return _c[key]
def tw(t, k, s): return font(k, s).getlength(t)
def wrap(t, k, s, maxw):
    lines, cur = [], ""
    for w in t.split():
        trial = (cur + " " + w).strip()
        if tw(trial, k, s) <= maxw or not cur: cur = trial
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
FAM = {"anton": "font-family=\"Anton\"", "pb": "font-family=\"Poppins\" font-weight=\"700\"",
       "pm": "font-family=\"Poppins\" font-weight=\"500\"", "pr": "font-family=\"Poppins\" font-weight=\"400\""}
def esc(t): return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def text(x, y, t, k, s, fill, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" {FAM[k]} font-size="{s}" fill="{fill}" text-anchor="{anchor}" {extra}>{esc(t)}</text>'
def block(cx, y, t, k, s, fill, maxw, lh, anchor="middle"):
    out, yy = [], y
    for ln in wrap(t, k, s, maxw):
        out.append(text(cx, yy, ln, k, s, fill, anchor)); yy += lh
    return "\n".join(out), yy

INK = "#1B2A4A"; CREAM = "#FFF3D6"; SUN = "#FF8A1F"; YEL = "#FFC933"; TEAL = "#17B3A3"
PINK = "#FF5C8A"; BLUE = "#3D7BFF"; PURP = "#7B5CFF"; SKY = "#BFE6FF"; GRN = "#59C46B"
SW = 7
def sticker(x, y, w, h, fill, r=34, off=9, sw=SW):
    return (f'<rect x="{x+off}" y="{y+off}" width="{w}" height="{h}" rx="{r}" fill="{INK}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>')
def star(cx, cy, r, fill, rot=0):
    import math
    pts = []
    for i in range(10):
        a = math.pi/5*i - math.pi/2 + math.radians(rot)
        rr = r if i % 2 == 0 else r*0.45
        pts.append(f"{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
def face(cx, cy, eyes=14, mood="happy", scale=1.0):
    s = scale
    g = f'<circle cx="{cx-22*s}" cy="{cy}" r="{eyes*s*0.6}" fill="{INK}"/><circle cx="{cx+22*s}" cy="{cy}" r="{eyes*s*0.6}" fill="{INK}"/>'
    g += f'<circle cx="{cx-19*s}" cy="{cy-3*s}" r="{3*s}" fill="#fff"/><circle cx="{cx+25*s}" cy="{cy-3*s}" r="{3*s}" fill="#fff"/>'
    if mood == "happy":
        g += f'<path d="M{cx-18*s},{cy+16*s} Q{cx},{cy+36*s} {cx+18*s},{cy+16*s}" fill="none" stroke="{INK}" stroke-width="{5*s}" stroke-linecap="round"/>'
    elif mood == "det":
        g += f'<path d="M{cx-18*s},{cy+14*s} Q{cx},{cy+38*s} {cx+18*s},{cy+14*s} Z" fill="#fff" stroke="{INK}" stroke-width="{4*s}" stroke-linejoin="round"/>'
        g += f'<path d="M{cx-38*s},{cy-20*s} L{cx-10*s},{cy-12*s} M{cx+38*s},{cy-20*s} L{cx+10*s},{cy-12*s}" stroke="{INK}" stroke-width="{5*s}" stroke-linecap="round"/>'
    elif mood == "grr":
        g += f'<path d="M{cx-18*s},{cy+26*s} Q{cx},{cy+10*s} {cx+18*s},{cy+26*s}" fill="none" stroke="{INK}" stroke-width="{5*s}" stroke-linecap="round"/>'
        g += f'<path d="M{cx-36*s},{cy-18*s} L{cx-10*s},{cy-10*s} M{cx+36*s},{cy-18*s} L{cx+10*s},{cy-10*s}" stroke="{INK}" stroke-width="{5*s}" stroke-linecap="round"/>'
    return g

# ---------------- icons (centered on 0,0, ~110px) ----------------
def ic_key():
    return (f'<circle cx="-22" cy="0" r="30" fill="{YEL}" stroke="{INK}" stroke-width="6"/><circle cx="-22" cy="0" r="11" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M6,0 H52 M38,0 V22 M52,0 V16" stroke="{INK}" stroke-width="12" stroke-linecap="round" fill="none"/>'
            f'<path d="M6,0 H52 M38,0 V22 M52,0 V16" stroke="{YEL}" stroke-width="5" stroke-linecap="round" fill="none"/>')
def ic_path():
    return (f'<path d="M-45,40 C-45,0 35,25 20,-10 C10,-35 -40,-20 -10,-45" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M-45,40 C-45,0 35,25 20,-10 C10,-35 -40,-20 -10,-45" fill="none" stroke="{YEL}" stroke-width="7" stroke-linecap="round" stroke-dasharray="2 16"/>'
            f'<path d="M-10,-45 V-75" stroke="{INK}" stroke-width="6"/><path d="M-10,-75 H22 L12,-64 L22,-53 H-10Z" fill="{PINK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
def ic_adult():
    return (f'<circle cx="0" cy="-34" r="20" fill="#F2B48A" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-28,50 V-2 Q-28,-10 -18,-10 H18 Q28,-10 28,-2 V50Z" fill="{BLUE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="38" cy="-52" r="24" fill="{YEL}" stroke="{INK}" stroke-width="5"/>'
            + text(38, -42, "?", "pb", 34, INK, "middle"))
def ic_normal():
    o = ""
    for i, x in enumerate([-48, -16, 48]):
        pass
    o += f'<rect x="-58" y="-6" width="26" height="26" rx="5" fill="#D5DCE8" stroke="{INK}" stroke-width="5"/>'
    o += f'<rect x="-26" y="-6" width="26" height="26" rx="5" fill="#D5DCE8" stroke="{INK}" stroke-width="5"/>'
    o += f'<rect x="38" y="-6" width="26" height="26" rx="5" fill="#D5DCE8" stroke="{INK}" stroke-width="5"/>'
    o += star(18, -26, 42, PINK, 8)
    o += face(18, -24, 9, "happy", 0.55)
    return o
def ic_clock():
    o = f'<circle cx="0" cy="0" r="50" fill="#fff" stroke="{INK}" stroke-width="7"/>'
    o += f'<path d="M0,0 V-30 M0,0 L22,12" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><circle cx="0" cy="0" r="6" fill="{SUN}"/>'
    for a in (0, 90, 180, 270):
        o += f'<rect x="-2.5" y="-46" width="5" height="9" fill="{INK}" transform="rotate({a})"/>'
    o += f'<path d="M-34,-42 L-50,-56 M34,-42 L50,-56" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    o += f'<circle cx="-52" cy="-54" r="12" fill="{SUN}" stroke="{INK}" stroke-width="5"/><circle cx="52" cy="-54" r="12" fill="{SUN}" stroke="{INK}" stroke-width="5"/>'
    return o
def ic_bulb():
    return (f'<path d="M0,-50 C-34,-50 -42,-14 -22,6 C-14,14 -14,22 -14,28 H14 C14,22 14,14 22,6 C42,-14 34,-50 0,-50Z" fill="{YEL}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-14" y="28" width="28" height="9" rx="3" fill="#D5DCE8" stroke="{INK}" stroke-width="5"/><rect x="-10" y="37" width="20" height="9" rx="3" fill="#D5DCE8" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-8,10 V-6 L0,2 L8,-6 V10" fill="none" stroke="{SUN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-52,-30 L-66,-38 M52,-30 L66,-38 M0,-66 V-80" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
def ic_rocket():
    return (f'<path d="M0,-62 C26,-40 30,-6 22,28 H-22 C-30,-6 -26,-40 0,-62Z" fill="#fff" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="-18" r="12" fill="{BLUE}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-22,6 L-44,34 L-22,26Z M22,6 L44,34 L22,26Z" fill="{PINK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-12,34 Q0,74 12,34Z" fill="{SUN}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
def ic_fish():
    o = ""
    for i, y in enumerate([-30, 0, 30]):
        o += f'<path d="M-48,{y} Q-22,{y-14} 4,{y} Q-22,{y+14} -48,{y}Z" fill="#D5DCE8" stroke="{INK}" stroke-width="5"/><path d="M-48,{y} L-60,{y-8} V{y+8}Z" fill="#D5DCE8" stroke="{INK}" stroke-width="4"/>'
    o += f'<path d="M52,0 Q22,-20 -8,0 Q22,20 52,0Z" fill="{PINK}" stroke="{INK}" stroke-width="6" stroke-linejoin="round" transform="translate(14,0)"/>'
    o += f'<path d="M66,0 L82,-12 V12Z" fill="{PINK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round" transform="translate(14,0)"/><circle cx="48" cy="-3" r="5" fill="{INK}"/>'
    return o

def S(*a): return "\n".join(a)

def build_poster():
    W, H = 1800, 2400
    HY, HH = 478, 452
    p = []
    p.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="18in" height="24in" viewBox="0 0 {W} {H}">')
    p.append('<title>HAPPEN TO LIFE! A High Agency poster for kids</title>')
    p.append(f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FD3FF"/><stop offset="1" stop-color="#FFE9B8"/></linearGradient>'
             f'<clipPath id="hero"><rect x="100" y="478" width="1600" height="452" rx="40"/></clipPath>'
             f'<pattern id="dots" width="40" height="40" patternUnits="userSpaceOnUse"><circle cx="20" cy="20" r="3.2" fill="#F5D99A"/></pattern></defs>')
    p.append(f'<rect width="{W}" height="{H}" fill="{CREAM}"/><rect width="{W}" height="{H}" fill="url(#dots)"/>')
    p.append(f'<rect x="28" y="28" width="{W-56}" height="{H-56}" rx="50" fill="none" stroke="{INK}" stroke-width="10"/>')
    # --- header
    p.append(f'<rect x="{W/2-250}" y="78" width="500" height="58" rx="29" fill="{INK}"/>')
    p.append(text(W/2, 119, "HIGH AGENCY  ·  A POSTER FOR KIDS", "pb", 27, YEL, "middle", 'letter-spacing="3"'))
    title = "HAPPEN TO LIFE!"
    fs = 270
    while tw(title, "anton", fs) > 1600: fs -= 4
    p.append(text(W/2+9, 390+9, title, "anton", fs, INK, "middle"))
    p.append(text(W/2, 390, title, "anton", fs, SUN, "middle", f'stroke="{INK}" stroke-width="9" paint-order="stroke" stroke-linejoin="round"'))
    p.append(text(W/2, 450, "Don’t let life happen to you. Be a HIGH AGENCY kid!", "pb", 46, INK, "middle"))
    # --- hero
    p.append(f'<rect x="109" y="487" width="1600" height="452" rx="40" fill="{INK}"/>')
    p.append(f'<rect x="100" y="478" width="1600" height="452" rx="40" fill="url(#sky)"/>')
    h = ['<g clip-path="url(#hero)">']
    # sun + rays
    import math
    sx, sy = 1440, 680
    for i in range(16):
        a = math.radians(i*22.5)
        h.append(f'<path d="M{sx},{sy} L{sx+900*math.cos(a-0.07):.0f},{sy+900*math.sin(a-0.07):.0f} L{sx+900*math.cos(a+0.07):.0f},{sy+900*math.sin(a+0.07):.0f}Z" fill="#fff" opacity="0.28"/>')
    h.append(f'<circle cx="{sx}" cy="{sy}" r="135" fill="{YEL}" stroke="{INK}" stroke-width="{SW}"/>')
    h.append(face(sx, sy+8, 20, "happy", 1.8))
    # clouds
    def cloud(x, y, s=1):
        return (f'<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="6"><path d="M0,40 Q-5,0 35,5 Q50,-35 90,-5 Q130,-15 130,25 Q140,50 100,50 H20 Q-5,55 0,40Z" fill="#fff"/></g>')
    h.append(cloud(150, 770, 0.8)); h.append(cloud(720, 520, 0.7)); h.append(cloud(1130, 560, 0.55))
    # hills
    h.append(f'<path d="M100,830 Q400,730 700,810 T1300,785 T1700,815 V935 H100Z" fill="{GRN}" stroke="{INK}" stroke-width="{SW}"/>')
    h.append(f'<path d="M100,880 Q500,820 900,870 T1700,860 V935 H100Z" fill="#3FA656" stroke="{INK}" stroke-width="{SW}"/>')
    # road
    h.append(f'<path d="M100,902 H1700 V935 H100Z" fill="#7C8AA5"/><path d="M130,920 H1670" stroke="#fff" stroke-width="7" stroke-dasharray="46 40"/>')
    # trike scene
    t = ['<g transform="translate(250,212) scale(0.74)">']
    # speed lines
    for i, (y, l) in enumerate([(790, 150), (840, 110), (890, 170)]):
        t.append(f'<path d="M{440-l},{y} H440" stroke="#fff" stroke-width="12" stroke-linecap="round"/>')
    # cape
    t.append(f'<path d="M880,590 C760,560 640,590 520,520 C560,600 560,650 520,700 C640,690 780,700 860,680Z" fill="{PINK}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
    t.append(star(690, 625, 38, YEL, 10))
    # wheels
    def wheel(cx, cy, r, spokes=8):
        o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" fill-opacity="0.35" stroke="{INK}" stroke-width="16"/><circle cx="{cx}" cy="{cy}" r="{r-8}" fill="none" stroke="{SUN}" stroke-width="7"/>'
        for i in range(spokes):
            a = math.pi*2*i/spokes
            o += f'<line x1="{cx}" y1="{cy}" x2="{cx+(r-8)*math.cos(a):.1f}" y2="{cy+(r-8)*math.sin(a):.1f}" stroke="{INK}" stroke-width="4"/>'
        return o + f'<circle cx="{cx}" cy="{cy}" r="12" fill="{YEL}" stroke="{INK}" stroke-width="6"/>'
    t.append(wheel(720, 880, 52, 6))
    t.append(f'<circle cx="768" cy="878" r="52" fill="none"/>')
    t.append(wheel(1010, 830, 100, 10))
    # frame
    t.append(f'<path d="M720,880 L800,830 L985,790 M800,830 L795,705" stroke="{INK}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    t.append(f'<path d="M720,880 L800,830 L985,790 M800,830 L795,705" stroke="{BLUE}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    t.append(f'<path d="M958,690 L1010,830" stroke="{INK}" stroke-width="20" stroke-linecap="round"/><path d="M958,690 L1010,830" stroke="{BLUE}" stroke-width="9" stroke-linecap="round"/>')
    t.append(f'<path d="M925,676 L995,672" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><circle cx="925" cy="676" r="14" fill="{PINK}" stroke="{INK}" stroke-width="5"/><circle cx="995" cy="672" r="14" fill="{PINK}" stroke="{INK}" stroke-width="5"/>')
    t.append(f'<rect x="745" y="684" width="110" height="26" rx="13" fill="{PINK}" stroke="{INK}" stroke-width="6"/>')
    # pedal
    t.append(f'<path d="M1010,830 L1060,905" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><rect x="1038" y="898" width="52" height="16" rx="8" fill="{YEL}" stroke="{INK}" stroke-width="5"/>')
    # body
    t.append(f'<path d="M815,690 L905,585" stroke="{INK}" stroke-width="82" stroke-linecap="round"/><path d="M815,690 L905,585" stroke="{TEAL}" stroke-width="68" stroke-linecap="round"/>')
    t.append(star(878, 640, 20, YEL, 0))
    # leg
    t.append(f'<path d="M820,695 L930,745 L1050,890" stroke="{INK}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M820,695 L930,745 L1050,890" stroke="{PURP}" stroke-width="31" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    t.append(f'<ellipse cx="1062" cy="892" rx="30" ry="16" fill="{SUN}" stroke="{INK}" stroke-width="6"/>')
    # arm
    t.append(f'<path d="M900,600 L965,675" stroke="{INK}" stroke-width="34" stroke-linecap="round"/><path d="M900,600 L965,675" stroke="#F2B48A" stroke-width="22" stroke-linecap="round"/>')
    # head
    t.append(f'<circle cx="935" cy="520" r="62" fill="#F2B48A" stroke="{INK}" stroke-width="{SW}"/>')
    t.append(f'<path d="M872,512 Q860,452 920,448 Q1000,442 998,512 Q960,480 872,512Z" fill="{INK}"/>')
    t.append(f'<path d="M885,462 L872,420 L915,448 L930,410 L950,448 L985,420 L980,462Z" fill="{INK}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    t.append(face(950, 528, 14, "det", 1.0))
    t.append('</g>')
    h.append("\n".join(t))
    # speech bubble
    h.append(f'<path d="M170,545 h400 q50,0 50,50 v20 q0,50 -50,50 h-250 l-60,52 l12,-52 h-102 q-50,0 -50,-50 v-20 q0,-50 50,-50Z" fill="#fff" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
    h.append(text(395, 618, "I’ll figure it out!", "pb", 46, INK, "middle"))
    h.append('</g>')
    p.append("\n".join(h))
    p.append(f'<rect x="100" y="478" width="1600" height="452" rx="40" fill="none" stroke="{INK}" stroke-width="{SW+2}"/>')

    # --- three skills
    y0 = HY + HH + 30
    cw, gap = 480, 80
    x0 = 100 + (1600 - (3*cw + 2*gap)) / 2
    skills = [("THINK CLEARLY", "Ask smart questions. See the real problem.", YEL, ic_bulb),
              ("JUST START", "Don’t wait for permission. Take the first step today.", "#9BE7DC", ic_rocket),
              ("DARE TO DISAGREE", "Good ideas can look weird. Be brave, be different.", "#FFC1D4", ic_fish)]
    for i, (ti, bo, col, icn) in enumerate(skills):
        x = x0 + i*(cw+gap)
        p.append(sticker(x, y0, cw, 190, col, 36))
        p.append(f'<g transform="translate({x+80},{y0+98}) scale(0.9)">{icn()}</g>')
        tf = 48
        while tw(ti, "anton", tf) > cw-190: tf -= 2
        p.append(text(x+170, y0+68, ti, "anton", tf, INK))
        b, _ = block(x+170, y0+108, bo, "pm", 25, INK, cw-190, 32, "start")
        p.append(b)
        if i < 2:
            cx = x + cw + gap/2
            p.append(f'<circle cx="{cx}" cy="{y0+95}" r="30" fill="{INK}"/><path d="M{cx-14},{y0+95} h28 M{cx},{y0+81} v28" stroke="{YEL}" stroke-width="8" stroke-linecap="round"/>')
    # equals banner
    by = y0 + 190 + 26
    p.append(f'<rect x="100" y="{by}" width="1600" height="70" rx="35" fill="{INK}"/>')
    p.append(text(W/2, by+46, "ALL 3 WHEELS TOGETHER = HIGH AGENCY: you make things happen!", "pb", 34, "#fff", "middle"))
    p.append(star(150, by+35, 24, YEL)); p.append(star(1650, by+35, 24, YEL))

    # --- 5 rules
    ry = by + 70 + 24
    p.append(text(100, ry+50, "5 SECRET RULES OF HIGH-AGENCY KIDS", "anton", 60, INK))
    rules = [("NO PROBLEM IS UNSOLVABLE", "If physics allows it, someone can solve it. Why not you?", ic_key, "#FFE08A"),
             ("THERE’S NO ONE “RIGHT WAY”", "Try things. Keep what works for you!", ic_path, "#BFEFD0"),
             ("THERE ARE NO GROWN-UPS", "Everyone is figuring it out. Heroes are just people!", ic_adult, "#C9D8FF"),
             ("THERE’S NO “NORMAL”", "Weird is memorable. Be the odd one out!", ic_normal, "#FFC1D4"),
             ("THERE’S ONLY NOW", "Your life is made of right-nows. Start today!", ic_clock, "#FFD3A6")]
    cw5, g5 = 300, 25
    cy5 = ry + 70; ch5 = 345
    for i, (ti, bo, icn, col) in enumerate(rules):
        x = 100 + i*(cw5+g5)
        p.append(sticker(x, cy5, cw5, ch5, col, 30))
        p.append(f'<circle cx="{x+44}" cy="{cy5+44}" r="26" fill="{INK}"/>' + text(x+44, cy5+55, str(i+1), "anton", 32, YEL, "middle"))
        p.append(f'<g transform="translate({x+cw5/2},{cy5+92}) scale(0.8)">{icn()}</g>')
        t_, ey = block(x+cw5/2, cy5+178, ti, "anton", 36, INK, cw5-30, 40)
        p.append(t_)
        b_, _ = block(x+cw5/2, ey+10, bo, "pm", 23, INK, cw5-44, 30)
        p.append(b_)

    # --- 5 traps
    ty = cy5 + ch5 + 26
    p.append(text(100, ty+50, "ESCAPE THE 5 LOW-AGENCY TRAPS", "anton", 60, INK))
    traps = [("THE FOG", "Vague Trap", "Write it down. Ask sharper questions.", "#DDE4EE", "fog"),
             ("THE TANGLE", "Midwit Trap", "Try the simple thing first. Flip the problem!", "#D8CCFF", "tangle"),
             ("THE GLUE", "Attachment Trap", "Ask: what would I do if I were 10× braver?", "#E6F49A", "glue"),
             ("THE LOOP", "Rumination Trap", "Stop “what-if-ing.” Run a tiny experiment.", "#FFC1D4", "loop"),
             ("THE MOUNTAIN", "Overwhelm Trap", "Make it a video game. Find Level 1.", "#BFE6FF", "mount")]
    tcy = ty + 70; tch = 360
    def monster(kind, cx, cy):
        o = ""
        if kind == "fog":
            o += f'<path d="M-70,30 Q-90,-10 -50,-14 Q-45,-55 0,-48 Q40,-62 62,-22 Q96,-14 82,28 Q70,48 40,44 H-44 Q-66,50 -70,30Z" fill="#B9C4D6" stroke="{INK}" stroke-width="6"/>'
            o += face(0, -4, 14, "happy", 0.9).replace(f'stroke-width="4.5"', 'stroke-width="4.5"')
            o += f'<path d="M-60,66 H-20 M-8,66 H50 M-40,82 H20" stroke="#B9C4D6" stroke-width="9" stroke-linecap="round"/>'
        elif kind == "tangle":
            o += f'<path d="M-60,10 C-70,-50 10,-60 40,-30 C80,-6 40,50 0,40 C-50,30 -30,-30 10,-20 C40,-12 20,20 0,12" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/>'
            o += f'<path d="M-60,10 C-70,-50 10,-60 40,-30 C80,-6 40,50 0,40 C-50,30 -30,-30 10,-20 C40,-12 20,20 0,12" fill="none" stroke="{PURP}" stroke-width="11" stroke-linecap="round"/>'
            o += f'<circle cx="-16" cy="-4" r="13" fill="#fff" stroke="{INK}" stroke-width="5"/><circle cx="22" cy="-4" r="13" fill="#fff" stroke="{INK}" stroke-width="5"/><circle cx="-13" cy="-2" r="5" fill="{INK}"/><circle cx="25" cy="-2" r="5" fill="{INK}"/>'
        elif kind == "glue":
            o += f'<path d="M-62,-10 Q-60,-52 0,-52 Q62,-52 62,-10 V40 Q62,62 46,52 Q44,34 32,34 Q22,34 22,52 Q22,82 6,82 Q-8,82 -8,52 Q-8,36 -22,36 Q-32,36 -32,52 Q-34,66 -48,58 Q-62,50 -62,30Z" fill="#C5DB3C" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            o += face(0, -12, 14, "grr", 0.9)
        elif kind == "loop":
            o += f'<circle cx="0" cy="0" r="58" fill="{PINK}" stroke="{INK}" stroke-width="6"/>'
            for sx_ in (-22, 22):
                o += f'<circle cx="{sx_}" cy="-10" r="16" fill="#fff" stroke="{INK}" stroke-width="5"/><path d="M{sx_},-10 m0,0 a3,3 0 1 1 3,3 a7,7 0 1 1 -7,-7 a11,11 0 1 1 11,11" fill="none" stroke="{INK}" stroke-width="3.5"/>'
            o += f'<path d="M-20,24 Q-10,14 0,24 Q10,34 20,24" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
            o += f'<path d="M-72,-40 a82,82 0 0 1 60,-42" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><polygon points="-6,-90 -22,-72 -2,-70" fill="{INK}"/>'
        elif kind == "mount":
            o += f'<path d="M-82,60 L-18,-56 L10,-8 L34,-40 L86,60Z" fill="#8AA2D1" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            o += f'<path d="M-18,-56 L-40,-18 L-24,-24 L-12,-10 L0,-26Z" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            o += face(2, 24, 14, "grr", 0.85)
            o += f'<path d="M-18,-56 V-90" stroke="{INK}" stroke-width="5"/><path d="M-18,-90 H12 L4,-80 L12,-70 H-18Z" fill="{SUN}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
        return f'<g transform="translate({cx},{cy}) scale(0.82)">{o}</g>'
    for i, (ti, sub, esc_, col, kind) in enumerate(traps):
        x = 100 + i*(cw5+g5)
        p.append(sticker(x, tcy, cw5, tch, col, 30))
        p.append(monster(kind, x+cw5/2, tcy+82))
        p.append(text(x+cw5/2, tcy+192, ti, "anton", 38, INK, "middle"))
        p.append(text(x+cw5/2, tcy+218, f"({sub})", "pm", 19, "#44506B", "middle"))
        p.append(f'<rect x="{x+22}" y="{tcy+234}" width="{cw5-44}" height="36" rx="18" fill="{INK}"/>' + text(x+cw5/2, tcy+259, "HOW TO ESCAPE", "pb", 18, YEL, "middle", 'letter-spacing="2"'))
        b_, _ = block(x+cw5/2, tcy+301, esc_, "pm", 22, INK, cw5-44, 28)
        p.append(b_)

    # --- mission
    my = tcy + tch + 24
    mb = 2400 - 104
    mh = mb - my
    p.append(f'<rect x="100" y="{my}" width="1600" height="{mh}" rx="36" fill="{INK}"/>')
    p.append(text(140, my+mh/2-4, "TODAY’S", "anton", 50, YEL))
    p.append(text(140, my+mh/2+50, "MISSION", "anton", 50, YEL))
    steps = ["Pick something you care about", "Write 10 things you could do", "Choose ONE of them", "Break it into tiny steps", "DO IT! Then repeat tomorrow"]
    sw_ = 245
    for i, s_ in enumerate(steps):
        x = 380 + i*(sw_+18)
        yy = my + mh/2 - 52
        p.append(f'<circle cx="{x+24}" cy="{yy+24}" r="22" fill="{YEL}"/>' + text(x+24, yy+35, str(i+1), "anton", 28, INK, "middle"))
        b_, _ = block(x+56, yy+20, s_, "pb", 22, "#fff", sw_-64, 28, "start")
        p.append(b_)
    # --- footer
    p.append(text(W/2, 2400-70, "Based on “High Agency in 30 Minutes” by George Mack · highagency.com", "pb", 22, INK, "middle"))
    p.append(text(W/2, 2400-42, "Made for the poidh bounty · Free to download & print · Design: CC BY 4.0", "pm", 18, "#44506B", "middle"))
    p.append('</svg>')
    return "\n".join(p)

def build_og():
    W, H = 1200, 630
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    p.append(f'<defs><pattern id="dots" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="16" cy="16" r="2.6" fill="#F5D99A"/></pattern></defs>')
    p.append(f'<rect width="{W}" height="{H}" fill="{CREAM}"/><rect width="{W}" height="{H}" fill="url(#dots)"/>')
    p.append(f'<rect x="14" y="14" width="{W-28}" height="{H-28}" rx="30" fill="none" stroke="{INK}" stroke-width="8"/>')
    # mini poster card (actual poster, if thumbnail present)
    import base64
    tp = os.path.join(OUT, "poster_thumb.png")
    if os.path.exists(tp):
        b64 = base64.b64encode(open(tp,"rb").read()).decode()
        p.append('<g transform="translate(80,70) rotate(-4 165 220)">')
        p.append(f'<rect x="12" y="12" width="330" height="440" rx="10" fill="{INK}"/>')
        p.append(f'<image href="data:image/png;base64,{b64}" width="330" height="440"/>')
        p.append(f'<rect width="330" height="440" rx="6" fill="none" stroke="{INK}" stroke-width="6"/></g>')
    # right text
    p.append(f'<rect x="450" y="64" width="360" height="46" rx="23" fill="{INK}"/>')
    p.append(text(630, 96, "FREE PRINTABLE POSTER", "pb", 22, YEL, "middle", 'letter-spacing="2"'))
    p.append(text(450, 238, "HIGH AGENCY", "anton", 112, INK))
    p.append(text(450, 336, "FOR KIDS", "anton", 112, SUN, "start", f'stroke="{INK}" stroke-width="8" paint-order="stroke"'))
    p.append(text(450, 398, "Think clearly. Just start. Dare to disagree.", "pb", 31, INK))
    p.append(text(450, 440, "Based on High Agency by George Mack · highagency.com", "pm", 23, "#44506B"))
    p.append(f'<rect x="450" y="478" width="560" height="84" rx="42" fill="{INK}"/>')
    p.append(star(496, 520, 24, YEL))
    p.append(text(772, 532, "A poidh bounty entry  ·  poidh.xyz", "pb", 30, "#fff", "middle"))
    p.append('</svg>')
    return "\n".join(p)

if __name__ == "__main__":
    open(os.path.join(OUT, "poster.svg"), "w").write(build_poster())
    open(os.path.join(OUT, "og.svg"), "w").write(build_og())
    print("ok")
