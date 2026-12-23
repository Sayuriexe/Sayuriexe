#!/usr/bin/env python3
"""Generate custom Tokyo Night SVG assets for the Sayuriexe GitHub profile."""

from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

# Exact byte counts from GitHub metadata across all 6 repositories (2 public + 4 private)
# Snapshot date: December 2026
LANGUAGES = [
    {"name": "TypeScript", "bytes": 495611, "color": "#7aa2f7"},
    {"name": "CSS", "bytes": 88610, "color": "#bb9af7"},
    {"name": "Shell", "bytes": 57076, "color": "#9ece6a"},
    {"name": "JavaScript", "bytes": 55728, "color": "#e0af68"},
    {"name": "HTML", "bytes": 6319, "color": "#f7768e"},
    {"name": "Dockerfile", "bytes": 1210, "color": "#7dcfff"},
]

TOTAL_BYTES = sum(lang["bytes"] for lang in LANGUAGES)

PROJECTS = [
    {
        "slug": "pitygg",
        "name": "pitygg-app",
        "visibility_pt": "Privado",
        "visibility_en": "Private",
        "date_pt": "Dez 2026",
        "date_en": "Dec 2026",
        "desc_pt": "App mobile-first estilo OP.GG / Mobalytics para jogos gacha",
        "desc2_pt": "(React, Vite, Tailwind, Capacitor, Supabase e Gemini API).",
        "desc_en": "Mobile-first OP.GG / Mobalytics-style app for gacha games",
        "desc2_en": "(React, Vite, Tailwind, Capacitor, Supabase & Gemini API).",
        "langs": [
            ("TypeScript", 207380, "#7aa2f7"),
            ("CSS", 28130, "#bb9af7"),
            ("JavaScript", 5657, "#e0af68"),
            ("HTML", 1250, "#f7768e"),
        ],
        "accent": "#7aa2f7",
    },
    {
        "slug": "sandycases",
        "name": "catalogo-sandycases",
        "visibility_pt": "Privado",
        "visibility_en": "Private",
        "date_pt": "Dez 2026",
        "date_en": "Dec 2026",
        "desc_pt": "Catálogo fullstack com painel admin, CSV e upload S3/local",
        "desc2_pt": "em Next.js 15, Prisma, PostgreSQL, Docker e Playwright.",
        "desc_en": "Fullstack catalog with admin panel, CSV & S3/local uploads",
        "desc2_en": "built with Next.js 15, Prisma, PostgreSQL & Docker.",
        "langs": [
            ("TypeScript", 288231, "#7aa2f7"),
            ("CSS", 45821, "#bb9af7"),
            ("Dockerfile", 1210, "#7dcfff"),
            ("JavaScript", 595, "#e0af68"),
        ],
        "accent": "#bb9af7",
    },
    {
        "slug": "minecraft",
        "name": "sadbaile-minecraft",
        "visibility_pt": "Privado",
        "visibility_en": "Private",
        "date_pt": "Dez 2026",
        "date_en": "Dec 2026",
        "desc_pt": "Infraestrutura ARM64 na Oracle Cloud (Shell, systemd,",
        "desc2_pt": "Caddy HTTPS, backups via rclone/Drive e DiscordSRV).",
        "desc_en": "ARM64 Oracle Cloud infra with Shell, systemd, Caddy HTTPS,",
        "desc2_en": "automated rclone backups to Drive & DiscordSRV setup.",
        "langs": [
            ("Shell", 57076, "#9ece6a"),
        ],
        "accent": "#9ece6a",
    },
    {
        "slug": "shp",
        "name": "shp-insights",
        "visibility_pt": "Privado",
        "visibility_en": "Private",
        "date_pt": "Ago 2026",
        "date_en": "Aug 2026",
        "desc_pt": "Extensão Chrome (MV3) para vendedores da Shopee simularem",
        "desc2_pt": "preços, comissões, impostos e lucro direto no anúncio.",
        "desc_en": "Chrome Extension (MV3) for Shopee sellers to simulate",
        "desc2_en": "pricing, fees, taxes & net margin right on the page.",
        "langs": [
            ("JavaScript", 49476, "#e0af68"),
            ("CSS", 12887, "#bb9af7"),
        ],
        "accent": "#e0af68",
    },
]


def fmt_size(num_bytes: int) -> str:
    if num_bytes >= 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes} B"


def build_banner(lang: str) -> str:
    if lang == "pt":
        role = "DESENVOLVEDOR FULLSTACK"
        subtitle = "TypeScript · React · Next.js · Docker · Shell · São Paulo, Brasil"
        status = "Aberto a novos desafios"
    else:
        role = "FULLSTACK DEVELOPER"
        subtitle = "TypeScript · React · Next.js · Docker · Shell · São Paulo, Brazil"
        status = "Open to new challenges"

    return f'''<svg width="880" height="250" viewBox="0 0 880 250" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Willyan Henrique - Sayuriexe">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="880" y2="250" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0f111a"/>
      <stop offset="50%" stop-color="#1a1b26"/>
      <stop offset="100%" stop-color="#1f2335"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0" y1="0" x2="880" y2="250" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#7aa2f7" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#bb9af7" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#7dcfff" stop-opacity="0.55"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#c0caf5"/>
      <stop offset="48%" stop-color="#7aa2f7"/>
      <stop offset="100%" stop-color="#bb9af7"/>
    </linearGradient>
    <linearGradient id="accentLine" x1="0" y1="0" x2="880" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#7aa2f7" stop-opacity="0"/>
      <stop offset="25%" stop-color="#7aa2f7" stop-opacity="0.8"/>
      <stop offset="55%" stop-color="#bb9af7" stop-opacity="0.9"/>
      <stop offset="80%" stop-color="#7dcfff" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#7dcfff" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="glowBlue" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#7aa2f7" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#7aa2f7" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowPurple" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#bb9af7" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#bb9af7" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowCyan" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#7dcfff" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#7dcfff" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#292e42" stroke-width="0.6" stroke-opacity="0.45"/>
    </pattern>
    <clipPath id="cardClip">
      <rect x="1" y="1" width="878" height="248" rx="18"/>
    </clipPath>
    <style>
      .mono {{ font-family: 'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      .sans {{ font-family: 'Segoe UI', system-ui, -apple-system, 'Helvetica Neue', Arial, sans-serif; }}
      @keyframes floatA {{
        0%, 100% {{ transform: translate(0px, 0px); opacity: 0.9; }}
        50% {{ transform: translate(18px, 10px); opacity: 1; }}
      }}
      @keyframes floatB {{
        0%, 100% {{ transform: translate(0px, 0px); opacity: 0.85; }}
        50% {{ transform: translate(-16px, -12px); opacity: 1; }}
      }}
      @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
      @keyframes blink {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      .glow-a {{ animation: floatA 9s ease-in-out infinite; }}
      .glow-b {{ animation: floatB 11s ease-in-out infinite; }}
      .status-dot {{ animation: pulseDot 2.2s ease-in-out infinite; }}
      .cursor {{ animation: blink 1.1s steps(1, end) infinite; }}
    </style>
  </defs>

  <g clip-path="url(#cardClip)">
    <!-- Base gradient -->
    <rect width="880" height="250" fill="url(#bg)"/>
    <!-- Subtle grid -->
    <rect width="880" height="250" fill="url(#grid)"/>

    <!-- Ambient Tokyo Night aurora blobs -->
    <ellipse class="glow-a" cx="170" cy="70" rx="260" ry="150" fill="url(#glowBlue)"/>
    <ellipse class="glow-b" cx="720" cy="180" rx="280" ry="160" fill="url(#glowPurple)"/>
    <ellipse cx="470" cy="240" rx="220" ry="100" fill="url(#glowCyan)"/>

    <!-- Top terminal header bar -->
    <rect x="0" y="0" width="880" height="38" fill="#16161e" fill-opacity="0.72"/>
    <line x1="0" y1="38" x2="880" y2="38" stroke="#292e42" stroke-width="1"/>
    <circle cx="26" cy="19" r="5.5" fill="#f7768e"/>
    <circle cx="44" cy="19" r="5.5" fill="#e0af68"/>
    <circle cx="62" cy="19" r="5.5" fill="#9ece6a"/>
    <text x="84" y="23" class="mono" font-size="11.5" fill="#565f89">~/sayuriexe/profile</text>
    <text x="228" y="23" class="mono" font-size="11.5" fill="#7aa2f7">main</text>

    <!-- Status pill on top right -->
    <rect x="676" y="8" width="182" height="22" rx="11" fill="#1f2335" stroke="#3b4261" stroke-width="1"/>
    <circle class="status-dot" cx="692" cy="19" r="3.5" fill="#9ece6a"/>
    <text x="703" y="23" class="mono" font-size="10.5" fill="#a9b1d6">{escape(status)}</text>

    <!-- Role chip -->
    <rect x="52" y="64" width="218" height="24" rx="12" fill="#24283b" stroke="#7aa2f7" stroke-opacity="0.45" stroke-width="1"/>
    <text x="66" y="80" class="mono" font-size="11" font-weight="600" fill="#7dcfff" letter-spacing="1.2">&lt; {escape(role)} /&gt;</text>

    <!-- Main heading -->
    <text x="50" y="138" class="sans" font-size="46" font-weight="800" fill="url(#titleGrad)" letter-spacing="-0.6">Willyan Henrique</text>
    <rect x="468" y="106" width="118" height="32" rx="10" fill="#24283b" stroke="#bb9af7" stroke-opacity="0.55" stroke-width="1"/>
    <text x="527" y="127" text-anchor="middle" class="mono" font-size="14" font-weight="600" fill="#bb9af7">@Sayuriexe</text>

    <!-- Subtitle -->
    <text x="52" y="176" class="sans" font-size="15.5" fill="#a9b1d6">{escape(subtitle)}</text>

    <!-- Terminal prompt footer line -->
    <text x="52" y="212" class="mono" font-size="12.5" fill="#9ece6a">❯</text>
    <text x="68" y="212" class="mono" font-size="12.5" fill="#7aa2f7">whoami</text>
    <text x="122" y="212" class="mono" font-size="12.5" fill="#565f89">—</text>
    <text x="138" y="212" class="mono" font-size="12.5" fill="#c0caf5">sayuri · fullstack · code, coffee &amp; clean UI</text>
    <rect class="cursor" x="488" y="200" width="7" height="14" rx="1" fill="#7dcfff"/>

    <!-- Minimal geometric emblem on right side -->
    <g transform="translate(725, 68)" opacity="0.92">
      <rect x="0" y="0" width="112" height="112" rx="22" fill="#16161e" fill-opacity="0.6" stroke="#3b4261" stroke-width="1.2"/>
      <polygon points="56,22 86,39 86,73 56,90 26,73 26,39" fill="none" stroke="#7aa2f7" stroke-width="2" stroke-opacity="0.8"/>
      <polygon points="56,33 76,45 76,67 56,79 36,67 36,45" fill="#7aa2f7" fill-opacity="0.12" stroke="#bb9af7" stroke-width="1.4"/>
      <text x="56" y="62" text-anchor="middle" class="mono" font-size="19" font-weight="700" fill="#c0caf5">&lt;/&gt;</text>
      <circle cx="56" cy="22" r="3" fill="#7dcfff"/>
      <circle cx="86" cy="73" r="3" fill="#bb9af7"/>
      <circle cx="26" cy="73" r="3" fill="#9ece6a"/>
    </g>

    <!-- Bottom accent bar -->
    <rect x="0" y="246" width="880" height="4" fill="url(#accentLine)"/>
  </g>

  <!-- Crisp outer border -->
  <rect x="1" y="1" width="878" height="248" rx="18" stroke="url(#borderGrad)" stroke-width="1.2"/>
</svg>
'''


def build_divider() -> str:
    return '''<svg width="880" height="20" viewBox="0 0 880 20" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-hidden="true">
  <defs>
    <linearGradient id="divGrad" x1="0" y1="0" x2="880" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#7aa2f7" stop-opacity="0"/>
      <stop offset="25%" stop-color="#7aa2f7" stop-opacity="0.5"/>
      <stop offset="50%" stop-color="#bb9af7" stop-opacity="0.9"/>
      <stop offset="75%" stop-color="#7dcfff" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#7dcfff" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="20" y1="10" x2="424" y2="10" stroke="url(#divGrad)" stroke-width="1.4"/>
  <polygon points="440,3 447,10 440,17 433,10" fill="#1a1b26" stroke="#bb9af7" stroke-width="1.4"/>
  <circle cx="440" cy="10" r="2" fill="#7dcfff"/>
  <line x1="456" y1="10" x2="860" y2="10" stroke="url(#divGrad)" stroke-width="1.4"/>
</svg>
'''


def build_languages_svg(lang_mode: str) -> str:
    if lang_mode == "pt":
        title = "Distribuição Real de Linguagens"
        subtitle = "Calculada pelos bytes de código de todos os 6 repositórios (públicos + privados)"
        pill = "6 repos · 4 privados"
        footer = f"Volume total analisado: {fmt_size(TOTAL_BYTES)}  ·  Atualizado em Dez 2026"
    else:
        title = "Real Language Breakdown"
        subtitle = "Calculated from source bytes across all 6 repositories (public + private)"
        pill = "6 repos · 4 private"
        footer = f"Total volume analyzed: {fmt_size(TOTAL_BYTES)}  ·  Updated Dec 2026"

    bar_x = 32
    bar_y = 86
    bar_w = 816
    bar_h = 18

    segments = []
    cur_x = float(bar_x)
    for i, item in enumerate(LANGUAGES):
        seg_w = (item["bytes"] / TOTAL_BYTES) * bar_w
        if i == len(LANGUAGES) - 1:
            seg_w = (bar_x + bar_w) - cur_x
        segments.append(
            f'<rect x="{cur_x:.2f}" y="{bar_y}" width="{max(seg_w, 2.0):.2f}" height="{bar_h}" fill="{item["color"]}"/>'
        )
        cur_x += seg_w

    rows = []
    for i, item in enumerate(LANGUAGES):
        col = i % 2
        row = i // 2
        x = 32 + col * 420
        y = 128 + row * 34
        pct = (item["bytes"] / TOTAL_BYTES) * 100
        track_w = 160
        fill_w = max((pct / 100) * track_w, 3)
        rows.append(f'''
    <g transform="translate({x}, {y})">
      <circle cx="6" cy="9" r="5" fill="{item['color']}"/>
      <text x="20" y="13" class="sans" font-size="13.5" font-weight="600" fill="#c0caf5">{escape(item['name'])}</text>
      <rect x="132" y="5" width="{track_w}" height="8" rx="4" fill="#292e42"/>
      <rect x="132" y="5" width="{fill_w:.1f}" height="8" rx="4" fill="{item['color']}"/>
      <text x="306" y="13" class="mono" font-size="12" font-weight="600" fill="#a9b1d6">{pct:4.1f}%</text>
      <text x="394" y="13" text-anchor="end" class="mono" font-size="11" fill="#565f89">{fmt_size(item['bytes'])}</text>
    </g>''')

    return f'''<svg width="880" height="264" viewBox="0 0 880 264" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{escape(title)}">
  <defs>
    <linearGradient id="lbg" x1="0" y1="0" x2="880" y2="264" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#16161e"/>
      <stop offset="100%" stop-color="#1f2335"/>
    </linearGradient>
    <clipPath id="barClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="9"/>
    </clipPath>
    <style>
      .mono {{ font-family: 'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      .sans {{ font-family: 'Segoe UI', system-ui, -apple-system, 'Helvetica Neue', Arial, sans-serif; }}
    </style>
  </defs>

  <rect x="1" y="1" width="878" height="262" rx="16" fill="url(#lbg)" stroke="#292e42" stroke-width="1.2"/>

  <!-- Header -->
  <text x="32" y="42" class="sans" font-size="19" font-weight="700" fill="#c0caf5">{escape(title)}</text>
  <text x="32" y="64" class="sans" font-size="12.5" fill="#787c99">{escape(subtitle)}</text>

  <!-- Pill badge -->
  <rect x="692" y="26" width="156" height="28" rx="14" fill="#24283b" stroke="#7aa2f7" stroke-opacity="0.45" stroke-width="1"/>
  <text x="770" y="44" text-anchor="middle" class="mono" font-size="11.5" font-weight="600" fill="#7dcfff">{escape(pill)}</text>

  <!-- Stacked progress bar -->
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="9" fill="#292e42"/>
  <g clip-path="url(#barClip)">
    {''.join(segments)}
  </g>

  <!-- Language grid -->
  {''.join(rows)}

  <!-- Footer -->
  <line x1="32" y1="230" x2="848" y2="230" stroke="#292e42" stroke-width="1"/>
  <text x="32" y="249" class="mono" font-size="10.8" fill="#565f89">{escape(footer)}</text>
</svg>
'''


def build_project_card(proj: dict, lang_mode: str) -> str:
    vis = proj["visibility_pt"] if lang_mode == "pt" else proj["visibility_en"]
    date = proj["date_pt"] if lang_mode == "pt" else proj["date_en"]
    desc1 = proj["desc_pt"] if lang_mode == "pt" else proj["desc_en"]
    desc2 = proj["desc2_pt"] if lang_mode == "pt" else proj["desc2_en"]

    total = sum(size for _, size, _ in proj["langs"])
    bar_x, bar_y, bar_w, bar_h = 22, 114, 376, 6

    segments = []
    cur_x = float(bar_x)
    for i, (_, size, color) in enumerate(proj["langs"]):
        sw = (size / total) * bar_w
        if i == len(proj["langs"]) - 1:
            sw = (bar_x + bar_w) - cur_x
        segments.append(
            f'<rect x="{cur_x:.2f}" y="{bar_y}" width="{max(sw, 2.0):.2f}" height="{bar_h}" fill="{color}"/>'
        )
        cur_x += sw

    short_names = {"JavaScript": "JS", "TypeScript": "TypeScript", "Dockerfile": "Docker"}
    legend_items = []
    lx = 22
    for name, size, color in proj["langs"]:
        pct = (size / total) * 100
        pct_str = "<1%" if pct < 1.0 else f"{pct:.0f}%"
        label = f"{short_names.get(name, name)} {pct_str}"
        legend_items.append(f'<circle cx="{lx + 4}" cy="136" r="3.5" fill="{color}"/>')
        legend_items.append(
            f'<text x="{lx + 12}" y="140" class="mono" font-size="10.2" fill="#a9b1d6">{escape(label)}</text>'
        )
        lx += len(label) * 6.3 + 22

    return f'''<svg width="420" height="162" viewBox="0 0 420 162" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{escape(proj['name'])}">
  <defs>
    <linearGradient id="cbg_{proj['slug']}" x1="0" y1="0" x2="420" y2="162" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#16161e"/>
      <stop offset="100%" stop-color="#1f2335"/>
    </linearGradient>
    <clipPath id="pbar_{proj['slug']}">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="3"/>
    </clipPath>
    <style>
      .mono {{ font-family: 'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      .sans {{ font-family: 'Segoe UI', system-ui, -apple-system, 'Helvetica Neue', Arial, sans-serif; }}
    </style>
  </defs>

  <rect x="1" y="1" width="418" height="160" rx="14" fill="url(#cbg_{proj['slug']})" stroke="#292e42" stroke-width="1.2"/>
  <rect x="1" y="1" width="418" height="3.5" rx="2" fill="{proj['accent']}" fill-opacity="0.85"/>

  <!-- Icon + Title -->
  <rect x="20" y="20" width="28" height="28" rx="8" fill="#24283b" stroke="#3b4261" stroke-width="1"/>
  <path d="M29 31.5V29.5C29 27.01 31.01 25 33.5 25C35.99 25 38 27.01 38 29.5V31.5M27.5 31.5H39.5C40.05 31.5 40.5 31.95 40.5 32.5V40C40.5 40.55 40.05 41 39.5 41H27.5C26.95 41 26.5 40.55 26.5 40V32.5C26.5 31.95 26.95 31.5 27.5 31.5Z" stroke="{proj['accent']}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" fill="none" transform="translate(0.5, 1)"/>

  <text x="58" y="34" class="mono" font-size="14.5" font-weight="700" fill="#c0caf5">{escape(proj['name'])}</text>
  <text x="58" y="49" class="mono" font-size="10.2" fill="#565f89">{escape(date)}</text>

  <!-- Private pill -->
  <rect x="334" y="23" width="66" height="22" rx="11" fill="#24283b" stroke="{proj['accent']}" stroke-opacity="0.45" stroke-width="1"/>
  <text x="367" y="38" text-anchor="middle" class="mono" font-size="10" font-weight="600" fill="{proj['accent']}">{escape(vis)}</text>

  <!-- Description -->
  <text x="22" y="76" class="sans" font-size="11.7" fill="#a9b1d6">{escape(desc1)}</text>
  <text x="22" y="95" class="sans" font-size="11.7" fill="#a9b1d6">{escape(desc2)}</text>

  <!-- Language bar -->
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="3" fill="#292e42"/>
  <g clip-path="url(#pbar_{proj['slug']})">
    {''.join(segments)}
  </g>

  <!-- Language legend -->
  {''.join(legend_items)}
</svg>
'''


def main() -> None:
    (ASSETS / "banner-pt.svg").write_text(build_banner("pt"), encoding="utf-8")
    (ASSETS / "banner-en.svg").write_text(build_banner("en"), encoding="utf-8")
    (ASSETS / "divider.svg").write_text(build_divider(), encoding="utf-8")
    (ASSETS / "languages-pt.svg").write_text(build_languages_svg("pt"), encoding="utf-8")
    (ASSETS / "languages-en.svg").write_text(build_languages_svg("en"), encoding="utf-8")

    for proj in PROJECTS:
        (ASSETS / f"card-{proj['slug']}-pt.svg").write_text(build_project_card(proj, "pt"), encoding="utf-8")
        (ASSETS / f"card-{proj['slug']}-en.svg").write_text(build_project_card(proj, "en"), encoding="utf-8")

    print(f"Generated SVG assets in {ASSETS}")


if __name__ == "__main__":
    main()
