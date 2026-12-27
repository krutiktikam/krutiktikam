#!/usr/bin/env python3
"""Generate animated profile SVG assets from scripts/projects.json.

Uses only the Python standard library and produces deterministic output.
"""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "scripts" / "projects.json"
ASSETS_DIR = ROOT / "assets"

FONT_SANS = "Segoe UI,Helvetica,Arial,sans-serif"
FONT_MONO = "Consolas,Menlo,monospace"


def esc(value: str) -> str:
    """Escape text for safe inclusion inside XML attributes and text nodes."""
    return html.escape(value, quote=True)


def icon_markup(name: str, color: str) -> str:
    """Return a minimal 20x20 geometric icon positioned at (244, 18)."""
    icons = {
        "cpu": (
            f'<rect x="5" y="5" width="10" height="10" rx="2" fill="none" stroke="{color}" stroke-width="1.5"/>'
            f'<rect x="8" y="8" width="4" height="4" rx="0.5" fill="{color}"/>'
            f'<path d="M8 2v3M12 2v3M8 15v3M12 15v3M2 8h3M2 12h3M15 8h3M15 12h3" '
            f'stroke="{color}" stroke-width="1.4" stroke-linecap="round"/>'
        ),
        "pitch": (
            f'<rect x="2" y="4" width="16" height="12" rx="1.5" fill="none" stroke="{color}" stroke-width="1.5"/>'
            f'<line x1="10" y1="4" x2="10" y2="16" stroke="{color}" stroke-width="1.2"/>'
            f'<circle cx="10" cy="10" r="2.6" fill="none" stroke="{color}" stroke-width="1.2"/>'
        ),
        "sigma": (
            f'<path d="M15 4H5l5 6-5 6h10" fill="none" stroke="{color}" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
        ),
        "grid": (
            f'<rect x="3" y="3" width="6" height="6" rx="1.2" fill="none" stroke="{color}" stroke-width="1.5"/>'
            f'<rect x="11" y="3" width="6" height="6" rx="1.2" fill="none" stroke="{color}" stroke-width="1.5"/>'
            f'<rect x="3" y="11" width="6" height="6" rx="1.2" fill="none" stroke="{color}" stroke-width="1.5"/>'
            f'<rect x="11" y="11" width="6" height="6" rx="1.2" fill="{color}" fill-opacity="0.35" '
            f'stroke="{color}" stroke-width="1.5"/>'
        ),
        "bars": (
            f'<rect x="3" y="11" width="3.2" height="6" rx="0.8" fill="{color}"/>'
            f'<rect x="8.4" y="7" width="3.2" height="10" rx="0.8" fill="{color}"/>'
            f'<rect x="13.8" y="3" width="3.2" height="14" rx="0.8" fill="{color}"/>'
        ),
        "arm": (
            f'<path d="M4 16h12M6 16l3-6 5-3 2 2" fill="none" stroke="{color}" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="9" cy="10" r="1.5" fill="{color}"/>'
            f'<circle cx="14" cy="7" r="1.5" fill="{color}"/>'
        ),
    }
    body = icons.get(name)
    if not body:
        return ""
    return f'<g transform="translate(242, 16)" opacity="0.85">{body}</g>'


def build_header(config: dict[str, Any]) -> str:
    theme = config["theme"]
    header = config["header"]
    bg = theme["background"]
    border = theme["border"]
    pink = theme["pink"]
    gold = theme["gold"]
    cyan = theme["cyan"]
    white = theme["white"]
    muted = theme["muted"]

    greeting = esc(header["greeting"])
    role_raw = header["role"]
    role = esc(role_raw)
    role_steps = max(len(role_raw), 1)
    focus = esc(header["focus"])
    location = esc(header["location"])

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="850" height="170" viewBox="0 0 850 170" '
        f'role="img" aria-label="{greeting} - {role}">\n'
        f'  <defs>\n'
        f'    <linearGradient id="accent-grad" x1="0%" y1="0%" x2="100%" y2="0%">\n'
        f'      <stop offset="0%" stop-color="{pink}"/>\n'
        f'      <stop offset="50%" stop-color="{gold}"/>\n'
        f'      <stop offset="100%" stop-color="{cyan}"/>\n'
        f'    </linearGradient>\n'
        f'    <clipPath id="card-clip">\n'
        f'      <rect x="0" y="0" width="850" height="170" rx="12"/>\n'
        f'    </clipPath>\n'
        f'    <clipPath id="role-clip">\n'
        f'      <rect class="type-mask" x="220" y="72" width="410" height="32"/>\n'
        f'    </clipPath>\n'
        f'    <style>\n'
        f'      @keyframes typing {{\n'
        f'        0% {{ width: 0px; }}\n'
        f'        100% {{ width: 410px; }}\n'
        f'      }}\n'
        f'      @keyframes dotPulse {{\n'
        f'        0%, 100% {{ opacity: 1; }}\n'
        f'        50% {{ opacity: 0.45; }}\n'
        f'      }}\n'
        f'      @keyframes barShift {{\n'
        f'        0%, 100% {{ opacity: 0.9; }}\n'
        f'        50% {{ opacity: 0.55; }}\n'
        f'      }}\n'
        f'      .type-mask {{\n'
        f'        animation: typing 2.1s steps({role_steps}, end) 0.15s 1 backwards;\n'
        f'      }}\n'
        f'      .top-bar {{\n'
        f'        animation: barShift 4s ease-in-out infinite;\n'
        f'      }}\n'
        f'      .win-dot-1 {{ animation: dotPulse 3.2s ease-in-out 0s infinite; }}\n'
        f'      .win-dot-2 {{ animation: dotPulse 3.2s ease-in-out 0.4s infinite; }}\n'
        f'      .win-dot-3 {{ animation: dotPulse 3.2s ease-in-out 0.8s infinite; }}\n'
        f'      @media (prefers-reduced-motion: reduce) {{\n'
        f'        .type-mask, .top-bar, .win-dot-1, .win-dot-2, .win-dot-3 {{\n'
        f'          animation: none !important;\n'
        f'          opacity: 1 !important;\n'
        f'        }}\n'
        f'        .type-mask {{\n'
        f'          width: 410px !important;\n'
        f'        }}\n'
        f'      }}\n'
        f'    </style>\n'
        f'  </defs>\n'
        f'  <g clip-path="url(#card-clip)">\n'
        f'    <rect x="0.5" y="0.5" width="849" height="169" rx="12" fill="{bg}" stroke="{border}"/>\n'
        f'    <rect class="top-bar" x="0" y="0" width="850" height="4" fill="url(#accent-grad)"/>\n'
        f'  </g>\n'
        f'  <circle class="win-dot-1" cx="24" cy="22" r="4.5" fill="{pink}"/>\n'
        f'  <circle class="win-dot-2" cx="40" cy="22" r="4.5" fill="{gold}"/>\n'
        f'  <circle class="win-dot-3" cx="56" cy="22" r="4.5" fill="{cyan}"/>\n'
        f'  <text x="425" y="56" font-size="30" fill="{white}" font-family="{FONT_SANS}" text-anchor="middle" font-weight="700">{greeting}</text>\n'
        f'  <text x="425" y="94" font-size="19" fill="{cyan}" font-family="{FONT_MONO}" text-anchor="middle" clip-path="url(#role-clip)">{role}</text>\n'
        f'  <text x="425" y="126" font-size="15" fill="{gold}" font-family="{FONT_SANS}" text-anchor="middle">{focus}</text>\n'
        f'  <text x="425" y="151" font-size="13" fill="{muted}" font-family="{FONT_SANS}" text-anchor="middle">{location}</text>\n'
        f'</svg>\n'
    )


def build_project_card(project: dict[str, Any], theme: dict[str, str], index: int) -> str:
    bg = theme["background"]
    border = theme["border"]
    pink = theme["pink"]
    gold = theme["gold"]
    text = theme["text"]
    muted = theme["muted"]
    cyan = theme["cyan"]

    title = esc(project["title"])
    line1 = esc(project["lines"][0])
    line2 = esc(project["lines"][1])
    stack = esc(project["stack"])
    highlight = esc(project["highlight"])
    icon_svg = icon_markup(project.get("icon", ""), cyan)

    delay = f"{index * 0.12:.2f}s"
    pulse_delay = f"{index * 0.35:.2f}s"
    clip_id = f"card-clip-{index}"

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="280" height="150" viewBox="0 0 280 150" '
        f'role="img" aria-label="{title}">\n'
        f'  <defs>\n'
        f'    <clipPath id="{clip_id}">\n'
        f'      <rect x="0.5" y="0.5" width="279" height="149" rx="8"/>\n'
        f'    </clipPath>\n'
        f'    <style>\n'
        f'      @keyframes cardFadeIn {{\n'
        f'        from {{ opacity: 0.01; transform: translateY(6px); }}\n'
        f'        to {{ opacity: 1; transform: translateY(0); }}\n'
        f'      }}\n'
        f'      @keyframes dotPulse {{\n'
        f'        0%, 100% {{ opacity: 1; }}\n'
        f'        50% {{ opacity: 0.65; }}\n'
        f'      }}\n'
        f'      @keyframes haloPulse {{\n'
        f'        0% {{ opacity: 0.45; transform: scale(1); }}\n'
        f'        70%, 100% {{ opacity: 0; transform: scale(2.15); }}\n'
        f'      }}\n'
        f'      .card {{\n'
        f'        animation: cardFadeIn 0.65s ease-out {delay} 1 backwards;\n'
        f'      }}\n'
        f'      .dot {{\n'
        f'        animation: dotPulse 2.6s ease-in-out {pulse_delay} infinite;\n'
        f'      }}\n'
        f'      .dot-halo {{\n'
        f'        transform-origin: 23px 132px;\n'
        f'        animation: haloPulse 2.6s ease-out {pulse_delay} infinite;\n'
        f'      }}\n'
        f'      @media (prefers-reduced-motion: reduce) {{\n'
        f'        .card, .dot, .dot-halo {{\n'
        f'          animation: none !important;\n'
        f'          transform: none !important;\n'
        f'        }}\n'
        f'        .card, .dot {{\n'
        f'          opacity: 1 !important;\n'
        f'        }}\n'
        f'        .dot-halo {{\n'
        f'          opacity: 0 !important;\n'
        f'        }}\n'
        f'      }}\n'
        f'    </style>\n'
        f'  </defs>\n'
        f'  <g class="card">\n'
        f'    <g clip-path="url(#{clip_id})">\n'
        f'      <rect x="0.5" y="0.5" width="279" height="149" rx="8" fill="{bg}" stroke="{border}"/>\n'
        f'      <rect x="0" y="0" width="280" height="3" fill="{pink}"/>\n'
        f'    </g>\n'
        f'    {icon_svg}\n'
        f'    <text x="18" y="34" font-size="18" fill="{pink}" font-family="{FONT_SANS}" font-weight="700">{title}</text>\n'
        f'    <text x="18" y="58" font-size="13" fill="{text}" font-family="{FONT_SANS}">{line1}</text>\n'
        f'    <text x="18" y="75" font-size="13" fill="{text}" font-family="{FONT_SANS}">{line2}</text>\n'
        f'    <text x="18" y="114" font-size="12" fill="{muted}" font-family="{FONT_SANS}">{stack}</text>\n'
        f'    <circle class="dot-halo" cx="23" cy="132" r="5" fill="{gold}" opacity="0"/>\n'
        f'    <circle class="dot" cx="23" cy="132" r="5" fill="{gold}"/>\n'
        f'    <text x="35" y="136" font-size="12" fill="{gold}" font-family="{FONT_SANS}">{highlight}</text>\n'
        f'  </g>\n'
        f'</svg>\n'
    )


def build_divider(theme: dict[str, str]) -> str:
    border = theme["border"]
    pink = theme["pink"]
    gold = theme["gold"]
    cyan = theme["cyan"]

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="850" height="16" viewBox="0 0 850 16" '
        f'role="presentation" aria-hidden="true">\n'
        f'  <defs>\n'
        f'    <linearGradient id="div-beam" x1="0%" y1="0%" x2="100%" y2="0%">\n'
        f'      <stop offset="0%" stop-color="{pink}" stop-opacity="0"/>\n'
        f'      <stop offset="28%" stop-color="{pink}" stop-opacity="0.9"/>\n'
        f'      <stop offset="50%" stop-color="{gold}" stop-opacity="1"/>\n'
        f'      <stop offset="72%" stop-color="{cyan}" stop-opacity="0.9"/>\n'
        f'      <stop offset="100%" stop-color="{cyan}" stop-opacity="0"/>\n'
        f'    </linearGradient>\n'
        f'    <clipPath id="div-clip">\n'
        f'      <rect x="0" y="7" width="850" height="2" rx="1"/>\n'
        f'    </clipPath>\n'
        f'    <style>\n'
        f'      @keyframes slideBeam {{\n'
        f'        0% {{ transform: translateX(-340px); }}\n'
        f'        50% {{ transform: translateX(340px); }}\n'
        f'        100% {{ transform: translateX(-340px); }}\n'
        f'      }}\n'
        f'      @keyframes nodePulse {{\n'
        f'        0%, 100% {{ opacity: 1; }}\n'
        f'        50% {{ opacity: 0.45; }}\n'
        f'      }}\n'
        f'      .beam {{\n'
        f'        animation: slideBeam 6s ease-in-out infinite;\n'
        f'      }}\n'
        f'      .node {{\n'
        f'        animation: nodePulse 2.6s ease-in-out infinite;\n'
        f'      }}\n'
        f'      @media (prefers-reduced-motion: reduce) {{\n'
        f'        .beam, .node {{\n'
        f'          animation: none !important;\n'
        f'          transform: none !important;\n'
        f'          opacity: 1 !important;\n'
        f'        }}\n'
        f'      }}\n'
        f'    </style>\n'
        f'  </defs>\n'
        f'  <rect x="0" y="7" width="850" height="2" rx="1" fill="{border}" opacity="0.55"/>\n'
        f'  <g clip-path="url(#div-clip)">\n'
        f'    <rect class="beam" x="205" y="7" width="440" height="2" rx="1" fill="url(#div-beam)"/>\n'
        f'  </g>\n'
        f'  <circle class="node" cx="425" cy="8" r="3" fill="{gold}"/>\n'
        f'</svg>\n'
    )


def write_if_changed(path: Path, content: str) -> bool:
    """Write UTF-8 LF content only if it differs. Returns True when modified."""
    encoded = content.encode("utf-8")
    if path.exists() and path.read_bytes() == encoded:
        return False
    path.write_bytes(encoded)
    return True


def build_all(config_path: Path = CONFIG_PATH, output_dir: Path = ASSETS_DIR) -> list[str]:
    config = json.loads(config_path.read_text(encoding="utf-8"))
    output_dir.mkdir(parents=True, exist_ok=True)
    changed: list[str] = []

    outputs: list[tuple[str, str]] = [
        (config["header"]["filename"], build_header(config)),
        (config["divider"]["filename"], build_divider(config["theme"])),
    ]
    for index, project in enumerate(config["projects"]):
        outputs.append((project["filename"], build_project_card(project, config["theme"], index)))

    for filename, svg in outputs:
        target = output_dir / filename
        if write_if_changed(target, svg):
            changed.append(filename)

    return changed


def main() -> None:
    changed = build_all()
    if changed:
        print("Generated/updated:", ", ".join(changed))
    else:
        print("All SVG assets already up to date.")


if __name__ == "__main__":
    main()
