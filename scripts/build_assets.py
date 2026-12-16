"""Builds every themed SVG for the profile README (dark + light variants).

Usage:  pip install uharfbuzz fonttools
        python3 scripts/build_assets.py
Edit the CONTENT section, then re-run. Fonts (Space Grotesk, Inter,
JetBrains Mono; all SIL OFL) download once into scripts/.fonts/.
"""
import math, os, sys
from xml.sax.saxutils import escape as esc

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from textpath import Type  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "assets")
os.makedirs(OUT, exist_ok=True)
T = Type(os.path.join(HERE, ".fonts"))

# =============================================================== CONTENT
ROLES = ["agentic AI systems", "civic tech for India", "full-stack PWAs", "open-source communities"]
HERO_LINES = [
    "2× ICPC ’26  ·  B.Tech CSE @ PCU  ·  NASA AI/ML AWG Contributor",
    "Core Member, Google ELP Pune  ·  Tech Team, Kotlin User Group Pune",
]

SECTIONS = [  # slug, index, title, caption
    ("about", "01", "About", "learn by leading · build by doing"),
    ("experience", "02", "Experience", "research · community · open source"),
    ("work", "03", "Selected work", "shipped, live, open source"),
    ("recognition", "04", "Recognition", "contests & hackathons"),
    ("stack", "05", "Stack", "tools I reach for"),
    ("activity", "06", "Activity", "commits, streaks, snakes"),
]

PROJECTS = [
    dict(slug="hush", name="Hush Agent", tag="Top 10 · OpenAI DevDay Exchange",
         desc="Autonomous Windows desktop agent run by Gemma 4. It orchestrates Claude, Gemini and Antigravity, and speaks up only when a human must decide.",
         chips=["Gemma 4", "Python", "TypeScript"]),
    dict(slug="dispatchai", name="DispatchAI", tag="PCU Techneon 2026",
         desc="Automatic crash detection: ESP32 sensors trigger AI triage in 1.8 s, and 112 dispatch gets GPS and an injury prediction before anyone calls.",
         chips=["Next.js", "Claude", "ESP32", "Socket.io"]),
    dict(slug="civicax", name="CivicaX", tag="AI Builders Hackathon",
         desc="Flood early-warning command centre. NASA GPM rainfall and SMAP soil data feed Manning's equation to send hyperlocal alerts before water arrives.",
         chips=["React", "Node.js", "PostgreSQL", "Leaflet"]),
    dict(slug="clearbreath", name="Clearbreath", tag="PromptWars · GenAI",
         desc="GenAI air-quality advisor for smog season: 24-hour ventilation plans and PM2.5 dose modelling, in English and Hindi. 419 tests, ~98% coverage.",
         chips=["React", "TypeScript", "Zustand", "Zod"]),
    dict(slug="chunav", name="Chunav Saathi", tag="Civic tech · PWA",
         desc="Election-education app for rural voters in Marathi, Hindi and English, with a realistic EVM simulator. Works offline, WCAG 2.1 AA.",
         chips=["JavaScript", "PWA", "Web Audio"]),
    dict(slug="prakriti", name="Prakriti", tag="PromptWars · Climate",
         desc="Proactive carbon budgets for urban India: weekly CO₂ envelopes, Gemini receipt OCR and real CPCB / ARAI emission factors.",
         chips=["Next.js", "Gemini", "Vitest"]),
]

FEATURE_WIN = dict(big="#4", kicker="ICPC · 2026 · GLOBAL RANK",
                   title=["RSU Intercontinental", "Programming Contest"],
                   sub=["Team HACK-2-WIN · 6 problems solved, level", "with the silver and bronze teams on count"])
WINS_TOP = [
    ("HM", "ICPC Greece CPC Online", "2026 · HONORABLE MENTION"),
    ("Finalist", "USAII Global AI Hackathon", "2026 · UNDERGRADUATE"),
]
WINS_BOTTOM = [
    ("Top 10", "OpenAI DevDay Exchange Metro Hackathon", "HUSH AGENT · 250+ BUILDERS"),
    ("Top 10", "ENNOVATE'X", "2026 · OF 200+ · GRABIT"),
    ("Top 100", "PST × Replit Hackathon", "GLOBAL FINALIST"),
    ("Top 500", "Elite Coders Summer of Code", "2026 · OF 13,000+"),
]

EXPERIENCE = [
    ("LEADERSHIP & COMMUNITY", [
        ("AI/ML Analysis Working Group", "NASA · Open Science Data Repositories", "NOV 2025 —", True),
        ("Member, Technical Team", "Kotlin User Group Pune", "OCT 2026 —", True),
        ("Core Member", "Google ELP Pune Circle", "APR – AUG 2026", False),
        ("Head of Operations", "C-Cell, Pimpri Chinchwad University", "APR – AUG 2026", False),
        ("Technical Co-Lead", "AWS DevSecOps User Group Pune", "OCT 2025 – MAR 2026", False),
    ]),
    ("OPEN SOURCE & MENTORING", [
        ("Project Mentor", "Elite Coders Winter of Code '26", "DEC 2025 – APR 2026", False),
        ("Project Mentor", "Kharagpur Winter of Code · KOSS", "DEC 2025 – FEB 2026", False),
        ("Campus Lead", "Open Source Connect", "DEC 2025 – MAR 2026", False),
        ("Contributor", "Nexus Spring of Code", "APR – JUL 2026", False),
        ("Google Student Ambassador", "Google · PCU campus", "SEP 2025 – SEP 2026", False),
    ]),
]

FOOTER = ("Learn by leading. Build by doing.", "AKSHAY JADHAV · PUNE, INDIA")

# =============================================================== DESIGN TOKENS
THEMES = {
    "dark": dict(canvas="#0d1117", surface="#161b22", raised="#1c2128", border="#30363d",
                 text="#f0f3f6", muted="#9198a1", faint="#21262d",
                 accent="#ff6b2b", accent2="#ffa23e", glow=0.26, sheen=0.55),
    "light": dict(canvas="#ffffff", surface="#f6f8fa", raised="#ffffff", border="#d1d9e0",
                  text="#1f2328", muted="#59636e", faint="#eff2f5",
                  accent="#e0531a", accent2="#c2410c", glow=0.14, sheen=0.9),
}
REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def P(text, cls="", fill=None, **kw):
    if fill and not fill.startswith("url(") and not cls:
        return T.uses(text, fill=fill, **kw)
    d, w = T.path(text, **kw)
    attrs = (f' class="{cls}"' if cls else "") + (f' fill="{fill}"' if fill else "")
    return f'<path{attrs} d="{d}"/>', w


def ink(t, gid="ink", vertical=False):
    x2, y2 = ("0", "1") if vertical else ("1", "0")
    return (f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
            f'<stop offset="0" stop-color="{t["accent"]}"/><stop offset="1" stop-color="{t["accent2"]}"/></linearGradient>')


def svg(w, h, title, body, defs="", style=""):
    defs = T.defs() + defs
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title><defs>{defs}</defs><style>{style}{REDUCED}</style>{body}</svg>\n')


def write(name, builder, *args):
    T.begin()
    content = builder(*args)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


def hexpts(cx, cy, r):
    return " ".join(f"{cx + r*math.cos(math.radians(60*k-90)):.1f},{cy + r*math.sin(math.radians(60*k-90)):.1f}" for k in range(6))


# =============================================================== HERO
def hero(t):
    W, H = 1200, 420
    label = "AVAILABLE FOR COLLABS  ·  PUNE, IN"
    lw = T.width(label, "mono", 500, 13, 0.08)
    pill = (f'<rect x="72" y="58" width="{lw + 58:.0f}" height="34" rx="17" fill="{t["surface"]}" stroke="{t["border"]}"/>'
            f'<circle cx="94" cy="75" r="9" class="ping"/><circle cx="94" cy="75" r="4.5" fill="{t["accent"]}"/>'
            + P(label, fill=t["muted"], family="mono", weight=500, size=13, x=112, y=80, tracking=0.08)[0])

    name_d, _ = T.path("Akshay Jadhav", "display", 700, 92, 66, 194, tracking=-0.03)

    # typewriter: a cover rect in the terminal's colour slides right one character per step
    size = 25
    prompt, _ = P("> I build", fill=t["muted"], family="mono", weight=500, size=size, x=96, y=262)
    gap = T.width("> I build ", "mono", 500, size)
    rx = 96 + gap
    widths = [T.width(r, "mono", 600, size) for r in ROLES]
    box_w = gap + max(widths) + 70
    n, slot = len(ROLES), 4.0
    cyc = n * slot
    roles, css = [], []
    for i, (r, w) in enumerate(zip(ROLES, widths)):
        d, _ = T.path(r, "mono", 600, size, rx, 262)
        steps = len(r)
        tin, hold, tout = 1.3 / cyc * 100, (slot - 0.55) / cyc * 100, (slot - 0.15) / cyc * 100
        end = slot / cyc * 100
        delay = -((n - i) % n) * slot
        css.append(
            f"@keyframes tw{i}{{0%{{transform:translateX(0);animation-timing-function:steps({steps},end)}}"
            f"{tin:.2f}%{{transform:translateX({w + 4:.1f}px)}}{hold:.2f}%{{transform:translateX({w + 4:.1f}px);animation-timing-function:steps({steps},end)}}"
            f"{tout:.2f}%{{transform:translateX(0)}}100%{{transform:translateX(0)}}}}"
            f"@keyframes vis{i}{{0%,{end - 0.01:.2f}%{{opacity:1}}{end:.2f}%,100%{{opacity:0}}}}"
            f".role{i}{{opacity:{1 if i == 0 else 0};animation:vis{i} {cyc}s linear infinite;animation-delay:{delay}s}}"
            f".cov{i}{{transform:translateX({w + 4:.1f}px);animation:tw{i} {cyc}s linear infinite;animation-delay:{delay}s}}")
        roles.append(
            f'<g class="role{i}"><path fill="url(#ink)" d="{d}"/>'
            f'<g class="cov{i}"><rect x="{rx - 2:.1f}" y="234" width="{w + 60:.0f}" height="40" fill="{t["surface"]}"/>'
            f'<rect class="caret" x="{rx - 1:.1f}" y="241" width="3" height="28" rx="1.5" fill="{t["accent"]}"/></g></g>')
    term = (f'<rect x="72" y="226" width="{box_w:.0f}" height="54" rx="12" fill="{t["surface"]}" stroke="{t["border"]}"/>'
            f'{prompt}<g clip-path="url(#tc)">{"".join(roles)}</g>')

    sub = "".join(P(line, fill=t["muted"], family="body", weight=400, size=18.5, x=72, y=332 + i * 32)[0]
                  for i, line in enumerate(HERO_LINES))

    cx, cy = 995, 212
    aj, _ = P("AJ", fill=t["text"], family="display", weight=700, size=70, x=cx, y=cy + 24, anchor="middle", tracking=-0.02)
    mono_lbl, _ = P("ICPC · NASA AWG", fill=t["muted"], family="mono", weight=500, size=10.5, x=cx, y=cy + 50, anchor="middle", tracking=0.12)
    monogram = (
        f'<g class="spin"><polygon points="{hexpts(cx, cy, 136)}" fill="none" stroke="{t["border"]}" stroke-width="1.5" stroke-dasharray="3 9"/></g>'
        f'<g class="spin2"><polygon points="{hexpts(cx, cy, 114)}" fill="none" stroke="{t["accent"]}" stroke-opacity=".35" stroke-width="1.5"/></g>'
        f'<g class="orbit"><circle cx="{cx}" cy="{cy - 124}" r="11" fill="{t["accent"]}" opacity=".2"/><circle cx="{cx}" cy="{cy - 124}" r="5" fill="{t["accent"]}"/></g>'
        f'<polygon points="{hexpts(cx, cy, 96)}" fill="{t["surface"]}" stroke="url(#ink)" stroke-width="2.5"/>'
        f'{aj}{mono_lbl}')

    traces = ["M770 -10 V58 L812 100 H1210", "M640 430 V376 L700 316 H850 L884 282",
              "M1210 338 H1126 L1086 378 V430", "M905 -10 V28 L946 69"]
    tr = "".join(f'<path d="{d}" class="trace"/>' for d in traces)
    pulses = "".join(f'<path d="{d}" class="pulse p{i}"/>' for i, d in enumerate(traces))
    nodes = "".join(f'<circle cx="{x}" cy="{y}" r="4" class="node"/>' for x, y in [(812, 100), (884, 282), (1086, 378), (946, 69), (700, 316)])

    defs = (f'<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath>'
            f'<clipPath id="tc"><rect x="74" y="228" width="{box_w - 4:.0f}" height="50" rx="10"/></clipPath>'
            f'<clipPath id="nameclip"><path d="{name_d}"/></clipPath>'
            f'<pattern id="g" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.1" fill="{t["border"]}"/></pattern>'
            f'<radialGradient id="blobA"><stop offset="0" stop-color="{t["accent"]}" stop-opacity="{t["glow"]}"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="blobB"><stop offset="0" stop-color="{t["accent2"]}" stop-opacity="{t["glow"] * .6:.2f}"/><stop offset="1" stop-color="{t["accent2"]}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="{t["canvas"]}"/><stop offset=".6" stop-color="{t["canvas"]}" stop-opacity=".88"/><stop offset="1" stop-color="{t["canvas"]}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="sheen" x1="0" x2="1"><stop offset="0" stop-color="{t["accent2"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["accent2"]}" stop-opacity="{t["sheen"]}"/><stop offset="1" stop-color="{t["accent2"]}" stop-opacity="0"/></linearGradient>'
            + ink(t))
    style = (
        ".trace{fill:none;stroke:%(border)s;stroke-width:1.5}"
        ".pulse{fill:none;stroke:%(accent)s;stroke-width:2.2;stroke-linecap:round;stroke-dasharray:70 900;stroke-dashoffset:970;animation:run 5.5s cubic-bezier(.5,0,.5,1) infinite}"
        ".p1{animation-delay:1.4s}.p2{animation-delay:2.8s}.p3{animation-delay:4.1s}"
        "@keyframes run{to{stroke-dashoffset:0}}"
        ".node{fill:%(canvas)s;stroke:%(accent)s;stroke-width:2}"
        ".ping{fill:%(accent)s;opacity:.25;transform-box:fill-box;transform-origin:center;animation:ping 2.2s ease-out infinite}"
        "@keyframes ping{0%%{transform:scale(.5);opacity:.5}100%%{transform:scale(1.6);opacity:0}}"
        ".caret{animation:blink 1s steps(1) infinite}@keyframes blink{50%%{opacity:0}}"
        ".spin{transform-origin:995px 212px;animation:spin 60s linear infinite}"
        ".spin2{transform-origin:995px 212px;animation:spin 30s linear infinite reverse}"
        ".orbit{transform-origin:995px 212px;animation:spin 9s linear infinite}"
        "@keyframes spin{to{transform:rotate(360deg)}}"
        ".blobA{animation:driftA 18s ease-in-out infinite alternate}.blobB{animation:driftB 22s ease-in-out infinite alternate}"
        "@keyframes driftA{to{transform:translate(-140px,60px)}}@keyframes driftB{to{transform:translate(160px,-50px)}}"
        ".sheen{transform:translateX(-260px);animation:sheen 7s cubic-bezier(.6,0,.4,1) infinite}"
        "@keyframes sheen{0%%{transform:translateX(-260px)}45%%,100%%{transform:translateX(760px)}}"
    ) % t + "".join(css)

    body = (
        f'<g clip-path="url(#c)">'
        f'<rect width="{W}" height="{H}" fill="{t["canvas"]}"/>'
        f'<circle class="blobA" cx="980" cy="70" r="420" fill="url(#blobA)"/>'
        f'<circle class="blobB" cx="160" cy="430" r="340" fill="url(#blobB)"/>'
        f'<rect width="{W}" height="{H}" fill="url(#g)" opacity=".75"/>'
        f'{tr}{pulses}{nodes}'
        f'<rect width="780" height="{H}" fill="url(#fadeL)"/>'
        f'{monogram}</g>'
        f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="21.5" fill="none" stroke="{t["border"]}" stroke-width="1.5"/>'
        f'{pill}'
        f'<path fill="{t["text"]}" d="{name_d}"/>'
        f'<g clip-path="url(#nameclip)"><rect class="sheen" x="0" y="100" width="240" height="120" fill="url(#sheen)"/></g>'
        f'{term}{sub}')
    alt = ("Akshay Jadhav. 2× ICPC 2026, B.Tech CSE at Pimpri Chinchwad University, NASA AI/ML Analysis Working Group contributor. Builds "
           + ", ".join(ROLES) + ".")
    return svg(W, H, alt, body, defs, style)


# =============================================================== SECTION HEADERS
def header(t, idx, title, caption):
    W, H = 1200, 92
    bw = 52
    tp, tw = P(title, fill=t["text"], family="display", weight=700, size=38, x=bw + 20, y=58, tracking=-0.02)
    cap = caption.upper()
    cw = T.width(cap, "mono", 500, 12.5, 0.1)
    cp, _ = P(cap, fill=t["muted"], family="mono", weight=500, size=12.5, x=W, y=55, anchor="end", tracking=0.1)
    ip, _ = P(idx, fill=t["accent"], family="mono", weight=700, size=15, x=bw / 2, y=50.5, anchor="middle")
    x1, x2 = bw + 20 + tw + 26, W - cw - 26
    body = (f'<rect x="1" y="22" width="{bw - 2}" height="38" rx="10" fill="none" stroke="url(#ink)" stroke-width="1.5"/>{ip}{tp}'
            f'<line x1="{x1:.0f}" y1="45" x2="{x2:.0f}" y2="45" stroke="{t["border"]}" stroke-width="1.5" stroke-dasharray="2 6" stroke-linecap="round"/>'
            f'<g class="dot"><circle cx="{x1:.0f}" cy="45" r="7" fill="{t["accent"]}" opacity=".18"/><circle cx="{x1:.0f}" cy="45" r="3.5" fill="{t["accent"]}"/></g>{cp}')
    style = (f".dot{{animation:travel 6s cubic-bezier(.65,0,.35,1) infinite alternate}}"
             f"@keyframes travel{{to{{transform:translateX({x2 - x1:.0f}px)}}}}")
    return svg(W, H, title, body, ink(t), style)


# =============================================================== PROJECT CARDS
def card(p, i, t):
    W, H = 480, 280
    tag = p["tag"].upper()
    tgw = T.width(tag, "mono", 600, 10.5, 0.06) + 24
    tagp, _ = P(tag, fill=t["accent"], family="mono", weight=600, size=10.5, x=28 + tgw / 2, y=46.5, anchor="middle", tracking=0.06)
    title, _ = P(p["name"], fill=t["text"], family="display", weight=700, size=31, x=27, y=104, tracking=-0.02)
    lines = T.wrap(p["desc"], 420, "body", 400, 15.5)
    if len(lines) > 3:
        raise ValueError(f"{p['name']}: description wraps to {len(lines)} lines")
    desc = "".join(P(l, fill=t["muted"], family="body", weight=400, size=15.5, x=28, y=138 + k * 23.5)[0] for k, l in enumerate(lines))
    chips, x = [], 28
    for c in p["chips"]:
        w = T.width(c, "mono", 500, 12) + 24
        chips.append(f'<rect x="{x:.1f}" y="230" width="{w:.1f}" height="26" rx="13" fill="{t["accent"]}" fill-opacity=".09" stroke="{t["accent"]}" stroke-opacity=".3"/>'
                     + P(c, fill=t["accent"], family="mono", weight=500, size=12, x=x + w / 2, y=247.5, anchor="middle")[0])
        x += w + 8
    if x > 400:
        raise ValueError(f"{p['name']}: chips overflow ({x:.0f}px)")
    num_d, _ = T.path(f"{i + 1:02d}", "display", 700, 150, 470, 212, anchor="end", tracking=-0.04)
    body = (f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="16" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5"/>'
            f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="16" fill="url(#gl)"/>'
            f'<path d="{num_d}" fill="none" stroke="{t["border"]}" stroke-width="1.2" opacity=".6"/>'
            f'<rect x="28" y="0" width="64" height="3" rx="1.5" fill="url(#ink)"/>'
            f'<rect x="28" y="30" width="{tgw:.1f}" height="24" rx="12" fill="{t["accent"]}" fill-opacity=".08"/>{tagp}'
            f'{title}{desc}{"".join(chips)}'
            f'<g transform="translate(436 243)"><circle r="18" fill="{t["canvas"]}" stroke="{t["border"]}"/>'
            f'<path d="M-5 5 L5 -5 M-3 -5 H5 V3" fill="none" stroke="{t["text"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></g>')
    defs = (f'<radialGradient id="gl" cx="0%" cy="0%" r="75%"><stop offset="0" stop-color="{t["accent"]}" stop-opacity="{t["glow"] * .55:.2f}"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></radialGradient>' + ink(t))
    return svg(W, H, f'{p["name"]}: {p["desc"]}', body, defs)


# =============================================================== RECOGNITION BOARD
def tile(t, x, y, w, h, big, title, sub):
    out = [f'<rect x="{x + .75}" y="{y + .75}" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5"/>',
           P(big, fill="url(#inkv)", family="display", weight=700, size=54, x=x + 26, y=y + 78, tracking=-0.03)[0]]
    lines = T.wrap(title, w - 52, "body", 600, 16.5)
    if len(lines) > 2:
        raise ValueError(f"tile title too long: {title}")
    for k, line in enumerate(lines):
        out.append(P(line, fill=t["text"], family="body", weight=600, size=16.5, x=x + 26, y=y + 112 + k * 23)[0])
    out.append(P(sub, fill=t["muted"], family="mono", weight=500, size=11, x=x + 26, y=y + h - 26, tracking=0.06)[0])
    return "".join(out)


def recognition(t):
    W, gap = 1200, 16
    cw = (W - 3 * gap) / 4
    h1, h2 = 236, 196
    fw = 2 * cw + gap
    f = FEATURE_WIN
    feat = [f'<rect x=".75" y=".75" width="{fw - 1.5}" height="{h1 - 1.5}" rx="16" fill="{t["surface"]}" stroke="url(#ink)" stroke-width="1.5"/>',
            f'<rect x=".75" y=".75" width="{fw - 1.5}" height="{h1 - 1.5}" rx="16" fill="url(#fglow)"/>',
            P(f["kicker"], fill=t["accent"], family="mono", weight=600, size=11.5, x=28, y=42, tracking=0.1)[0],
            P(f["big"], fill="url(#inkv)", family="display", weight=700, size=118, x=20, y=176, tracking=-0.04)[0]]
    for k, line in enumerate(f["title"]):
        feat.append(P(line, fill=t["text"], family="display", weight=700, size=25, x=200, y=114 + k * 30, tracking=-0.01)[0])
    for k, line in enumerate(f["sub"]):
        feat.append(P(line, fill=t["muted"], family="body", weight=400, size=14.5, x=200, y=180 + k * 21)[0])
    # six balloons, one per solved problem (an ICPC tradition)
    for k in range(6):
        c = t["accent"] if k % 2 == 0 else t["accent2"]
        bx, by = 360 + k * 36, 46 + (k % 2) * 9
        feat.append(f'<g class="b b{k}"><path d="M{bx} {by + 15} q -3 12 2 24" fill="none" stroke="{t["muted"]}" stroke-opacity=".6" stroke-width="1"/>'
                    f'<ellipse cx="{bx}" cy="{by}" rx="11" ry="14" fill="{c}" fill-opacity="{.95 - k * .06:.2f}"/>'
                    f'<ellipse cx="{bx - 4}" cy="{by - 5}" rx="3" ry="4.5" fill="#fff" opacity=".35"/>'
                    f'<path d="M{bx - 3} {by + 16} h6 l-3 -3 z" fill="{c}"/></g>')
    parts = ["".join(feat)]
    x = fw + gap
    for big, title, sub in WINS_TOP:
        parts.append(tile(t, x, 0, cw, h1, big, title, sub)); x += cw + gap
    for k, (big, title, sub) in enumerate(WINS_BOTTOM):
        parts.append(tile(t, k * (cw + gap), h1 + gap, cw, h2, big, title, sub))
    H = h1 + gap + h2
    style = ".b{animation:bob 3.2s ease-in-out infinite alternate}" + "".join(
        f".b{k}{{animation-delay:{-k * .55:.2f}s}}" for k in range(6)) + "@keyframes bob{to{transform:translateY(-7px)}}"
    defs = (ink(t) + ink(t, "inkv", vertical=True) +
            f'<radialGradient id="fglow" cx="100%" cy="0%" r="80%"><stop offset="0" stop-color="{t["accent"]}" stop-opacity="{t["glow"] * .7:.2f}"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></radialGradient>')
    alt = ("#4 in the ICPC RSU Intercontinental Programming Contest 2026 with Team HACK-2-WIN. " +
           " ".join(f"{b}: {ti} ({s.lower()})." for b, ti, s in WINS_TOP + WINS_BOTTOM))
    return svg(W, int(H), alt, "".join(parts), defs, style)


# =============================================================== EXPERIENCE
def experience(t):
    W, colw, gap, row, top = 1200, 584, 32, 82, 54
    rows = max(len(c[1]) for c in EXPERIENCE)
    H = top + rows * row - 8
    parts = []
    for ci, (label, items) in enumerate(EXPERIENCE):
        x0 = ci * (colw + gap)
        parts.append(P(label, fill=t["muted"], family="mono", weight=600, size=12, x=x0, y=20, tracking=0.12)[0])
        parts.append(f'<line x1="{x0 + 8}" y1="{top + 10}" x2="{x0 + 8}" y2="{top + (len(items) - 1) * row + 10}" stroke="{t["border"]}" stroke-width="1.5"/>')
        for k, (role, org, dates, now) in enumerate(items):
            y = top + k * row
            node = (f'<circle cx="{x0 + 8}" cy="{y + 10}" r="12" class="ping"/><circle cx="{x0 + 8}" cy="{y + 10}" r="6" fill="{t["accent"]}"/>' if now else
                    f'<circle cx="{x0 + 8}" cy="{y + 10}" r="5.5" fill="{t["canvas"]}" stroke="{t["muted"]}" stroke-width="1.5"/>')
            rp, rw = P(role, fill=t["text"], family="display", weight=600, size=21, x=x0 + 32, y=y + 17, tracking=-0.01)
            op, ow = P(org, fill=t["muted"], family="body", weight=400, size=15, x=x0 + 32, y=y + 44)
            dw = T.width(dates, "mono", 500, 11.5, 0.06) + (46 if now else 0)
            if x0 + 32 + ow + 20 > x0 + colw - dw or x0 + 32 + rw > x0 + colw:
                raise ValueError(f"experience row overflows: {role}")
            dx = x0 + colw - (46 if now else 0)
            dp = P(dates, fill=t["muted"], family="mono", weight=500, size=11.5, x=dx, y=y + 43, anchor="end", tracking=0.06)[0]
            badge = ""
            if now:
                badge = (f'<rect x="{x0 + colw - 38}" y="{y + 29}" width="38" height="19" rx="9.5" fill="{t["accent"]}" fill-opacity=".14"/>'
                         + P("NOW", fill=t["accent"], family="mono", weight=700, size=10, x=x0 + colw - 19, y=y + 42.5, anchor="middle", tracking=0.08)[0])
            parts.append(node + rp + op + dp + badge)
            if k < len(items) - 1:
                parts.append(f'<line x1="{x0 + 32}" y1="{y + row - 18}" x2="{x0 + colw}" y2="{y + row - 18}" stroke="{t["faint"]}" stroke-width="1"/>')
    style = (".ping{fill:%(accent)s;opacity:.25;transform-box:fill-box;transform-origin:center;animation:ping 2.2s ease-out infinite}"
             "@keyframes ping{0%%{transform:scale(.5);opacity:.5}100%%{transform:scale(1.5);opacity:0}}") % t
    alt = " ".join(f"{label.title()}: " + "; ".join(f"{r}, {o} ({d.replace(' —', ' to present')})" for r, o, d, n in items) + "." for label, items in EXPERIENCE)
    return svg(W, H, alt, "".join(parts), "", style)


# =============================================================== FOOTER
def footer(t):
    W, H = 1200, 150
    q, _ = P(FOOTER[0], fill=t["text"], family="display", weight=700, size=34, x=W / 2, y=96, anchor="middle", tracking=-0.02)
    s, _ = P(FOOTER[1], fill=t["muted"], family="mono", weight=500, size=12, x=W / 2, y=130, anchor="middle", tracking=0.18)
    wave = "M0 36 C 150 12, 300 60, 450 36 S 750 12, 900 36 S 1050 60, 1200 36"
    body = (f'<path d="{wave}" fill="none" stroke="{t["border"]}" stroke-width="1.5"/>'
            f'<path class="w" d="{wave}" fill="none" stroke="url(#fade)" stroke-width="2.5" stroke-linecap="round"/>{q}{s}')
    defs = (f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{t["accent"]}" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="{t["accent"]}"/><stop offset="1" stop-color="{t["accent2"]}" stop-opacity="0"/></linearGradient>')
    style = ".w{stroke-dasharray:220 1100;animation:flow 6s linear infinite}@keyframes flow{from{stroke-dashoffset:1320}to{stroke-dashoffset:0}}"
    return svg(W, H, FOOTER[0], body, defs, style)


if __name__ == "__main__":
    for name, t in THEMES.items():
        write(f"hero-{name}.svg", hero, t)
        write(f"recognition-{name}.svg", recognition, t)
        write(f"experience-{name}.svg", experience, t)
        write(f"footer-{name}.svg", footer, t)
        for slug, idx, title, cap in SECTIONS:
            write(f"h-{slug}-{name}.svg", header, t, idx, title, cap)
        for i, p in enumerate(PROJECTS):
            write(f"project-{p['slug']}-{name}.svg", card, p, i, t)
    print("built", len(os.listdir(OUT)), "files in", os.path.abspath(OUT))
