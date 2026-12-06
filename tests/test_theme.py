import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEME_CSS = (ROOT / "webapp/static/theme.css").read_text(encoding="utf-8")
THEME_JS = (ROOT / "webapp/static/theme.js").read_text(encoding="utf-8")
LOGIN = (ROOT / "webapp/templates/login.html").read_text(encoding="utf-8")
STUDIO = (ROOT / "webapp/templates/studio.html").read_text(encoding="utf-8")


def relative_luminance(hex_color: str) -> float:
    channels = [int(hex_color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4
              for channel in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast_ratio(first: str, second: str) -> float:
    luminances = sorted((relative_luminance(first), relative_luminance(second)), reverse=True)
    return (luminances[0] + 0.05) / (luminances[1] + 0.05)


def composite(foreground: tuple[int, int, int], background: tuple[int, int, int], alpha: float):
    return tuple(round(foreground[i] * alpha + background[i] * (1 - alpha)) for i in range(3))


def as_hex(rgb: tuple[int, int, int]) -> str:
    return "#" + "".join(f"{value:02x}" for value in rgb)


class ThemeTests(unittest.TestCase):
    def test_both_page_shells_include_prepaint_theme_and_shared_controls(self):
        for template in (LOGIN, STUDIO):
            self.assertIn("localStorage.getItem('vhl-theme')", template)
            self.assertIn("prefers-color-scheme: dark", template)
            self.assertIn('/static/theme.css', template)
            self.assertIn('/static/theme.js', template)
            self.assertIn('data-theme-toggle', template)
            self.assertIn('data-theme-icon="sun"', template)
            self.assertIn('data-theme-icon="moon"', template)

    def test_preference_persists_and_system_setting_is_default(self):
        self.assertIn("const key = 'vhl-theme'", THEME_JS)
        self.assertIn("localStorage.setItem(key, theme)", THEME_JS)
        self.assertIn("window.matchMedia('(prefers-color-scheme: dark)')", THEME_JS)
        self.assertIn("if (!readPreference()) apply(event.matches ? 'dark' : 'light', false)", THEME_JS)
        self.assertIn("root.dataset.theme = theme", THEME_JS)

    def test_toggle_meets_minimum_touch_target(self):
        self.assertRegex(THEME_CSS, r"\.theme-toggle\s*\{[^}]*width:\s*44px[^}]*height:\s*44px")
        self.assertRegex(THEME_CSS, r"\.theme-toggle\s*\{[^}]*flex:\s*0\s+0\s+44px")

    def test_primary_dark_text_meets_wcag_aa_on_dark_glass_and_canvas(self):
        # The panel is 76% #182135 over #0b1020; body text sits directly on the canvas.
        panel_rgb = composite((24, 33, 53), (11, 16, 32), 0.76)
        text = "#e8eefb"
        self.assertGreaterEqual(contrast_ratio(text, as_hex(panel_rgb)), 4.5)
        self.assertGreaterEqual(contrast_ratio(text, "#0b1020"), 4.5)
        self.assertIn("color: #e8eefb", THEME_CSS)
        self.assertIn("background-color: rgba(24, 33, 53, .76)", THEME_CSS)

    def test_theme_changes_only_visual_properties_and_honors_reduced_motion(self):
        self.assertIn("background-color .18s ease", THEME_CSS)
        self.assertIn("@media (prefers-reduced-motion: reduce)", THEME_CSS)
        self.assertNotRegex(THEME_CSS, r"transition:\s*all\b")


if __name__ == "__main__":
    unittest.main()
