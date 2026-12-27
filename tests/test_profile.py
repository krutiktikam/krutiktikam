"""Tests for generated profile SVG assets and README references."""

from __future__ import annotations

import json
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
README_PATH = ROOT / "README.md"
CONFIG_PATH = ROOT / "scripts" / "projects.json"

sys.path.insert(0, str(ROOT / "scripts"))
import build_profile  # noqa: E402

SVG_NS = "{http://www.w3.org/2000/svg}"
REQUIRED_THEME_COLORS = {
    "#1F2030",
    "#F25F81",
    "#F8D866",
    "#C9D1D9",
    "#8B949E",
    "#38BDF8",
}


def extract_image_paths(markdown: str) -> list[str]:
    html_imgs = re.findall(r'<img\b[^>]*\bsrc=["\']([^"\']+)["\']', markdown, flags=re.IGNORECASE)
    md_imgs = re.findall(r'!\[[^\]]*\]\(([^)\s]+)', markdown)
    return html_imgs + md_imgs


class TestProfileAssets(unittest.TestCase):
    def test_all_svgs_are_valid_xml(self) -> None:
        svg_files = sorted(ASSETS_DIR.glob("*.svg"))
        self.assertGreater(len(svg_files), 0, "Expected at least one SVG file in assets/")
        for svg_path in svg_files:
            with self.subTest(svg=svg_path.name):
                tree = ET.parse(svg_path)
                root = tree.getroot()
                self.assertEqual(root.tag, f"{SVG_NS}svg")

    def test_no_javascript_in_svgs_or_readme(self) -> None:
        targets = sorted(ASSETS_DIR.glob("*.svg")) + [README_PATH]
        event_attr_re = re.compile(r"\bon[a-z]+\s*=", flags=re.IGNORECASE)
        for path in targets:
            content = path.read_text(encoding="utf-8")
            with self.subTest(file=path.name):
                self.assertNotIn("<script", content.lower())
                self.assertNotIn("javascript:", content.lower())
                self.assertIsNone(event_attr_re.search(content))

    def test_animated_svgs_respect_reduced_motion_and_stay_visible(self) -> None:
        for svg_path in sorted(ASSETS_DIR.glob("*.svg")):
            content = svg_path.read_text(encoding="utf-8")
            with self.subTest(svg=svg_path.name):
                self.assertIn("prefers-reduced-motion: reduce", content)
                root = ET.parse(svg_path).getroot()
                for text_el in root.iter(f"{SVG_NS}text"):
                    self.assertNotEqual(text_el.get("opacity"), "0")
                for group_el in root.iter(f"{SVG_NS}g"):
                    self.assertNotEqual(group_el.get("opacity"), "0")

    def test_readme_local_image_paths_exist(self) -> None:
        readme = README_PATH.read_text(encoding="utf-8")
        image_paths = extract_image_paths(readme)
        self.assertGreater(len(image_paths), 0)
        for raw_path in image_paths:
            if raw_path.startswith(("http://", "https://", "data:")):
                continue
            normalized = raw_path.lstrip("./")
            if normalized.startswith("profile/"):
                continue
            resolved = (ROOT / normalized).resolve()
            with self.subTest(path=raw_path):
                self.assertTrue(resolved.is_file(), f"Missing image referenced in README.md: {raw_path}")

    def test_build_script_is_idempotent(self) -> None:
        before = {p.name: p.read_bytes() for p in sorted(ASSETS_DIR.glob("*.svg"))}
        changed = build_profile.build_all()
        after = {p.name: p.read_bytes() for p in sorted(ASSETS_DIR.glob("*.svg"))}
        self.assertEqual(changed, [])
        self.assertEqual(before, after)

    def test_theme_colors_preserved(self) -> None:
        config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        theme_values = {v.upper() for v in config["theme"].values()}
        self.assertTrue(REQUIRED_THEME_COLORS.issubset(theme_values))

        combined_svgs = "\n".join(p.read_text(encoding="utf-8").upper() for p in ASSETS_DIR.glob("*.svg"))
        for color in REQUIRED_THEME_COLORS:
            with self.subTest(color=color):
                self.assertIn(color, combined_svgs)

    def test_readme_mermaid_diagrams_and_removed_claims(self) -> None:
        readme = README_PATH.read_text(encoding="utf-8")
        self.assertNotIn("Architecture diagrams", readme)
        mermaid_blocks = re.findall(r"```mermaid(.*?)```", readme, flags=re.DOTALL)
        self.assertEqual(len(mermaid_blocks), 2)

        omni_block, workflow_block = mermaid_blocks
        self.assertIn("SymPy only", omni_block)
        self.assertIn("ChromaDB", omni_block)
        self.assertIn("DeepSeek-R1", omni_block)
        self.assertIn("ast / Ruff checks", omni_block)
        self.assertIn("One branch = one task", workflow_block)
        self.assertIn("CI merge gate", workflow_block)

        combined = readme + "\n" + CONFIG_PATH.read_text(encoding="utf-8") + "\n" + "\n".join(
            p.read_text(encoding="utf-8") for p in ASSETS_DIR.glob("*.svg")
        )
        for forbidden in ("Robotic Arm RL", "arm.svg", "Blender MCP", "XGBoost", "krutiktikam/Sports-Analyser"):
            with self.subTest(forbidden=forbidden):
                self.assertNotIn(forbidden, combined)
        self.assertFalse((ASSETS_DIR / "arm.svg").exists())


if __name__ == "__main__":
    unittest.main()
