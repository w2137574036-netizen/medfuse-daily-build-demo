from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "medfuse_demo.html").read_text(encoding="utf-8")
APP = (ROOT / "app.py").read_text(encoding="utf-8")


class DemoContractTests(unittest.TestCase):
    def test_demo_disclaimer_is_prominent(self):
        self.assertIn("INTERACTIVE CONCEPT DEMO", HTML)
        self.assertIn("No real payments are collected", HTML)
        self.assertIn("Demo only — no card information is collected", HTML)

    def test_all_six_builds_exist(self):
        for theme in ("mugwort", "sachet", "dragon", "sound", "hearing", "student_art"):
            self.assertIn(f'data-theme="{theme}"', HTML)
            self.assertIn(f'id="svg-{theme}"', HTML)

    def test_every_build_has_many_structural_layers(self):
        import re

        for theme in ("mugwort", "sachet", "dragon", "sound", "hearing", "student_art"):
            svg = re.search(rf'id="svg-{theme}".*?</svg>', HTML, re.S).group(0)
            self.assertGreaterEqual(svg.count("data-unlock="), 8, theme)

    def test_progress_bar_is_visually_hidden(self):
        self.assertIn("clip-path: inset(50%)", HTML)

    def test_amount_effects_and_student_art_modes_are_configured(self):
        self.assertIn("DEMO_AMOUNT_EFFECTS", HTML)
        self.assertIn('reveal_mode: "layers"', HTML)
        self.assertIn('reveal_mode: "organic_regions"', HTML)
        self.assertIn("addPermanentMicroDetail", HTML)

    def test_no_ear_emoji(self):
        self.assertNotIn("👂", HTML)

    def test_core_interactions_exist(self):
        for hook in (
            "Complete Demo Donation",
            "Try another amount",
            "Reset today",
            "Random build",
            "Copy challenge link",
            "Watch Demo",
            "Presentation Mode",
            "Demo Controls",
            "Impact Playground",
            "WHO BUILT THIS?",
        ):
            self.assertIn(hook, HTML)

    def test_no_payment_or_database_integration(self):
        forbidden = ("stripe.js", "checkout.stripe", "card-number", "supabase", "firebase")
        lowered = HTML.lower() + APP.lower()
        for token in forbidden:
            self.assertNotIn(token, lowered)

    def test_simulation_guards_and_caps_exist(self):
        self.assertIn("Math.log1p", HTML)
        self.assertIn("MAX_AMOUNT", HTML)
        self.assertIn("MAX_PARTICLES", HTML)
        self.assertIn("sessionStorage", HTML)

    def test_custom_amount_is_repeat_friendly(self):
        self.assertIn('$("#custom-row").classList.add("open")', HTML)
        self.assertNotIn('$("#custom-row").classList.toggle("open")', HTML)

    def test_streamlit_shell_is_full_viewport(self):
        self.assertIn("height: 100vh", APP)
        self.assertIn("components.html", APP)

    def test_streamlit_app_boots_without_exception(self):
        from streamlit.testing.v1 import AppTest

        app = AppTest.from_file(str(ROOT / "app.py"))
        app.run(timeout=10)
        self.assertEqual([], list(app.exception))


if __name__ == "__main__":
    unittest.main()
