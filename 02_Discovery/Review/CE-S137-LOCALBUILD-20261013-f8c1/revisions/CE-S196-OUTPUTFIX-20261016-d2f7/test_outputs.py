"""Neutral complete export fixtures. Run with the existing bundled Python."""

import copy
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch
from xml.etree import ElementTree
import zipfile

from outputs import build_report, diagram_bundle, report_export, ExportUnavailable


def fixture():
    tasks = []
    for number in range(1, 13):
        tasks.append({"id": "task-" + str(number), "name": "Recorded sample task " + str(number),
                      "parent": "task-1" if number in (2, 3) else "", "completion_rule": "Any one" if number == 1 else "",
                      "combination": "", "finished": number == 1, "inputs": "Neutral input " + str(number),
                      "outputs": "Neutral output " + str(number), "contributions": [], "material_links": [],
                      "checks": {"who": "Reviewer role", "methods": ["Reading it", "Something else"],
                                 "other": "Sample spot check", "what": "Recorded result", "when": "Before use", "wrong": "May need rework"},
                      "approval": {"who": "Owner role", "action": "Approve proposed next action", "wait": "Do not send", "evidence": ""},
                      "handovers": [], "join_rule": "", "join_required": []})
    tasks[0]["contributions"] = [{"id": "contribution-1", "person": "person-1", "tool": "tool-1", "kind": "mixed", "work": "Prepare sample", "continues": "person-1"},
                                 {"id": "contribution-2", "person": "", "tool": "", "kind": "software", "work": "Known automatic step; software name unknown", "continues": ""}]
    tasks[0]["material_links"] = [{"id": "use-1", "material": "material-1", "action": "uses", "purpose": "Start sample work", "version": "1"},
                                   {"id": "use-2", "material": "material-2", "action": "creates", "purpose": "Completed sample", "version": "2"}]
    tasks[0]["handovers"] = [{"id": "handover-1", "recipient": "person-2", "receives": "Sample result", "next": "Check sample"},
                              {"id": "handover-2", "recipient": "Review team", "receives": "Separate sample", "next": "Discuss sample"}]
    tasks[3]["join_rule"] = "A particular combination"
    tasks[3]["join_required"] = ["task-2", "task-3"]
    connections = []
    for number, (kind, origin, target) in enumerate([
        ("next", "task-1", "task-2"), ("parallel", "task-1", "task-3"),
        ("conditional", "task-2", "task-4"), ("return", "task-4", "task-1"),
        ("related", "task-4", "other-task"), ("unknown", "task-5", ""),
        ("finished", "task-12", "")], 1):
        connections.append({"id": "connection-" + str(number), "from": origin, "to": target,
                            "workflow": "workflow-2" if kind == "related" else "", "kind": kind,
                            "condition": "If the sample needs checking" if kind == "conditional" else "", "required": ["task-2", "task-3"] if kind == "conditional" else []})
    return {"schema": "ce-managed-1", "revision": 7,
            "answers": {"business": {"state": "answered", "value": "Neutral demonstration"},
                        "gap": {"state": "unknown", "value": "I don't know yet"},
                        "no": {"state": "answered", "value": "No"},
                        "declined": {"state": "declined", "value": "Prefer not to answer"},
                        "deferred": {"state": "deferred", "value": "Later"},
                        "conflict": {"state": "conflict", "value": ["Statement A", "Statement B"]}},
            "people": [{"id": "person-1", "name": "Sample person A", "role": "Preparer"}, {"id": "person-2", "name": "Sample person B", "role": "Reviewer"}],
            "tools": [{"id": "tool-1", "name": "Sample software", "business_use": "Sample work", "limitations": "Client-reported unmet need"}],
            "materials": [{"id": "material-1", "name": "Sample blank template", "kind": "blank template", "version": "1", "location": "Sample location"},
                          {"id": "material-2", "name": "Sample completed document", "kind": "completed document", "version": "2", "location": "Separate sample location"}],
            "workflows": [{"id": "workflow-1", "name": "Sample workflow", "purpose": "Neutral verification", "start": "Sample arrives", "finish": "Sample checked", "areas": ["Operations"],
                           "performer_mode": "Software only", "tasks": tasks, "connections": connections, "review": "One unknown next step remains"},
                          {"id": "workflow-2", "name": "Separate linked workflow", "purpose": "Linked sample", "tasks": [{"id": "other-task", "name": "Linked sample task", "finished": False}], "connections": []}],
            "improvements": [{"id": "improvement-1", "title": "Consider a simpler sample process", "type": "process", "dependency": "Clarify the sample", "effort": "Estimate not yet recorded", "complexity": "Unknown", "value": "Unmeasured", "uncertainty": "Needs review", "state": "proposed"},
                             {"id": "improvement-2", "title": "Consider sample automation", "type": "automation", "exposure": "Needs checking", "state": "proposed"}],
            "review": {"corrections": "Sample correction", "limits": "No participant trial", "next": "Review working result"}}


class OutputTests(unittest.TestCase):
    def test_same_revision_and_all_recorded_content(self):
        record = fixture()
        before = copy.deepcopy(record)
        report = build_report(record)
        self.assertEqual(record, before)
        self.assertEqual(report["revision"], 7)
        text = report["text"]
        for value in ("task-12", "task-2", "task-3", "Any one", "handover-2", "Sample spot check", "Do not send", "No", "Statement A", "Statement B", "Prefer not to answer", "Client-reported unmet need"):
            self.assertIn(value, text)
        self.assertIn("task-1", report["usage"]["tools"]["tool-1"][0]["task"])
        self.assertEqual(report["plan"]["recommendations"][0]["type"], "process")
        self.assertEqual(len(report["plan"]["scope_risk"]), 2)
        self.assertIn("exposure", report["plan"]["scope_risk"][0]["awaiting_agreement"])
        states = {g["state"] for g in report["findings"]}
        self.assertTrue({"unknown", "declined", "deferred", "conflict", "unfinished", "unverified"} <= states)

    def test_panel_completeness_xml_and_no_inferred_arrows(self):
        report = build_report(fixture())
        diagram = report["diagrams"][0]
        self.assertEqual(len(diagram["panels"]), 6)  # 2 task inventories + 1 subtask detail + 3 connection panels
        for svg in diagram["panels"]:
            root = ElementTree.fromstring(svg)
            self.assertEqual(root.get("role"), "img")
            self.assertNotIn("<script", svg)
            self.assertNotIn("<image", svg)
            self.assertLessEqual(svg.count('fill="#ffffff" stroke="#242424"'), 9)
        self.assertNotIn("<polyline", diagram["panels"][0])
        self.assertEqual(sum(svg.count("<polyline") for svg in diagram["panels"]), 7)
        for kind in ("Parallel work", "Conditional path", "Correction return", "Workflow finished", "Next work unknown"):
            self.assertIn(kind, "".join(diagram["panels"]))
        self.assertIn("Sample person B", diagram["text"])

    def test_selected_svg_zip_has_every_panel_text_and_index(self):
        data, mime, filename = diagram_bundle(fixture(), "workflow-1", "svg")
        self.assertEqual(mime, "application/zip")
        self.assertTrue(filename.endswith(".zip"))
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            index = json.loads(archive.read("index.json"))
            self.assertEqual(index["source_revision"], 7)
            self.assertEqual(len(index["workflows"]), 1)
            item = index["workflows"][0]
            self.assertEqual(len(item["panels"]), 6)
            text = archive.read(item["text"]).decode() + archive.read(item["background"]).decode()
            self.assertIn("task-12", text)
            self.assertNotIn("Separate linked workflow", text)
            self.assertNotIn("Linked sample task", text)
            for name in item["panels"]:
                ElementTree.fromstring(archive.read(name))

    def test_all_bundle_and_empty_bundle(self):
        for record, expected in ((fixture(), 2), ({"revision": 8, "workflows": []}, 0)):
            data, _, _ = diagram_bundle(record, "all", "zip")
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                index = json.loads(archive.read("index.json"))
                self.assertEqual(len(index["workflows"]), expected)
        with self.assertRaises(ValueError):
            diagram_bundle(fixture(), "absent", "svg")
        with self.assertRaises(ValueError):
            report_export(fixture(), "unknown")
        for format in ("pdf", "text"):
            data, mime, _ = diagram_bundle(fixture(), "all", format)
            self.assertEqual(mime, "application/zip")
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                self.assertEqual(len(json.loads(archive.read("index.json"))["workflows"]), 2)

    def test_escaping_and_permitted_input_only(self):
        record = {"schema": "ce-managed-1", "revision": 3, "answers": {"own": {"state": "answered", "value": "<script>alert('sample')</script>"}},
                  "workflows": [{"id": "safe", "name": '<script>sample</script> & "quote"', "tasks": [{"id": "t", "name": "<img onerror=sample>"}], "connections": []}]}
        with patch("builtins.open", side_effect=AssertionError("No file reads allowed")):
            report = build_report(record)
        self.assertNotIn("<script>", report["html"])
        self.assertNotIn("onerror=sample>", report["html"])
        self.assertIn("&lt;script&gt;", report["html"])
        self.assertNotIn("Sample person A", report["text"])
        ElementTree.fromstring(report["diagrams"][0]["panels"][0])
        record["answers"]["own"]["value"] = "Invalid\x00text"
        with self.assertRaisesRegex(ValueError, "unsupported control character"):
            build_report(record)

    def test_proposed_improvements_are_separate(self):
        text = build_report(fixture())["text"]
        current = text.split("2. Findings:")[0]
        self.assertNotIn("Consider sample automation", current)
        self.assertIn("Consider sample automation", text.split("3. Recommended project plan")[1])

    def test_new_revision_rebuilds_text_and_plan(self):
        record = fixture()
        first = build_report(record)
        record["revision"] = 8
        record["workflows"][0]["tasks"][0]["name"] = "Corrected sample task"
        second = build_report(record)
        self.assertNotEqual(first["html"], second["html"])
        self.assertIn("Corrected sample task", second["diagrams"][0]["panels"][0])
        self.assertIn("Source revision: 8", second["diagrams"][0]["text"])

    def test_png_conversion_and_pdf_all_panels_and_complete_text(self):
        from PIL import Image
        from pypdf import PdfReader
        record = fixture()
        png, _, _ = diagram_bundle(record, "workflow-1", "png")
        with zipfile.ZipFile(io.BytesIO(png)) as archive:
            images = [n for n in archive.namelist() if n.endswith(".png")]
            self.assertEqual(len(images), 6)
            self.assertEqual(Image.open(io.BytesIO(archive.read(images[0]))).size, (2240, 1440))
        pdf, mime, _ = diagram_bundle(record, "workflow-1", "pdf")
        self.assertEqual(mime, "application/pdf")
        reader = PdfReader(io.BytesIO(pdf))
        self.assertGreater(len(reader.pages), 5)
        text = "\n".join(p.extract_text() for p in reader.pages)
        self.assertIn("handover-2", text)
        self.assertIn("task-12", text)
        self.assertIn("Source revision: 7", text)

    def test_unicode_pdf_macrons_and_unsupported_glyph_hold(self):
        from pypdf import PdfReader
        record = fixture()
        record["review"]["corrections"] = "Māori ā ē ī ō ū sample wording"
        pdf = report_export(record, "pdf")[0]
        text = "\n".join(p.extract_text() for p in PdfReader(io.BytesIO(pdf)).pages)
        self.assertIn("Māori", text)
        self.assertIn("ā ē ī ō ū", text)
        record["review"]["corrections"] = "Unsupported glyph 漢"
        with self.assertRaisesRegex(ExportUnavailable, "cannot safely render"):
            report_export(record, "pdf")
        self.assertIn("漢", report_export(record, "json")[0].decode())


def write_neutral_exports():
    destination = Path(__file__).parent / "Tests" / "exports"
    destination.mkdir(parents=True, exist_ok=True)
    record = fixture()
    for format in ("html", "json", "pdf"):
        data, _, name = report_export(record, format)
        (destination / name).write_bytes(data)
    for format in ("svg", "png", "pdf", "text"):
        data, _, name = diagram_bundle(record, "workflow-1", format)
        (destination / name).write_bytes(data)
    report = build_report(record)
    (destination / "sample-panel.svg").write_text(report["diagrams"][0]["panels"][2])
    png, _, _ = diagram_bundle(record, "workflow-1", "png")
    with zipfile.ZipFile(io.BytesIO(png)) as archive:
        name = next(n for n in archive.namelist() if n.endswith("panel-03.png"))
        (destination / "sample-panel.png").write_bytes(archive.read(name))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(OutputTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if result.wasSuccessful():
        write_neutral_exports()
    raise SystemExit(not result.wasSuccessful())
