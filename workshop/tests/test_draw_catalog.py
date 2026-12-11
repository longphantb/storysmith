"""Full-catalog coverage: notation contracts, numerical fidelity and distribution."""

import copy
import importlib.util
import io
import json
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from tests.draw_full import ROOT, SCRIPTS, SHELLS  # noqa: E402

sys.path.insert(0, str(SCRIPTS))
SPEC = importlib.util.spec_from_file_location("catalog_draw", SCRIPTS / "render_diagram.py")
DRAW = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(DRAW)
from check_offline import check_text  # noqa: E402
from draw_page import standalone  # noqa: E402

from kitlib.borders import find_one_sided  # noqa: E402


def fixture(kind):
    return json.loads(SHELLS.fixture(kind).read_text())


class CatalogTests(unittest.TestCase):
    def test_full_roster_and_every_structured_type(self):
        self.assertEqual(len(set(DRAW.TYPES)), 10)
        self.assertEqual((len(DRAW.LEGACY), len(DRAW.GRAPHS)), (7, 3))
        self.assertEqual(DRAW.available(), DRAW.TYPES)
        for kind in DRAW.TYPES:
            with self.subTest(kind=kind):
                spec = fixture(kind)
                page, source = DRAW.render(spec)
                self.assertEqual((page, source), DRAW.render(copy.deepcopy(spec)))
                self.assertEqual(source is not None, kind in DRAW.MERMAID)
                self.assertFalse(check_text(page))
                self.assertFalse(find_one_sided(page))
                svg = standalone(page)
                self.assertFalse(check_text(svg))
                self.assertIn("<style>", svg)
                self.assertRegex(svg, r"prefers-color-scheme\s*:\s*dark")
                tree = ET.fromstring(svg)
                self.assertEqual(tree.tag, "{http://www.w3.org/2000/svg}svg")
                for node in spec["nodes"]:
                    self.assertIn("node-" + node["id"], svg)
                    for ref in node.get("spec_ids", []):
                        self.assertIn(ref, svg)
                boxes = list(DRAW.layout(spec).values())
                for i, (x, y, w, h) in enumerate(boxes):
                    for xx, yy, ww, hh in boxes[i + 1 :]:
                        self.assertTrue(x + w <= xx or xx + ww <= x or y + h <= yy or yy + hh <= y)

    def test_hostile_input_and_unknown_fields_fail_for_every_new_type(self):
        for kind in DRAW.GRAPHS:
            for bad in ("<script>evil</script>", "https://remote.test", "@import bad", "x\ny"):
                spec = fixture(kind)
                spec["nodes"][0]["label"] = bad
                with self.subTest(kind=kind, bad=bad), self.assertRaises(ValueError):
                    DRAW.render(spec)
            for key in ("html", "coordinates", "script"):
                spec = fixture(kind)
                spec[key] = "anything"
                with self.subTest(kind=kind, key=key), self.assertRaises(ValueError):
                    DRAW.render(spec)
            spec = fixture(kind)
            spec["nodes"][0]["spec_ids"] = ["BR-9999"]
            with self.assertRaises(ValueError):
                DRAW.render(spec)

    def test_invalid_statuses_fields_and_malformed_data(self):
        spec = fixture("architecture-delta")
        spec["nodes"][0]["status"] = "imagined"
        with self.assertRaisesRegex(ValueError, "delta status"):
            DRAW.render(spec)
        spec = fixture("architecture-delta")
        spec["changes"] = []
        with self.assertRaisesRegex(ValueError, "change ledger"):
            DRAW.render(spec)
        for kind, key in (("process", "input"), ("data-flow", "payload")):
            spec = fixture(kind)
            spec["nodes"][0][key] = "x\ny"
            with self.subTest(kind=kind, key=key), self.assertRaises(ValueError):
                DRAW.render(spec)
        spec = fixture("process")
        spec["edges"][0]["to"] = "missing"
        with self.assertRaisesRegex(ValueError, "endpoint"):
            DRAW.render(spec)
        for value in ([], None, {}, "bad"):
            with self.assertRaises(ValueError):
                DRAW.render(value)

    def test_paragraph_gate_never_writes(self):
        for kind in DRAW.TYPES:
            spec = fixture(kind)
            spec["actors"] = ["Reader"]
            spec["nodes"] = spec["nodes"][:2]
            spec["edges"] = []
            with self.subTest(kind=kind), self.assertRaises(DRAW.ParagraphRequired):
                DRAW.render(spec)

    def test_only_the_mermaid_notations_carry_a_sidecar(self):
        self.assertEqual(set(DRAW.MERMAID), {"flowchart", "sequence", "state", "er", "journey"})
        for kind in DRAW.TYPES:
            source = DRAW.render(fixture(kind))[1]
            with self.subTest(kind=kind):
                self.assertEqual(source is not None, kind in DRAW.MERMAID)

    def test_motion_is_bounded_and_complete(self):
        for mode in ("none", "reveal", "loop"):
            spec = fixture("process")
            spec["motion"] = mode
            page, _ = DRAW.render(spec)
            self.assertIn("motion-" + mode, page)
            self.assertRegex(page, r"prefers-reduced-motion\s*:\s*reduce")
            self.assertIn("@media print", page)
            self.assertNotIn("<script", page)
            self.assertNotIn("infinite", page)
            for n in spec["nodes"]:
                self.assertIn(n["label"], page)
        spec["motion"] = "javascript"
        with self.assertRaises(ValueError):
            DRAW.render(spec)

    def test_motion_is_on_by_default_only_where_order_is_the_meaning(self):
        from draw_page import AUTO_MOTION

        self.assertEqual(
            set(AUTO_MOTION),
            {
                "process",
                "data-flow",
                "flowchart",
                "swimlane",
                "state",
                "journey",
                "sequence",
            },
        )
        for kind in DRAW.TYPES:
            page, _ = DRAW.render(fixture(kind))
            match = re.search(r"drawing motion-(\w+)", page)
            expected = AUTO_MOTION.get(kind, "none")
            with self.subTest(kind=kind):
                self.assertEqual(match.group(1), expected)
                # Playback is finite; the theme hides only the decorative token at rest.
                for count in re.findall(r"linear \d+ms (\d+)\b", page) + re.findall(
                    r"s linear 600ms (\d+)", page
                ):
                    self.assertLessEqual(int(count), 3)
                if expected == "none":
                    self.assertNotIn("@keyframes ss-flow", page)

    def test_flow_token_is_destination_coloured_and_stays_on_connectors(self):
        page, _ = DRAW.render(fixture("process"))
        css = re.search(r"@keyframes ss-flow\{(.*?)\}\n@supports", page, re.S).group(1)
        self.assertEqual(len(re.findall(r"offset-distance:100%;opacity:1", css)), 4)
        self.assertEqual({int(n) for n in re.findall(r"var\(--series-(\d)\)", css)}, {2, 3, 4, 5})
        for path in re.findall(r"offset-path:path\('([^']+)'\)", css):
            self.assertEqual(path.count("M"), 1)
            self.assertRegex(path, r"^M [\d. -]+[LQ ]")

    def test_svg_cli_and_sidecar_preflight(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "input.json"
            source.write_text(json.dumps(fixture("state")))
            output = Path(directory) / "diagram.svg"
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                self.assertEqual(DRAW.main([str(source), str(output)]), 0)
            ET.fromstring(output.read_text())
            self.assertTrue(output.with_suffix(".mmd").exists())
            output.unlink()
            output.with_suffix(".mmd").unlink()
            output.with_suffix(".mmd").mkdir()
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                self.assertEqual(DRAW.main([str(source), str(output)]), 2)
            self.assertFalse(output.exists())

    def test_delta_snapshots_and_exact_svg_values(self):
        spec = fixture("architecture-delta")
        spec["edges"][0]["snapshot"] = "after"
        page, _ = DRAW.render(spec)
        self.assertIn("BEFORE", page)
        self.assertIn("AFTER", page)
        self.assertIn("Manual decision", page)
        self.assertIn("Evidence-backed decision", page)
        self.assertIn('id="after-node-n3"', page)
        self.assertIn('id="node-n2"', page)
        self.assertNotIn('id="after-node-n4"', page)
        spec["edges"][0]["snapshot"] = "imagined"
        with self.assertRaises(ValueError):
            DRAW.render(spec)

    def test_validator_rejects_catalog_and_asset_drift(self):
        import shutil

        from tests.test_validate import validate

        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / "ss-craft"
            shutil.copytree(
                SHELLS.SKILL, skill, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
            )

            def codes(packaged=False):
                report = validate.Report(skill)
                validate._check_draw_contract(skill, ROOT, report, packaged)
                return {f.code for f in report.errors}

            self.assertEqual(codes(), set())
            for relative, code in (
                ("references/type-architecture-delta.md", "V122"),
                ("assets/data-flow.html", "V123"),
                ("scripts/draw_types/data_flow.py", "V127"),
            ):
                target = skill / relative
                content = target.read_text()
                target.unlink()
                self.assertIn(code, codes())
                target.write_text(content)
            target = skill / "assets/data-flow.html"
            target.write_text(target.read_text().replace("--ss-bg: #f3f4f7", "--ss-bg: #eeeeee"))
            self.assertIn("V124", codes())

    def test_validator_rejects_a_type_reference_outside_the_roster(self):
        import shutil

        from tests.test_validate import validate

        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / "ss-craft"
            shutil.copytree(
                SHELLS.SKILL, skill, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
            )
            (skill / "references/type-gantt.md").write_text("# gantt\n")
            report = validate.Report(skill)
            validate._check_draw_contract(skill, ROOT, report)
            self.assertIn("V129", {f.code for f in report.errors})

    def test_markers_retain_their_own_viewbox(self):
        for kind in DRAW.TYPES:
            page, _ = DRAW.render(fixture(kind))
            for value in re.findall(r'<marker[^>]*viewBox="([^"]+)"', page):
                self.assertLessEqual(float(value.split()[2]), 16)

    def test_standalone_svg_is_one_flat_framed_sheet(self):
        import xml.dom.minidom

        for kind in DRAW.TYPES:
            page, _ = DRAW.render(fixture(kind))
            svg = DRAW.standalone(page)
            self.assertIn('data-framed="1"', svg, kind)
            self.assertIn("--ss-surface", svg, kind)
            self.assertIn("translate(32 104)", svg, kind)
            self.assertNotIn("drop-shadow", svg, kind)
            self.assertNotIn("<filter", svg, kind)
            self.assertEqual(svg.count('class="sheet"'), 1, kind)
            self.assertNotIn('class="paper"', svg, kind)
            xml.dom.minidom.parseString(svg)


if __name__ == "__main__":
    unittest.main()
