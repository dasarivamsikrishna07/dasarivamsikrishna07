"""Generate assets/field-log.svg: contribution grid, streaks and languages.

Data comes straight from the GitHub GraphQL API, so the sheet needs no
third-party stats service. Run daily by .github/workflows/field-log.yml;
locally it uses GITHUB_TOKEN or falls back to `gh auth token`.

    python tools/stats.py
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import urllib.request
from collections import Counter
from datetime import UTC, date, datetime

from build import ACCENT, ACCENT_TEXT, BLUE, GRID_MAJOR, INK, INK_SOFT, OUT, PANEL, esc, paper, svg

USER = "dasarivamsikrishna07"

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      nodes { languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
        edges { size node { name } } } }
    }
  }
}
"""

LEVEL_OPACITY = {"FIRST_QUARTILE": 0.28, "SECOND_QUARTILE": 0.5, "THIRD_QUARTILE": 0.75, "FOURTH_QUARTILE": 1.0}
LANG_COLORS = [ACCENT, BLUE, INK, INK_SOFT, "#2E3A57"]


def token() -> str:
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        return tok
    return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()


def fetch() -> dict:
    body = json.dumps({"query": QUERY, "variables": {"login": USER}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token()}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if "errors" in payload:
        sys.exit(f"GraphQL error: {payload['errors']}")
    return payload["data"]["user"]


# ---------------------------------------------------------------- numbers

def streaks(days: list[dict]) -> tuple[int, int]:
    """(current, longest). Today with no contributions yet doesn't break the current streak."""
    counts = [d["contributionCount"] for d in days]
    longest = run = 0
    for c in counts:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)
    i = len(counts) - 1
    if i >= 0 and counts[i] == 0:
        i -= 1
    current = 0
    while i >= 0 and counts[i] > 0:
        current += 1
        i -= 1
    return current, longest


def languages(user: dict, top: int = 4) -> list[tuple[str, float]]:
    sizes: Counter[str] = Counter()
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            sizes[edge["node"]["name"]] += edge["size"]
    total = sum(sizes.values()) or 1
    ranked = [(name, n / total) for name, n in sizes.most_common()]
    head, rest = ranked[:top], sum(share for _, share in ranked[top:])
    return head + ([("Other", rest)] if rest > 0.005 else [])


# ---------------------------------------------------------------- drawing

def readout(x: int, y: int, value: str, label: str, unit: str, accent: bool = False) -> str:
    col = ACCENT if accent else INK
    return (
        f'<text x="{x}" y="{y}" class="serif" font-size="52" font-weight="700" fill="{col}">{esc(value)}</text>'
        f'<text x="{x + 10 + len(value) * 32}" y="{y}" class="mono" font-size="13" fill="{INK_SOFT}">{esc(unit)}</text>'
        f'<path d="M{x} {y + 14}H{x + 210}M{x} {y + 9}V{y + 19}M{x + 210} {y + 9}V{y + 19}" stroke="{INK_SOFT}" stroke-width="1"/>'
        f'<text x="{x}" y="{y + 38}" class="mono" font-size="12" fill="{INK_SOFT}" letter-spacing="2.5">{esc(label)}</text>'
    )


def field_log(user: dict, today: date) -> str:
    w, h = 1200, 440
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    days = [d for wk in weeks for d in wk["contributionDays"]]
    current, longest = streaks(days)
    active = sum(1 for d in days if d["contributionCount"] > 0)

    b = [paper(w, h)]
    b.append(f'<text x="48" y="58" class="tag">SHEET 05 — FIELD LOG</text>')
    b.append(f'<text x="{w - 48}" y="58" class="label" text-anchor="end">LAST 12 MONTHS · LIVE FROM THE GITHUB API</text>')

    # readouts
    b.append(readout(48, 128, str(current), "CURRENT STREAK", "days", accent=True))
    b.append(readout(310, 128, str(longest), "LONGEST STREAK", "days"))
    b.append(readout(572, 128, f"{cal['totalContributions']:,}", "CONTRIBUTIONS", ""))

    # material composition (languages)
    lx, ly, lw = 880, 92, 272
    b.append(f'<text x="{lx}" y="{ly - 12}" class="label">MATERIAL COMPOSITION</text>')
    b.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="14" fill="none" stroke="{INK}" stroke-width="1"/>')
    x = lx
    langs = languages(user)
    for i, (name, share) in enumerate(langs):
        seg = lw * share
        b.append(f'<rect x="{x:.1f}" y="{ly}" width="{seg:.1f}" height="14" fill="{LANG_COLORS[i % len(LANG_COLORS)]}"/>')
        x += seg
    for i, (name, share) in enumerate(langs):
        cx, cy = lx + (i % 2) * 140, ly + 36 + (i // 2) * 18
        b.append(f'<rect x="{cx}" y="{cy - 9}" width="10" height="10" fill="{LANG_COLORS[i % len(LANG_COLORS)]}" stroke="{INK_SOFT}" stroke-width=".5"/>')
        b.append(f'<text x="{cx + 16}" y="{cy}" class="mono" font-size="12" fill="{INK}">{esc(name)}'
                 f'<tspan fill="{INK_SOFT}"> {share * 100:.0f}%</tspan></text>')

    # contribution grid
    gx, gy, pitch, cell = 56, 214, 20.6, 15
    gw = len(weeks) * pitch
    last_month = None
    for wi, wk in enumerate(weeks):
        first = date.fromisoformat(wk["contributionDays"][0]["date"])
        if first.month != last_month and first.day <= 7 and wi < len(weeks) - 1:
            b.append(f'<text x="{gx + wi * pitch:.1f}" y="{gy - 10}" class="mono" font-size="11" fill="{INK_SOFT}">{first:%b}</text>')
            last_month = first.month
        for d in wk["contributionDays"]:
            row = date.fromisoformat(d["date"]).isoweekday() % 7  # Sunday = 0, like GitHub
            x, y = gx + wi * pitch, gy + row * pitch
            op = LEVEL_OPACITY.get(d["contributionLevel"])
            if op is None:
                b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" fill="none" stroke="{GRID_MAJOR}" stroke-width="1"/>')
            else:
                b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" fill="{ACCENT}" fill-opacity="{op}"/>')
            if d["date"] == today.isoformat():
                b.append(f'<rect x="{x - 3:.1f}" y="{y - 3:.1f}" width="{cell + 6}" height="{cell + 6}" fill="none" stroke="{INK}" stroke-width="1.4" class="pulse"/>')

    # the plotter: a crosshair carriage sweeping the grid
    gh_ = 7 * pitch
    b.append(
        f'<g class="motion"><g>'
        f'<animateTransform attributeName="transform" type="translate" from="0 0" to="{gw - pitch + cell:.0f} 0" dur="14s" repeatCount="indefinite"/>'
        f'<rect x="{gx - 2}" y="{gy - 4}" width="4" height="{gh_ + 2:.0f}" fill="{INK}" opacity=".12"/>'
        f'<path d="M{gx} {gy - 6}V{gy + gh_:.0f}" stroke="{INK}" stroke-width="1"/>'
        f'<path d="M{gx - 6} {gy - 6}H{gx + 6}M{gx - 6} {gy + gh_:.0f}H{gx + 6}" stroke="{INK}" stroke-width="1.4"/>'
        f'<circle cx="{gx}" cy="{gy + gh_ / 2:.0f}" r="4" fill="none" stroke="{ACCENT}" stroke-width="1.4"/>'
        f'</g></g>'
    )

    # legend + stamp
    ly2 = h - 46
    b.append(f'<text x="56" y="{ly2}" class="mono" font-size="11" fill="{INK_SOFT}" letter-spacing="1.5">LESS</text>')
    for i, op in enumerate([None, *LEVEL_OPACITY.values()]):
        x = 100 + i * 20
        if op is None:
            b.append(f'<rect x="{x}" y="{ly2 - 11}" width="13" height="13" fill="none" stroke="{GRID_MAJOR}"/>')
        else:
            b.append(f'<rect x="{x}" y="{ly2 - 11}" width="13" height="13" fill="{ACCENT}" fill-opacity="{op}"/>')
    b.append(f'<text x="206" y="{ly2}" class="mono" font-size="11" fill="{INK_SOFT}" letter-spacing="1.5">MORE</text>')
    b.append(f'<text x="276" y="{ly2}" class="mono" font-size="11" fill="{INK_SOFT}" letter-spacing="1.5">· {active} ACTIVE DAYS</text>')
    b.append(f'<rect x="{w - 300}" y="{ly2 - 16}" width="252" height="22" fill="{PANEL}" stroke="{INK_SOFT}" stroke-width=".8"/>')
    b.append(f'<text x="{w - 174}" y="{ly2}" class="mono" font-size="11" fill="{ACCENT_TEXT}" text-anchor="middle" letter-spacing="2">PLOTTED {today.isoformat()}</text>')

    alt = (f"Field log: current streak {current} days, longest streak {longest} days, "
           f"{cal['totalContributions']} contributions in the last 12 months.")
    return svg(w, h, "\n".join(b), alt)


def main() -> None:
    user = fetch()
    today = datetime.now(UTC).date()
    days = [d for wk in user["contributionsCollection"]["contributionCalendar"]["weeks"] for d in wk["contributionDays"]]
    if days:
        today = max(today, date.fromisoformat(days[-1]["date"]))
    (OUT / "field-log.svg").write_text(field_log(user, today), encoding="utf-8")
    print(f"wrote assets/field-log.svg (streak {streaks(days)})")


if __name__ == "__main__":
    main()
