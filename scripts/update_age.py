#!/usr/bin/env python3
"""Automatically calculate Willyan's age (born 2004-10-20) and update READMEs and SVG badges."""

import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

BIRTH_YEAR = 2004
BIRTH_MONTH = 10
BIRTH_DAY = 20
TZ = ZoneInfo("America/Sao_Paulo")

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)


def calculate_age(today: datetime | None = None) -> int:
    now = today or datetime.now(TZ)
    age = now.year - BIRTH_YEAR
    if (now.month, now.day) < (BIRTH_MONTH, BIRTH_DAY):
        age -= 1
    return age


def build_age_badge(age: int, lang: str) -> str:
    label = "IDADE" if lang == "pt" else "AGE"
    value = f"{age} anos" if lang == "pt" else f"{age} yrs"
    width = 132 if lang == "pt" else 118
    val_x = 60 + (width - 60) / 2
    return f'''<svg width="{width}" height="28" viewBox="0 0 {width} 28" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}: {value}">
  <rect x="0.5" y="0.5" width="{width - 1}" height="27" rx="6" fill="#1f2335" stroke="#3b4261" stroke-width="1"/>
  <path d="M1 6C1 3.23858 3.23858 1 6 1H60V27H6C3.23858 27 1 24.7614 1 22V6Z" fill="#24283b"/>
  <text x="30.5" y="18" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700" fill="#7aa2f7" letter-spacing="0.8">{label}</text>
  <text x="{val_x:.1f}" y="18" text-anchor="middle" font-family="'Segoe UI', system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="#c0caf5">{value}</text>
</svg>
'''


def update_markdown(path: Path, tag: str, age: int) -> bool:
    if not path.exists():
        return False
    original = path.read_text(encoding="utf-8")
    pattern = re.compile(rf"(<!-- {tag} -->)(.*?)(<!-- /{tag} -->)")
    updated, count = pattern.subn(rf"\g<1>{age}\g<3>", original)
    if count and updated != original:
        path.write_text(updated, encoding="utf-8")
        return True
    return False


def main() -> None:
    now = datetime.now(TZ)
    age = calculate_age(now)

    badge_pt = ASSETS / "age-pt.svg"
    badge_en = ASSETS / "age-en.svg"
    badge_pt.write_text(build_age_badge(age, "pt"), encoding="utf-8")
    badge_en.write_text(build_age_badge(age, "en"), encoding="utf-8")

    changed_pt = update_markdown(ROOT / "README.md", "AGE_PT", age)
    changed_en = update_markdown(ROOT / "README.en.md", "AGE_EN", age)

    print(f"Date (BRT): {now.strftime('%Y-%m-%d')} | Age: {age} | README.md updated: {changed_pt} | README.en.md updated: {changed_en}")


if __name__ == "__main__":
    main()
