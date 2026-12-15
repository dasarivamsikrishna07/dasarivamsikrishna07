"""Generate the night-blueprint avatar: assets/avatar.svg (+ a 1024px PNG via Chrome).

GitHub crops avatars to a circle and shows them from 260px down to 20px, so
the monogram carries the identity and everything else is fine detail.

    python tools/avatar.py
"""

from __future__ import annotations

import math
import shutil
import subprocess
from pathlib import Path

from build import ACCENT, GRID_MAJOR, GRID_MINOR, INK, INK_SOFT, OUT, PANEL, PAPER, STYLE

S = 1024
C = S / 2


def ticks() -> str:
    out = []
    for i in range(72):
        a = math.radians(i * 5 - 90)
        major = i % 6 == 0
        r1, r2 = 452, (424 if major else 438)
        out.append(
            f'<path d="M{C + r1 * math.cos(a):.1f} {C + r1 * math.sin(a):.1f}'
            f'L{C + r2 * math.cos(a):.1f} {C + r2 * math.sin(a):.1f}" '
            f'stroke="{INK if major else INK_SOFT}" stroke-width="{3 if major else 1.6}"/>'
        )
    return "\n".join(out)


def avatar() -> str:
    ring_text = "VAMSI KRISHNA DASARI  ·  AI ENGINEER  ·  DWG VKD-001  ·  REV 2026  ·  "
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}" role="img" aria-label="VK monogram, night blueprint">
<style>{STYLE}</style>
<defs>
  <pattern id="g" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{GRID_MINOR}" stroke-width="1.5"/></pattern>
  <pattern id="G" width="128" height="128" patternUnits="userSpaceOnUse"><rect width="128" height="128" fill="url(#g)"/><path d="M128 0H0V128" fill="none" stroke="{GRID_MAJOR}" stroke-width="2"/></pattern>
  <radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{PAPER}"/></radialGradient>
  <path id="ring" d="M{C} {C - 392} a392 392 0 1 1 -0.01 0"/>
</defs>
<rect width="{S}" height="{S}" fill="{PAPER}"/>
<rect width="{S}" height="{S}" fill="url(#G)"/>
<circle cx="{C}" cy="{C}" r="470" fill="url(#glow)" opacity=".9"/>
<circle cx="{C}" cy="{C}" r="466" fill="none" stroke="{INK}" stroke-width="5"/>
<circle cx="{C}" cy="{C}" r="452" fill="none" stroke="{INK}" stroke-width="1.6"/>
{ticks()}
<circle cx="{C}" cy="{C}" r="360" fill="none" stroke="{INK_SOFT}" stroke-width="1.4" stroke-dasharray="4 10"/>
<text class="mono" font-size="25" fill="{INK_SOFT}" letter-spacing="6.4"><textPath href="#ring">{ring_text}</textPath></text>
<!-- crosshair marks -->
<path d="M{C} 150V196M{C} 828V874M150 {C}H196M828 {C}H874" stroke="{INK}" stroke-width="3"/>
<!-- monogram -->
<text x="{C - 22}" y="{C + 112}" class="serif" font-size="320" font-weight="700" fill="{INK}" text-anchor="middle" letter-spacing="-8">VK</text>
<circle cx="{C + 262}" cy="{C + 96}" r="24" fill="{ACCENT}"/>
<!-- dimension line under the monogram -->
<path d="M{C - 230} {C + 168}H{C + 230}M{C - 230} {C + 154}V{C + 182}M{C + 230} {C + 154}V{C + 182}" stroke="{ACCENT}" stroke-width="3"/>
<text x="{C}" y="{C + 222}" class="mono" font-size="28" fill="{INK_SOFT}" text-anchor="middle" letter-spacing="9">DASARI</text>
<!-- signal node on the ring -->
<circle cx="{C + 466 * math.cos(math.radians(-45)):.1f}" cy="{C + 466 * math.sin(math.radians(-45)):.1f}" r="15" fill="{ACCENT}" stroke="{PAPER}" stroke-width="6"/>
</svg>
"""


def main() -> None:
    svg_path = OUT / "avatar.svg"
    svg_path.write_text(avatar(), encoding="utf-8")
    print("wrote assets/avatar.svg")
    chrome = next(
        (p for p in (shutil.which("chrome"), r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                     "/usr/bin/google-chrome") if p and Path(p).exists()),
        None,
    )
    if chrome is None:
        print("Chrome not found; skipped avatar.png")
        return
    png = OUT / "avatar.png"
    subprocess.run(
        [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={S},{S}",
         f"--screenshot={png}", svg_path.resolve().as_uri()],
        check=True, capture_output=True,
    )
    print("wrote assets/avatar.png")


if __name__ == "__main__":
    main()
