"""Generates the themed SVG assets for the profile README (dark + light).

Usage: python3 scripts/build_assets.py assets
Edit the content lists (ROLES, PROJECTS, WINS) below, then re-run.
"""
import os, sys
from xml.sax.saxutils import escape as esc

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

# Tokens sit on top of GitHub's own canvas colours so every card feels native,
# with the orange from the original banner as the single brand accent.
THEMES = {
    "dark": dict(canvas="#0d1117", surface="#161b22", surface2="#11151c", border="#30363d",
                 text="#e6edf3", muted="#8d96a0", faint="#21262d",
                 accent="#ff6b2b", accent2="#ff9500", glow=0.22),
    "light": dict(canvas="#ffffff", surface="#f6f8fa", surface2="#ffffff", border="#d0d7de",
                  text="#1f2328", muted="#59636e", faint="#eaeef2",
                  accent="#e4561b", accent2="#c2410c", glow=0.12),
}

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg.strip() + "\n")


# ---------------------------------------------------------------- hero
ROLES = ["agentic AI pipelines.", "full-stack products.", "PWAs & developer tools.", "MVPs in 48 hours."]


def hero(t):
    n = len(ROLES)
    dur = n * 3  # 3s per role
    step = 100 / n
    roles = []
    for i, r in enumerate(ROLES):
        roles.append(
            f'<text class="role r{i}" x="0" y="0">{esc(r)}<tspan class="caret">_</tspan></text>')
    # each role: fade in, hold, fade out within its slot
    kf = (f"@keyframes cycle{{0%{{opacity:0;transform:translateY(10px)}}"
          f"{step*0.12:.2f}%{{opacity:1;transform:translateY(0)}}"
          f"{step*0.85:.2f}%{{opacity:1;transform:translateY(0)}}"
          f"{step:.2f}%{{opacity:0;transform:translateY(-10px)}}100%{{opacity:0}}}}")
    delays = "".join(f".r{i}{{animation-delay:{i*3}s}}" for i in range(n))

    # traces echo the circuit lines of the original banner
    traces = [
        "M760 -10 V60 L800 100 H1210",
        "M640 430 V370 L700 310 H840 L880 270",
        "M1210 330 H1120 L1080 370 V430",
        "M900 -10 V30 L940 70",
    ]
    base = "".join(f'<path d="{d}" class="trace"/>' for d in traces)
    pulse = "".join(f'<path d="{d}" class="pulse p{i}"/>' for i, d in enumerate(traces))
    nodes = "".join(f'<circle cx="{x}" cy="{y}" r="4" class="node"/>' for x, y in
                    [(800, 100), (880, 270), (1080, 370), (940, 70), (700, 310)])

    # hexagon monogram
    import math
    def hexpts(cx, cy, r):
        return " ".join(f"{cx + r*math.cos(math.radians(60*k-90)):.1f},{cy + r*math.sin(math.radians(60*k-90)):.1f}" for k in range(6))
    cx, cy = 985, 205

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="400" viewBox="0 0 1200 400" role="img" aria-labelledby="t d">
<title id="t">Akshay Jadhav</title>
<desc id="d">Computer engineering student in Pune, India. Builds agentic AI pipelines, full-stack products, PWAs and developer tools.</desc>
<defs>
  <clipPath id="c"><rect width="1200" height="400" rx="20"/></clipPath>
  <pattern id="g" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.2" fill="{t['border']}"/></pattern>
  <radialGradient id="glowA" cx="82%" cy="10%" r="60%"><stop offset="0" stop-color="{t['accent']}" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></radialGradient>
  <radialGradient id="glowB" cx="5%" cy="100%" r="45%"><stop offset="0" stop-color="{t['accent2']}" stop-opacity="{t['glow']*0.5:.2f}"/><stop offset="1" stop-color="{t['accent2']}" stop-opacity="0"/></radialGradient>
  <linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="{t['canvas']}" stop-opacity="1"/><stop offset=".55" stop-color="{t['canvas']}" stop-opacity=".85"/><stop offset="1" stop-color="{t['canvas']}" stop-opacity="0"/></linearGradient>
  <linearGradient id="ink" x1="0" x2="1"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient>
</defs>
<style>
  .sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}
  .trace{{fill:none;stroke:{t['border']};stroke-width:1.5}}
  .pulse{{fill:none;stroke:{t['accent']};stroke-width:2;stroke-linecap:round;stroke-dasharray:60 900;stroke-dashoffset:960;animation:run 5s linear infinite}}
  .p1{{animation-delay:1.3s}} .p2{{animation-delay:2.6s}} .p3{{animation-delay:3.7s}}
  @keyframes run{{to{{stroke-dashoffset:0}}}}
  .node{{fill:{t['canvas']};stroke:{t['accent']};stroke-width:2}}
  .dot{{fill:{t['accent']};animation:ping 2s ease-in-out infinite}}
  @keyframes ping{{50%{{opacity:.25}}}}
  .role{{font:600 30px {MONO};fill:url(#ink);opacity:0;animation:cycle {dur}s ease-in-out infinite}}
  {kf}
  .r0{{opacity:1}}
  {delays}
  .caret{{fill:{t['accent']};animation:blink 1s steps(1) infinite}}
  @keyframes blink{{50%{{fill-opacity:0}}}}
  .spin{{transform-box:fill-box;transform-origin:center;animation:spin 40s linear infinite}}
  .spin2{{transform-box:fill-box;transform-origin:center;animation:spin 24s linear infinite reverse}}
  @keyframes spin{{to{{transform:rotate(360deg)}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}} .r0{{opacity:1}} .pulse{{display:none}}}}
</style>
<g clip-path="url(#c)">
  <rect width="1200" height="400" fill="{t['canvas']}"/>
  <rect width="1200" height="400" fill="url(#g)" opacity=".7"/>
  <rect width="1200" height="400" fill="url(#glowA)"/>
  <rect width="1200" height="400" fill="url(#glowB)"/>
  {base}{pulse}{nodes}
  <rect width="760" height="400" fill="url(#fadeL)"/>

  <g class="spin"><polygon points="{hexpts(cx, cy, 128)}" fill="none" stroke="{t['border']}" stroke-width="1.5" stroke-dasharray="4 10"/></g>
  <g class="spin2"><polygon points="{hexpts(cx, cy, 108)}" fill="none" stroke="{t['accent']}" stroke-opacity=".35" stroke-width="1.5"/></g>
  <polygon points="{hexpts(cx, cy, 92)}" fill="{t['surface']}" stroke="url(#ink)" stroke-width="2.5"/>
  <text x="{cx}" y="{cy+24}" text-anchor="middle" class="sans" font-size="68" font-weight="800" letter-spacing="-2" fill="{t['text']}">AJ</text>
  <text x="{cx}" y="{cy+52}" text-anchor="middle" class="mono" font-size="12" letter-spacing="3" fill="{t['muted']}">PUNE · IN</text>
</g>
<rect x=".75" y=".75" width="1198.5" height="398.5" rx="19.5" fill="none" stroke="{t['border']}" stroke-width="1.5"/>

<g transform="translate(72 0)">
  <rect x="0" y="58" width="300" height="34" rx="17" fill="{t['surface']}" stroke="{t['border']}"/>
  <circle cx="20" cy="75" r="5" class="dot"/>
  <text x="34" y="80" class="mono" font-size="13" letter-spacing="1.5" fill="{t['muted']}">OPEN TO COLLABS · IST +5:30</text>

  <text x="-4" y="186" class="sans" font-size="84" font-weight="800" letter-spacing="-3" fill="{t['text']}">Akshay Jadhav</text>

  <text x="0" y="246" class="mono" font-size="30" fill="{t['muted']}">&gt; I build</text>
  <g transform="translate(184 246)">{''.join(roles)}</g>

  <text x="0" y="306" class="sans" font-size="19" fill="{t['muted']}">B.Tech Computer Engineering · Pimpri Chinchwad University</text>
  <text x="0" y="338" class="sans" font-size="19" fill="{t['muted']}">Google ELP Core Member · GDG Speaker · Co-founder, <tspan fill="{t['text']}" font-weight="600">Bloodline.exe</tspan></text>
</g>
</svg>"""


# ---------------------------------------------------------------- project cards
PROJECTS = [
    dict(slug="dispatchai", n="01", name="DispatchAI", tag="GCP RAPID AGENT HACKATHON",
         desc=["Autonomous data-pipeline orchestrator", "powered by Gemini 1.5 Pro, Google Cloud Run", "and Model Context Protocol servers."],
         chips=["Python", "Gemini", "Cloud Run", "MCP"]),
    dict(slug="sanjeevani", n="02", name="Sanjeevani", tag="HEALTH · AI",
         desc=["AI health & wellness platform: instant", "symptom analysis, health tracking and", "emergency responder alerts."],
         chips=["React", "Gemini", "Supabase"]),
    dict(slug="spendsense", n="03", name="SpendSense", tag="FINTECH · PWA",
         desc=["Smart progressive finance app, migrated", "from offline localStorage to Supabase.", "Partial repayments & receipt scanning."],
         chips=["React", "Tailwind", "Supabase", "PWA"]),
    dict(slug="civicax", n="04", name="CivicaX", tag="GOVTECH · AI",
         desc=["Smart governance & disaster response", "platform with three core modules and a", "liquid glassmorphic interface."],
         chips=["React", "Framer Motion", "AI APIs"]),
]

CW = 7.25  # approx advance of 12px monospace


def card(p, t):
    tag_w = len(p["tag"]) * 6.7 + 24
    chips, x = [], 28
    for c in p["chips"]:
        w = len(c) * CW + 24
        chips.append(f'<rect x="{x}" y="204" width="{w:.0f}" height="26" rx="13" fill="{t["accent"]}" fill-opacity=".1" stroke="{t["accent"]}" stroke-opacity=".35"/>'
                     f'<text x="{x + w/2:.1f}" y="221.5" text-anchor="middle" class="mono" font-size="12" fill="{t["accent"]}">{esc(c)}</text>')
        x += w + 8
    lines = "".join(f'<text x="28" y="{126 + i*25}" class="sans" font-size="17" fill="{t["muted"]}">{esc(l)}</text>' for i, l in enumerate(p["desc"]))
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="480" height="256" viewBox="0 0 480 256" role="img" aria-labelledby="t">
<title id="t">{esc(p['name'])}: {esc(' '.join(p['desc']))}</title>
<defs>
  <radialGradient id="gl" cx="0%" cy="0%" r="70%"><stop offset="0" stop-color="{t['accent']}" stop-opacity="{t['glow']*0.6:.2f}"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></radialGradient>
  <linearGradient id="ink" x1="0" x2="1"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient>
</defs>
<style>.sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}</style>
<rect x=".75" y=".75" width="478.5" height="254.5" rx="14" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.5"/>
<rect x=".75" y=".75" width="478.5" height="254.5" rx="14" fill="url(#gl)"/>
<rect x="28" y="0" width="56" height="3" rx="1.5" fill="url(#ink)"/>
<text x="28" y="44" class="mono" font-size="13" font-weight="700" fill="{t['accent']}">{p['n']}</text>
<rect x="{452 - tag_w:.0f}" y="26" width="{tag_w:.0f}" height="24" rx="12" fill="{t['canvas']}" stroke="{t['border']}"/>
<text x="{452 - tag_w/2:.1f}" y="42" text-anchor="middle" class="mono" font-size="11" letter-spacing=".5" fill="{t['muted']}">{esc(p['tag'])}</text>
<text x="27" y="88" class="sans" font-size="30" font-weight="700" letter-spacing="-.5" fill="{t['text']}">{esc(p['name'])}</text>
{lines}
{''.join(chips)}
<g transform="translate(432 217)"><circle r="17" fill="{t['canvas']}" stroke="{t['border']}"/><path d="M-5 5 L5 -5 M-3 -5 H5 V3" fill="none" stroke="{t['text']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></g>
</svg>"""


# ---------------------------------------------------------------- achievements strip
WINS = [
    ("Top 10", "ENNOVATE'X 2026", "Excellence Award · Grabit"),
    ("Top 100", "PST × Replit", "Global finalist"),
    ("Top 15k", "Google Big Code 2026", "Global rank"),
    ("GDG", "Speaker", "NASA OSDR data pipelines"),
]


def wins(t):
    cells = []
    w = 1200 / len(WINS)
    for i, (big, label, sub) in enumerate(WINS):
        x = i * w + 40
        sep = f'<line x1="{i*w}" y1="36" x2="{i*w}" y2="148" stroke="{t["border"]}"/>' if i else ""
        cells.append(f"""{sep}
<g>
  <text x="{x}" y="88" class="sans" font-size="50" font-weight="800" letter-spacing="-1.5" fill="url(#ink)">{esc(big)}</text>
  <text x="{x}" y="118" class="sans" font-size="17" font-weight="600" fill="{t['text']}">{esc(label)}</text>
  <text x="{x}" y="142" class="mono" font-size="12.5" fill="{t['muted']}">{esc(sub)}</text>
</g>""")
    alt = "; ".join(f"{b} {l} ({s})" for b, l, s in WINS)
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="184" viewBox="0 0 1200 184" role="img" aria-labelledby="t">
<title id="t">{esc(alt)}</title>
<defs><linearGradient id="ink" x1="0" x2="1"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient></defs>
<style>.sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}
</style>
<rect x=".75" y=".75" width="1198.5" height="182.5" rx="16" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.5"/>
{''.join(cells)}
</svg>"""


# ---------------------------------------------------------------- footer
def footer(t):
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="120" viewBox="0 0 1200 120" role="img" aria-labelledby="t">
<title id="t">Build things that actually matter, not just demos.</title>
<defs><linearGradient id="ink" x1="0" x2="1"><stop offset="0" stop-color="{t['accent']}" stop-opacity="0"/><stop offset=".5" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}" stop-opacity="0"/></linearGradient></defs>
<style>.sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}
.wave{{fill:none;stroke:url(#ink);stroke-width:2;stroke-dasharray:8 6;animation:flow 6s linear infinite}}
@keyframes flow{{to{{stroke-dashoffset:-140}}}}
{REDUCED}</style>
<path class="wave" d="M0 30 C 200 10, 400 50, 600 30 S 1000 10, 1200 30"/>
<text x="600" y="78" text-anchor="middle" class="sans" font-size="22" font-style="italic" fill="{t['text']}">“Build things that actually matter, not just demos.”</text>
<text x="600" y="106" text-anchor="middle" class="mono" font-size="12.5" letter-spacing="2" fill="{t['muted']}">AKSHAY JADHAV · PUNE, INDIA</text>
</svg>"""


for name, t in THEMES.items():
    write(f"hero-{name}.svg", hero(t))
    write(f"achievements-{name}.svg", wins(t))
    write(f"footer-{name}.svg", footer(t))
    for p in PROJECTS:
        write(f"project-{p['slug']}-{name}.svg", card(p, t))
print("ok", sorted(os.listdir(OUT)))
