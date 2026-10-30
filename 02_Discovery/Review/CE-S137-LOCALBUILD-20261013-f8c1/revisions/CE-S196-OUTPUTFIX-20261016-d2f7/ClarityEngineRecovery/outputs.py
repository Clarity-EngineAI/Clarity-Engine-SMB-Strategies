"""Exports from one already-authorised record. No database or network access.

The server must filter the record and check current permission before calling.
Task panels are inventories, never an inferred sequence. Connection panels draw
only recorded relationships. Every package carries the complete matching text.
Only bundled renderer fonts/licences are read from disk; never master records.
"""

from __future__ import annotations

import copy
import hashlib
import html
import io
import os
import json
import re
import sys
import textwrap
import threading
import unicodedata
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape


PAPER = "#f6f5f1"
INK = "#242424"
YELLOW = "#f1ff42"
LILAC = "#e9e3f5"
MUTED = "#555555"
_FONT_LOCK = threading.Lock()
_FONT_CACHE = None
KEY = ("Key: rectangles are tasks; diamonds mark tasks with conditional paths; rounded boxes are recorded finishes; dashed boxes are gaps. "
       "Arrows show recorded connections only. Task-panel order does not mean sequence. "
       "Connection labels identify the matching text. Shortened labels are written in full there.")
KINDS = {"next": "Next task", "parallel": "Parallel work", "conditional": "Conditional path",
         "related": "Existing task / workflow link", "return": "Correction return",
         "finished": "Workflow finished", "unknown": "Next work unknown"}


class ExportUnavailable(ValueError):
    """A requested optional local converter is unavailable."""


def _fonts():
    """Use the explicitly selected licensed Liberation Sans folder."""
    global _FONT_CACHE
    with _FONT_LOCK:
        if _FONT_CACHE is not None:
            return _FONT_CACHE
        try:
            import reportlab
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.ttfonts import TTFont
        except ImportError as error:
            raise ExportUnavailable("The local ReportLab font renderer is unavailable. SVG and text remain available.") from error
        selected = os.environ.get("CE_RECOVERY_FONT_DIR")
        if not selected or not Path(selected).is_absolute():
            raise ExportUnavailable("The checked recovery font folder is required. SVG and text remain available.")
        folder = Path(selected)
        regular, bold = (folder / name for name in ("LiberationSans-Regular.ttf", "LiberationSans-Bold.ttf"))
        licence = folder / "LICENSE"
        if not licence.is_file():
            licence = folder / "LICENSE_LIBERATION"
        if licence.is_file() and "SIL OPEN FONT LICENSE" not in licence.read_text():
            raise ExportUnavailable("The selected font licence needs review. SVG and text remain available.")
        if all(p.is_file() for p in (regular, bold, licence)):
            normal_face = TTFont("CELiberation", str(regular))
            bold_face = TTFont("CELiberationBold", str(bold))
            pdfmetrics.registerFont(normal_face)
            pdfmetrics.registerFont(bold_face)
            _FONT_CACHE = {"regular": str(regular), "bold": str(bold), "normal_name": "CELiberation",
                           "bold_name": "CELiberationBold", "glyphs": set(normal_face.face.charToGlyph) & set(bold_face.face.charToGlyph),
                           "licence": licence.read_text(), "licence_path": str(licence)}
            return _FONT_CACHE
        raise ExportUnavailable("The selected Liberation Sans font and licence were not found. Use SVG or text; no answer text has been dropped.")


def _render_text(value):
    return unicodedata.normalize("NFC", _s(value)).replace("\t", "  ")


def _check_glyphs(values, font, format):
    for value in values:
        for char in _render_text(value):
            if not char.isspace() and ord(char) not in font["glyphs"]:
                raise ExportUnavailable(format + " export cannot safely render character U+" + format_codepoint(ord(char)) +
                                        " with the bundled font. Use SVG with matching text or JSON; no text has been dropped.")


def format_codepoint(number):
    return f"{number:04X}"


def _s(value):
    if value is None:
        return ""
    if isinstance(value, bool):
        return "Yes" if value else "No"
    return str(value)


def _label(key):
    return _s(key).replace("_", " ").capitalize()


def _value(value):
    if value in ("", None):
        return "Not recorded"
    return _s(value)


def _lines(value, indent=0):
    """Lossless readable rendering, including unknown extension fields."""
    pad = "  " * indent
    if isinstance(value, dict):
        if not value:
            return [pad + "No entries recorded"]
        result = []
        for key, item in value.items():
            if isinstance(item, (dict, list)):
                result.append(pad + _label(key) + ":")
                result.extend(_lines(item, indent + 1))
            else:
                parts = _value(item).splitlines() or ["Not recorded"]
                result.append(pad + _label(key) + ": " + parts[0])
                result.extend(pad + "  " + part for part in parts[1:])
        return result
    if isinstance(value, list):
        if not value:
            return [pad + "No entries recorded"]
        result = []
        for number, item in enumerate(value, 1):
            result.append(pad + "Entry " + str(number) + ":")
            result.extend(_lines(item, indent + 1))
        return result
    return [pad + _value(value)]


class _Heading(str):
    def __new__(cls, text, level=2):
        obj = super().__new__(cls, text)
        obj.level = level
        return obj


class _Blocks(list):
    """Semantic blocks built alongside content, never inferred from answer punctuation."""
    def append(self, value):
        if isinstance(value, dict):
            super().append(value)
        elif value:
            text = str(value)
            indent = (len(text) - len(text.lstrip(" "))) // 2
            super().append({"kind": "heading" if isinstance(value, _Heading) else "body",
                            "level": getattr(value, "level", 0), "indent": indent,
                            "text": text.lstrip(" ")})

    def extend(self, values):
        for value in values:
            self.append(value)


def _document_text(blocks):
    return "\n".join("  " * b["indent"] + b["text"] for b in blocks)


def _background(record):
    return ("Background record and references\n"
            "The permitted saved details and full labels follow. Short references match the reading copy.\n" +
            "\n".join(_lines(record)))


def _reading_record(record, shared_references=None):
    """Replace internal identifiers in generated labels, preserving exact values in background."""
    result = copy.deepcopy(record)
    references = {}
    counters = {}
    def visit(value):
        if isinstance(value, dict):
            identifier = value.get("id")
            if identifier:
                # Number in traversal order; never reveal or retrieve another record.
                prefix = "R"
                if "tasks" in value: prefix = "W"
                elif "inputs" in value or "contributions" in value: prefix = "T"
                elif "from" in value: prefix = "C"
                counters[prefix] = counters.get(prefix, 0) + 1
                references[str(identifier)] = prefix + str(counters[prefix])
            for item in value.values(): visit(item)
        elif isinstance(value, list):
            for item in value: visit(item)
    visit(result)
    def unresolved(value):
        if isinstance(value, dict):
            for key, item in value.items():
                candidates = [item] if key in ("parent", "from", "to", "workflow", "person", "tool", "material", "task") else item if key in ("join_required", "required") and isinstance(item, list) else []
                for identifier in candidates:
                    if isinstance(identifier, str) and identifier and identifier not in references:
                        counters["U"] = counters.get("U", 0) + 1
                        references[identifier] = "U" + str(counters["U"])
                unresolved(item)
        elif isinstance(value, list):
            for item in value: unresolved(item)
    for key in ("people", "tools", "materials", "workflows", "improvements"):
        unresolved(result.get(key, []))
    if shared_references is not None:
        references = {key: shared_references.get(key, short) for key, short in references.items()}
    # Only relationship fields are rewritten. Answer strings and user prose stay exact.
    keys = {"id", "parent", "from", "to", "workflow", "person", "tool", "material", "continues", "recipient", "who", "task"}
    lists = {"join_required", "required"}
    def replace(value):
        if isinstance(value, dict):
            for key, item in value.items():
                if key in keys and isinstance(item, str): value[key] = references.get(item, item)
                elif key in lists and isinstance(item, list): value[key] = [references.get(str(i), i) for i in item]
                else: replace(item)
        elif isinstance(value, list):
            for item in value: replace(item)
    replace(result)
    return result, references


def _reference_background(record, references):
    mapping = "\n".join(short + ": " + full for full, short in references.items())
    return "Short references\n" + mapping + "\n\n" + _background(record)


def _workflow_scope(record, selected):
    """A companion has the selected workflow and referenced, already-permitted entities only."""
    scoped = {"schema": record.get("schema"), "revision": record.get("revision", 0),
              "workflows": copy.deepcopy(selected)}
    values = set()
    for workflow in selected:
        for task in workflow.get("tasks", []):
            for contribution in task.get("contributions", []):
                values.update(_s(contribution.get(key)) for key in ("person", "tool", "continues"))
            values.update(_s(link.get("material")) for link in task.get("material_links", []))
            values.update(_s(handover.get("recipient")) for handover in task.get("handovers", []))
            values.add(_s(task.get("checks", {}).get("who")))
            values.add(_s(task.get("approval", {}).get("who")))
    for group in ("people", "tools", "materials"):
        scoped[group] = copy.deepcopy([x for x in record.get(group, []) if _s(x.get("id")) in values])
    # Business answers, other workflows, history and unscoped extensions do not belong here.
    return scoped


def _index(record, key):
    return {_s(item.get("id")): item for item in record.get(key, [])}


def _name(index, identifier, empty="Not recorded"):
    identifier = _s(identifier)
    if not identifier:
        return empty
    entry = index.get(identifier)
    if entry is None:
        return "Unresolved reference " + identifier
    return (_s(entry.get("name")) or "Unnamed") + " [" + identifier + "]"


def _slug(identifier):
    raw = _s(identifier)
    safe = re.sub(r"[^a-zA-Z0-9_-]+", "-", raw).strip("-")[:40] or "workflow"
    return safe + "-" + hashlib.sha256(raw.encode()).hexdigest()[:8]


def _workflow_text(record, workflow, structured=False):
    people, tools, materials = (_index(record, key) for key in ("people", "tools", "materials"))
    workflows = _index(record, "workflows")
    tasks = {_s(t.get("id")): t for w in record.get("workflows", []) for t in w.get("tasks", [])}
    result = _Blocks()
    result.extend([_Heading("Clarity Engine | " + (_s(workflow.get("name")) or "Workflow name not recorded")),
              {"kind": "body", "text": "Source revision: " + _s(record.get("revision", 0)), "indent": 0, "keep": True}, "",
              _Heading("How the work happens", 3), "Purpose: " + _value(workflow.get("purpose")),
              "Starts when: " + _value(workflow.get("start")),
              "Intended finish: " + _value(workflow.get("finish")),
              "Business areas: " + (", ".join(map(_s, workflow.get("areas", []))) or "Not recorded"),
              "Who normally carries out the work: " + _value(workflow.get("performer_mode")),
              "", _Heading("Tasks and subtasks", 3), "Tasks are listed for reference. Their connections below show the recorded sequence.",
              "References in square brackets match the diagram and background record."])
    used = {"people": set(), "tools": set(), "materials": set()}
    task_list = workflow.get("tasks", [])
    local_ids = {_s(t.get("id")) for t in task_list}
    ordered, included = [], set()
    for task in task_list:
        if not task.get("parent") or _s(task.get("parent")) not in local_ids:
            ordered.append(task)
            included.add(_s(task.get("id")))
            for child in task_list:
                if child.get("parent") == task.get("id"):
                    ordered.append(child)
                    included.add(_s(child.get("id")))
    ordered.extend(t for t in task_list if _s(t.get("id")) not in included)
    for task in ordered:
        task_id = _s(task.get("id"))
        result.extend(["", _Heading(("Subtask: " if task.get("parent") else "Task: ") + (_s(task.get("name")) or "Name not recorded") + " [" + task_id + "]", 4)])
        if task.get("parent"):
            result.append("  Subtask of: " + _name(tasks, task.get("parent")))
        result.extend(["  Information or materials needed: " + _value(task.get("inputs")),
                       "  What this produces: " + _value(task.get("outputs")),
                       "  What must finish before this task is complete: " + _value(task.get("completion_rule")),
                       "  Particular combination needed: " + _value(task.get("combination")),
                       "  Task finished: " + ("Confirmed by the saved answer" if task.get("finished") else "Not confirmed"),
                       "  Who contributes:"])
        if not task.get("contributions"):
            result.append("    No contributions recorded")
        for contribution in task.get("contributions", []):
            person, tool = contribution.get("person"), contribution.get("tool")
            if person:
                used["people"].add(_s(person))
            if tool:
                used["tools"].add(_s(tool))
            result.append("    " +
                          _name(people, person, "No person recorded") + "; " +
                          _name(tools, tool, "Software name not recorded") +
                          "; " + _value(contribution.get("kind")) + " contribution [" + _s(contribution.get("id")) + "]")
            result.append("      Work they do: " + _value(contribution.get("work")))
            continues = contribution.get("continues")
            result.append("      Who continues: " + (_name(people, continues) if continues in people else _value(continues)))
        result.append("  Templates and documents used, created or updated:")
        if not task.get("material_links"):
            result.append("    No linked materials recorded")
        for link in task.get("material_links", []):
            used["materials"].add(_s(link.get("material")))
            result.append("    " + _name(materials, link.get("material")) + "; " + _value(link.get("action")))
            result.extend(["      Purpose here: " + _value(link.get("purpose")), "      Version used here: " + _value(link.get("version"))])
        checks = task.get("checks", {})
        methods = checks.get("methods", [])
        result.extend(["  How the result is checked:", "    Who checks: " + _value(checks.get("who")),
                       "    Methods: " + (", ".join(map(_s, methods)) or "Not recorded"),
                       "    Other checking method: " + _value(checks.get("other")),
                       "    What is checked: " + _value(checks.get("what")),
                       "    When: " + _value(checks.get("when")),
                       "    What could happen if it is wrong: " + _value(checks.get("wrong"))])
        approval = task.get("approval", {})
        result.extend(["  Approval before the next action:", "    Who must approve: " + _value(approval.get("who")),
                       "    Action needing approval: " + _value(approval.get("action")),
                       "    What must wait: " + _value(approval.get("wait")),
                       "    Evidence of approval: " + _value(approval.get("evidence")),
                       "    Recording a required approval does not show that it was obtained.",
                       "  Handovers:"])
        if not task.get("handovers"):
            result.append("    No handovers recorded")
        for handover in task.get("handovers", []):
            recipient = _s(handover.get("recipient"))
            if recipient in people:
                used["people"].add(recipient)
            result.append("  Handover " + _s(handover.get("id")) + " recipient: " +
                          (_name(people, recipient) if recipient in people else _value(recipient)))
            result.extend(["    What they receive: " + _value(handover.get("receives")),
                           "    What they do next: " + _value(handover.get("next"))])
        result.extend(["  Where paths meet:", "    Work that must finish: " +
                       (", ".join(_name(tasks, i) for i in task.get("join_required", [])) or "Not recorded"),
                       "    Rule for continuing: " + _value(task.get("join_rule"))])
        if not any(c.get("from") == task.get("id") for c in workflow.get("connections", [])):
            result.append("  No onward connection recorded. This does not mean the workflow is finished.")
    result.extend(["", _Heading("Connections, branches and returns", 3), KEY])
    if not workflow.get("connections"):
        result.append("No connections recorded. Task order does not establish a sequence or finish.")
    for number, connection in enumerate(workflow.get("connections", []), 1):
        target_workflow = _s(connection.get("workflow"))
        destination = _name(tasks, connection.get("to"))
        if target_workflow:
            destination += "; workflow: " + _name(workflows, target_workflow)
        if connection.get("kind") == "finished" and not connection.get("to"):
            destination = "Workflow finished (recorded connection)"
        if connection.get("kind") == "unknown" and not connection.get("to"):
            destination = "Next work unknown (recorded gap)"
        result.append("C" + str(number) + " [" + _s(connection.get("id")) + "]: " +
                      _name(tasks, connection.get("from")) + " -> " + destination +
                      "; " + KINDS.get(connection.get("kind"), _value(connection.get("kind"))))
        result.extend(["  Applies when: " + _value(connection.get("condition")),
                       "  Work required before continuing: " +
                       (", ".join(_name(tasks, i) for i in connection.get("required", [])) or "Not recorded")])
    result.extend(["", _Heading("Shared people, tools and materials used here", 3)])
    for key, index in (("people", people), ("tools", tools), ("materials", materials)):
        result.append(_label(key))
        for identifier in sorted(used[key]):
            result.extend(_lines(index.get(identifier, {"id": identifier, "gap": "Reference not available"}), 1))
    result.extend(["", _Heading("Workflow review", 3), _value(workflow.get("review")),
                   "Does this show how the work happens? What is missing or wrong?",
                   "Task finished is the recorded confirmation only. It does not prove checks, approvals or missing facts.",
])
    return result if structured else _document_text(result)


def _gaps(record):
    gaps = []
    for key, answer in record.get("answers", {}).items():
        state = answer.get("state", "unanswered")
        if state in ("unanswered", "unknown", "declined", "deferred", "conflict"):
            gaps.append({"reference": _s(key), "state": state, "detail": _value(answer.get("value"))})
    for workflow in record.get("workflows", []):
        wid = _s(workflow.get("id"))
        for field in ("name", "purpose", "start", "finish", "performer_mode"):
            if not workflow.get(field):
                gaps.append({"reference": wid, "state": "unanswered", "detail": _label(field) + " not recorded"})
        if not workflow.get("tasks"):
            gaps.append({"reference": wid, "state": "unanswered", "detail": "No tasks recorded"})
        tasks = {_s(t.get("id")): t for t in workflow.get("tasks", [])}
        for task in workflow.get("tasks", []):
            tid = _s(task.get("id"))
            for field in ("name", "inputs", "outputs"):
                if not task.get(field):
                    gaps.append({"reference": tid, "state": "unanswered", "detail": _label(field) + " not recorded"})
            if not task.get("finished"):
                gaps.append({"reference": tid, "state": "unfinished", "detail": "Task finished has not been confirmed"})
            if not any(c.get("from") == task.get("id") for c in workflow.get("connections", [])):
                gaps.append({"reference": tid, "state": "unanswered", "detail": "Onward work is not recorded; workflow finish must not be inferred"})
            children = [t for t in tasks.values() if t.get("parent") == tid]
            if children and not task.get("completion_rule"):
                gaps.append({"reference": tid, "state": "unanswered", "detail": "Subtask completion rule not recorded"})
            rule = _s(task.get("completion_rule")).lower()
            if "combination" in rule and not task.get("combination"):
                gaps.append({"reference": tid, "state": "unanswered", "detail": "Required subtask combination not recorded"})
            checks = task.get("checks", {})
            for field in ("who", "methods", "what", "when", "wrong"):
                if not checks.get(field):
                    gaps.append({"reference": tid, "state": "unanswered", "detail": "Checking: " + _label(field) + " not recorded"})
            if any("else" in _s(m).lower() for m in checks.get("methods", [])) and not checks.get("other"):
                gaps.append({"reference": tid, "state": "unanswered", "detail": "Other checking method not described"})
            approval = task.get("approval", {})
            if any(approval.values()) and not approval.get("evidence"):
                gaps.append({"reference": tid, "state": "unverified", "detail": "Required approval is recorded; evidence of approval is missing"})
            if task.get("join_required") and not task.get("join_rule"):
                gaps.append({"reference": tid, "state": "unanswered", "detail": "Join rule not recorded"})
            incoming = [c for c in workflow.get("connections", []) if c.get("to") == task.get("id") and c.get("kind") not in ("return", "related")]
            if len(incoming) > 1 and not task.get("join_rule"):
                gaps.append({"reference": tid, "state": "unanswered", "detail": "Several recorded paths arrive here; what must finish before continuing is not recorded"})
        for connection in workflow.get("connections", []):
            if connection.get("kind") == "unknown":
                gaps.append({"reference": _s(connection.get("id")), "state": "unknown", "detail": "Next work unknown"})
            if connection.get("kind") == "conditional" and not connection.get("condition"):
                gaps.append({"reference": _s(connection.get("id")), "state": "unanswered", "detail": "Path condition not recorded"})
    return gaps


def _plan(record, gaps):
    recommendations = []
    priorities = {"process": 0, "existing tool": 1, "AI": 2, "automation": 3}
    ordered = sorted(enumerate(record.get("improvements", [])),
                     key=lambda item: (priorities.get(item[1].get("type"), 4), item[0]))
    for number, (_, improvement) in enumerate(ordered, 1):
        item = copy.deepcopy(improvement)
        item["suggested_review_order"] = number
        item["authority"] = "Proposed only. Review dependencies, value, effort and risk before agreeing any work."
        item["value_basis"] = "As recorded; no saving or measurement inferred."
        recommendations.append(item)
    risk_fields = ("exposure", "access", "incorrect", "external", "cost", "failure", "safeguards",
                   "human_checks", "fallback", "approvals", "included", "excluded", "dependency")
    risk = []
    for improvement in record.get("improvements", []):
        entry = {"id": improvement.get("id"), "title": improvement.get("title"),
                 "type": improvement.get("type"), "risk": improvement.get("risk", "")}
        entry.update({field: copy.deepcopy(improvement.get(field, "")) for field in risk_fields})
        entry["awaiting_agreement"] = [field for field in risk_fields if not improvement.get(field)]
        entry["implementation"] = "Wait for scoped approval and completed prerequisite checks."
        risk.append(entry)
    prerequisites = [{"reference": g["reference"], "reason": g["detail"], "state": g["state"],
                      "action": "Clarify this recorded gap with the responsible person before affected work."}
                     for g in gaps]
    return {"sequence": ["Discovery", "Findings", "Recommended project plan", "Proposed implementation scope and risk review"],
            "prerequisites": prerequisites, "recommendations": recommendations, "scope_risk": risk,
            "review_order_basis": "Immediate prerequisites first. Review process and existing-tool options before AI and automation. Within each type, recorded order is retained. Value, effort, complexity and dependencies may change this order after review.",
            "limits": "Recommendations do not authorise implementation. Privacy checks precede collection. Automation risks must be reviewed before enabling. Estimates remain estimates; no savings, price or commitment is invented."}


def _short(text, width=34, lines=3):
    # Only diagram labels shorten; exact values always remain in matching text.
    full = _s(text) or "Not recorded"
    wrapped = textwrap.wrap(full, width=width, break_long_words=True, break_on_hyphens=False) or [""]
    if len(wrapped) > lines:
        wrapped = wrapped[:lines]
        wrapped[-1] = wrapped[-1][:-3] + "..."
    return wrapped


def _text(primitives, x, y, value, size=12, colour=INK, weight="normal", anchor="start"):
    primitives.append({"type": "text", "x": x, "y": y, "value": _s(value),
                       "size": size, "colour": colour, "weight": weight, "anchor": anchor})


def _diamond_lines(title, width, height):
    # Helvetica is also the SVG fallback; Liberation Sans is metrically compatible.
    # ReportLab is an existing dependency. SVG still has a conservative fallback.
    try:
        from reportlab.pdfbase.pdfmetrics import stringWidth
        measure = lambda value: stringWidth(_render_text(value), "Helvetica-Bold", 12)
    except ImportError:
        measure = lambda value: len(value) * 12
    def fits(lines):
        block_height = 12 + 16 * (len(lines) - 1)
        for number, line in enumerate(lines):
            baseline = -block_height / 2 + 10 + number * 16
            # Include ascent/descent and 12px inset at the narrowest glyph edge.
            extent = max(abs(baseline - 10), abs(baseline + 3))
            available = width * (1 - extent / (height / 2)) - 24
            if measure(line) > available: return False
        return True
    full = _s(title) or "Not recorded"
    for limit in range(36, 7, -1):
        lines = textwrap.wrap(full, width=limit, break_long_words=True, break_on_hyphens=False)
        if len(lines) <= 2 and fits(lines): return lines
    # Declare shortening with an ellipsis, retaining the full name in matching background.
    for limit in range(28, 5, -1):
        lines = _short(full, limit, 2)
        if fits(lines): return lines
    return ["See matching text"]


def _box(primitives, x, y, width, height, title, identifier, subtitle="", terminal=False, gap=False, decision=False):
    if decision:
        primitives.append({"type": "polygon", "points": [(x,y+height/2),(x+width/2,y),(x+width,y+height/2),(x+width/2,y+height)], "fill": "#ffffff", "stroke": INK})
        lines = _diamond_lines(title, width, height)
        block_height = 12 + 16 * (len(lines) - 1)
        for number, line in enumerate(lines):
            _text(primitives, x + width/2, y + height/2 - block_height/2 + 10 + number*16,
                  line, 12, weight="bold", anchor="middle")
        return
    primitives.append({"type": "rect", "x": x, "y": y, "w": width, "h": height,
                       "fill": LILAC if terminal else "#ffffff", "stroke": INK, "radius": 20 if terminal else 4, "dashed": gap})
    _text(primitives, x + 16, y + 22, _short(identifier,max(10,int((width-32)/10)),1)[0], 10, MUTED)
    for number, line in enumerate(_short(title, max(10,int((width-32)/12)), 3)):
        _text(primitives, x + 16, y + 44 + number * 16, line, 12, weight="bold")
    if subtitle:
        lines = _short(subtitle, max(10,int((width-32)/10)), 2)
        for number, line in enumerate(lines):
            _text(primitives, x + 16, y + height - 14 - 14 * (len(lines) - number - 1), line, 10, MUTED)


def _base_panel(title, revision, label, height=720):
    p = [{"type": "rect", "x": 0, "y": 0, "w": 1120, "h": height, "fill": PAPER, "stroke": "none", "radius": 0}]
    _text(p, 40, 42, "CLARITY ENGINE", 12, weight="bold")
    _text(p, 40, 78, _short(title, 37, 1)[0], 28)
    _text(p, 40, 108, label + " | Source revision " + _s(revision), 12, MUTED)
    p.append({"type": "rect", "x": 40, "y": 124, "w": 64, "h": 4, "fill": YELLOW, "stroke": "none", "radius": 0})
    for number, line in enumerate(textwrap.wrap(KEY, 150)):
        _text(p, 40, height - 52 + number * 15, line, 10, MUTED)
    return {"width": 1120, "height": height, "title": title, "label": label, "primitives": p}


def _panels(record, workflow):
    revision = record.get("revision", 0)
    title = _s(workflow.get("name")) or "Workflow name not recorded"
    all_tasks = workflow.get("tasks", [])
    tasks = [t for t in all_tasks if not t.get("parent")]
    lookup = {_s(t.get("id")): t for w in record.get("workflows", []) for t in w.get("tasks", [])}
    workflows = _index(record, "workflows")
    result = []
    for offset in range(0, max(len(tasks), 1), 9):
        panel = _base_panel(title, revision, "Recorded tasks " + str(offset // 9 + 1))
        p = panel["primitives"]
        if not tasks:
            _box(p, 40, 176, 320, 120, "No tasks recorded", "Gap", gap=True)
        for number, task in enumerate(tasks[offset:offset + 9]):
            x, y = 40 + (number % 3) * 360, 164 + (number // 3) * 148
            subtitle = "Subtask of " + _s(task.get("parent")) if task.get("parent") else "Recorded task"
            subtitle += "; finished: " + ("Yes" if task.get("finished") else "Not confirmed")
            _box(p, x, y, 320, 124, task.get("name"), _s(task.get("id")), subtitle)
        result.append(panel)
    for parent in tasks:
        children=[t for t in all_tasks if t.get('parent')==parent.get('id')]
        for offset in range(0,len(children),8):
            panel=_base_panel(title,revision,"Subtasks of "+_short(parent.get('name') or parent.get('id'),40,1)[0]+" | Detail "+str(offset//8+1))
            p=panel['primitives']
            p.append({"type":"rect","x":32,"y":152,"w":1056,"h":492,"fill":"#ffffff","stroke":INK,"radius":4})
            _text(p,48,178,"Parent: "+_short(parent.get('name'),55,1)[0],14,weight='bold')
            _text(p,48,202,"Completion rule: "+_value(parent.get('completion_rule'))+". Combination details are in the matching text.",11,MUTED)
            for number,child in enumerate(children[offset:offset+8]):
                x,y=48+(number%4)*256,228+(number//4)*192
                _box(p,x,y,240,156,child.get('name'),child.get('id'),"Subtask; finished: "+('Yes' if child.get('finished') else 'Not confirmed'))
            result.append(panel)
    connections = workflow.get("connections", [])
    for offset in range(0, len(connections), 3):
        panel = _base_panel(title, revision, "Recorded connections " + str(offset // 3 + 1))
        p = panel["primitives"]
        for number, connection in enumerate(connections[offset:offset + 3], offset + 1):
            y = 164 + ((number - 1) % 3) * 156
            source = lookup.get(_s(connection.get("from")), {})
            destination = lookup.get(_s(connection.get("to")), {})
            target_workflow = _s(connection.get("workflow"))
            kind = connection.get("kind", "unknown")
            title_to = destination.get("name") or "Unresolved destination"
            if not connection.get("to") and kind in ("finished", "unknown"):
                title_to = KINDS[kind]
            if target_workflow:
                title_to = (destination.get("name") or "Workflow link") + ": " + _name(workflows, target_workflow)
            # Each relationship has its own lane and endpoints. No crossed paths,
            # shared attachments, invented adjacency, or hidden return links.
            p.append({"type": "line", "points": [(360, y + 64), (760, y + 64)], "arrow": True})
            _text(p, 392, y + 42, "C" + str(number) + ": " + KINDS.get(kind, _s(kind)), 12, weight="bold")
            _text(p, 392, y + 88, _short(connection.get("id") or "No connection ID", 43, 1)[0], 10, MUTED)
            if connection.get("condition"):
                _text(p, 392, y + 108, "Condition: see matching C" + str(number) + " text", 10, MUTED)
            _box(p, 40, y, 320, 124, source.get("name") or "Unresolved source", _s(connection.get("from")),decision=kind=="conditional")
            _box(p, 760, y, 320, 124, title_to, _s(connection.get("to")) or "Recorded outcome", terminal=kind == "finished" and not connection.get("to"), gap=kind == "unknown" or (bool(connection.get("to")) and not destination))
        result.append(panel)
    return result


def _svg(panel, identifier):
    identifier = _slug(identifier)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="' + identifier + '-title ' + identifier + '-desc" viewBox="0 0 ' + str(panel["width"]) + ' ' + str(panel["height"]) + '" width="' + str(panel["width"]) + '" height="' + str(panel["height"]) + '">',
             '<title id="' + identifier + '-title">' + escape(panel["title"][:60]) + '</title>',
             '<desc id="' + identifier + '-desc">Recorded workflow tasks and explicit connections; the matching text preserves all details and gaps.</desc>',
             '<g font-family="Helvetica, Arial, sans-serif">']
    for item in panel["primitives"]:
        kind = item["type"]
        if kind == "rect":
            parts.append('<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"'.format(**item) + (' stroke-dasharray="6 4"' if item.get("dashed") else '') + '/>')
        elif kind == "polygon":
            parts.append('<polygon points="'+' '.join(str(x)+','+str(y) for x,y in item['points'])+'" fill="'+item['fill']+'" stroke="'+INK+'" stroke-width="1.5"/>')
        elif kind == "text":
            parts.append('<text text-anchor="{anchor}" x="{x}" y="{y}" font-size="{size}" fill="{colour}" font-weight="{weight}">'.format(**item) + escape(item["value"]) + '</text>')
        elif kind == "line":
            points = item["points"]
            parts.append('<polyline points="' + ' '.join(str(x) + ',' + str(y) for x, y in points) + '" fill="none" stroke="' + INK + '" stroke-width="2"/>')
            x, y = points[-1]
            parts.append('<path d="M ' + str(x - 10) + ' ' + str(y - 5) + ' L ' + str(x) + ' ' + str(y) + ' L ' + str(x - 10) + ' ' + str(y + 5) + '" fill="none" stroke="' + INK + '" stroke-width="2"/>')
    parts.append('</g></svg>')
    return ''.join(parts)


def _usage(record):
    result = {"tools": {_s(x.get("id")):[] for x in record.get("tools",[])}, "materials": {_s(x.get("id")):[] for x in record.get("materials",[])}}
    for workflow in record.get("workflows", []):
        for task in workflow.get("tasks", []):
            base = {"workflow": workflow.get("id"), "task": task.get("id")}
            for contribution in task.get("contributions", []):
                if contribution.get("tool"):
                    result["tools"].setdefault(contribution["tool"], []).append({**base, "contribution": copy.deepcopy(contribution)})
            for link in task.get("material_links", []):
                result["materials"].setdefault(_s(link.get("material")), []).append({**base, "use": copy.deepcopy(link)})
    return result


def _plain_report(record, diagrams, gaps, plan, usage, structured=False):
    labels = record.get("field_labels", {})
    state_labels = {"answered": "Answer recorded", "unanswered": "Unanswered", "unknown": "Not known yet",
                    "declined": "Prefer not to answer", "deferred": "Left for later", "conflict": "Different statements need checking"}
    refs = {}
    for group in ("people", "tools", "materials", "workflows"):
        refs.update({_s(x.get("id")): _s(x.get("name")) or "Name not recorded" for x in record.get(group, [])})
    for workflow in record.get("workflows", []):
        refs.update({_s(x.get("id")): _s(x.get("name")) or "Task name not recorded" for x in workflow.get("tasks", [])})
    refs.update({_s(k): _s(labels.get(k)) or _label(k) for k in record.get("answers", {})})
    lines = _Blocks()
    business = record.get("answers", {}).get("business.name", {})
    identity = _s(business.get("value")) if business.get("state") == "answered" else ""
    lines.extend([_Heading("Clarity Engine | Discovery report", 1), identity, {"kind": "body", "text": "Source revision: " + _s(record.get("revision", 0)), "indent": 0, "keep": True}, "",
             _Heading("1. Discovery: reported current practice"), "These are saved statements, not independent checks.",
             _Heading("Business and setup", 3)])
    for key, answer in record.get("answers", {}).items():
        value = answer.get("value", "")
        if isinstance(value, list):
            value = "; ".join(map(_s, value))
        lines.extend(["", _Heading(_s(labels.get(key)) or _label(key), 4),
                      "  " + state_labels.get(answer.get("state"), _value(answer.get("state"))) + ": " + _value(value)])
    if not record.get("answers"):
        lines.append("No business or setup answers recorded.")
    for group, heading in (("people", "People and responsibilities"), ("tools", "Software and accounts"), ("materials", "Templates and documents")):
        lines.extend(["", _Heading(heading, 3)])
        if not record.get(group):
            lines.append("No entries recorded.")
        for item in record.get(group, []):
            lines.extend(["", _Heading(_s(item.get("name")) or "Name not recorded", 4)])
            friendly = {"business_use": "Used for", "website": "Official website", "help_link": "Maker's help page", "limitations": "Client-reported unmet need",
                        "account_use": "Personal or business use", "controller": "Who controls the account", "settings": "Who looks after settings", "users": "Who can use it",
                        "connected_ai": "Does AI use connected tools", "connected_ai_detail": "Connected-tool details",
                        "automatic_ai": "Does anything run automatically when using AI", "automatic_ai_detail": "Automatic work details",
                        "incoming_ai": "Do other apps send information or request work from AI", "incoming_ai_detail": "Details of requests from other apps"}
            for key, value in item.items():
                if key=="accounts":
                    lines.append("  Separate accounts:")
                    for account in value:
                        for ak,av in account.items():
                            if ak!='id':lines.append("    "+friendly.get(ak,_label(ak))+": "+_value(av))
                elif key not in ("id", "name"):
                    lines.append("  " + friendly.get(key, _label(key)) + ": " + ("; ".join(map(_s, value)) if isinstance(value, list) else _value(value)))
    lines.extend(["", _Heading("Workflows", 3)])
    if not record.get("workflows"):
        lines.append("No workflows recorded. No sequence or finish has been inferred.")
    for workflow in record.get("workflows", []):
        lines.extend(_workflow_text(record, workflow, structured=True))
    lines.extend(["", _Heading("2. Findings: gaps, unfinished work and conflicts")])
    if not gaps:
        lines.append("No gaps found by these recorded-field checks. This does not prove the business is ready or that protections work.")
    for gap in gaps:
        lines.append("- " + refs.get(gap["reference"], gap["reference"]) + ": " + gap["detail"] + " (" + state_labels.get(gap["state"], gap["state"]) + ")")
    lines.extend(["", _Heading("Shared tools and materials: where each is used", 3)])
    for group in ("tools", "materials"):
        for identifier, uses in usage[group].items():
            lines.append(refs.get(identifier, "Unresolved reference " + identifier))
            if not uses:lines.append("  Not yet linked to a task")
            for use in uses:
                lines.append("  " + refs.get(_s(use["workflow"]), _s(use["workflow"])) + " / " + refs.get(_s(use["task"]), _s(use["task"])))
                details = use.get("contribution", use.get("use", {}))
                for key in ("work", "action", "purpose", "version"):
                    if key in details:
                        lines.append("    " + _label(key) + ": " + _value(details[key]))
    lines.extend(["", _Heading("3. Recommended project plan"), _Heading("Immediate prerequisites", 3), "Clarify the findings above before the affected work. Reuse existing answers.",
                  plan["review_order_basis"], "", _Heading("Proposed improvements", 3)])
    if not plan["recommendations"]:
        lines.append("No improvements proposed in the saved answers. Review findings before choosing work.")
    for item in plan["recommendations"]:
        lines.append(_Heading(_value(item.get("title")) + " (" + _value(item.get("type")) + ")", 3))
        for key, label in (("dependency", "What this depends on"), ("effort", "Effort"), ("complexity", "Complexity"), ("value", "Expected value"), ("uncertainty", "What is uncertain"), ("risk", "Risk")):
            lines.append("  " + label + ": " + _value(item.get(key)))
        lines.append("  Values are as recorded. No saving or measurement is inferred.")
    lines.extend(["", _Heading("4. Proposed implementation scope and risk review")])
    for item in plan["scope_risk"]:
        lines.append(_Heading(_value(item.get("title")), 3))
        for key, label in (("included", "Work included in the proposal"), ("excluded", "Work excluded"), ("dependency", "Dependencies"),
                           ("exposure", "Information that could be exposed"), ("access", "Access needed"), ("incorrect", "What could happen if outputs are wrong"),
                           ("external", "Actions outside the form"), ("cost", "Cost"), ("failure", "What could fail"), ("safeguards", "Safeguards"),
                           ("human_checks", "Checks by people"), ("fallback", "How work can continue if this fails"), ("approvals", "Approvals required")):
            lines.append("  " + label + ": " + _value(item.get(key)))
        lines.append("  Missing details must be agreed before affected work begins.")
    lines.extend(["", plan["limits"], "", _Heading("Review, limits and next step"), "\n".join(_lines(record.get("review", {})))])
    return lines if structured else _document_text(lines)


def _workflow_document(record, workflow, references=None):
    scoped = _workflow_scope(record, [workflow])
    reading, references = _reading_record(scoped, references)
    blocks = _workflow_text(reading, reading["workflows"][0], structured=True)
    return blocks, _reference_background(scoped, references), reading


def _html_blocks(blocks):
    result = []
    for block in blocks:
        tag = "h" + str(block["level"]) if block["kind"] == "heading" else "p"
        result.append('<' + tag + ' class="indent-' + str(min(block["indent"], 4)) + '">' +
                      html.escape(block["text"]).replace("\n", "<br>") + '</' + tag + '>')
    return ''.join(result)


def build_report(record):
    """The caller supplies permitted data. No permission decision or source fetch occurs here."""
    record = copy.deepcopy(record)
    _check_text(record)
    gaps, usage = _gaps(record), _usage(record)
    plan = _plan(record, gaps)
    reading, references = _reading_record(record)
    # Display references are short; factual findings and plan objects remain unchanged.
    reading_gaps = copy.deepcopy(gaps)
    for gap in reading_gaps: gap["reference"] = references.get(gap["reference"], gap["reference"])
    blocks = _plain_report(reading, [], reading_gaps, _plan(reading, reading_gaps), _usage(reading), structured=True)
    background = _reference_background(record, references)
    diagrams = []
    for workflow in record.get("workflows", []):
        wb, bg, wr = _workflow_document(record, workflow, references)
        panels = _panels(wr, wr["workflows"][0])
        diagrams.append({"workflow": workflow.get("id"), "id": _slug(workflow.get("id")),
                         "name": workflow.get("name", ""),
                         "panels": [_svg(panel, _s(workflow.get("id")) + '-panel-' + str(i)) for i, panel in enumerate(panels, 1)],
                         "text": _document_text(wb) + "\n\n" + bg})
    text = _document_text(blocks) + "\n\n" + background
    figures = ''.join('<section><h3>' + html.escape(_s(d["name"]) or "Workflow") + '</h3>' +
                      ''.join('<div class="diagram-container" tabindex="0" role="region" aria-label="Workflow diagram">' + svg + '</div>' for svg in d["panels"]) + '</section>' for d in diagrams)
    page = ('<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Clarity Engine | Discovery report</title><style>'
            'body{margin:0;background:' + PAPER + ';color:' + INK + ';font:16px/1.55 Helvetica,Arial,sans-serif}'
            'main{max-width:1120px;margin:40px auto;padding:24px}h1{font-size:36px;line-height:1.15;font-weight:500}'
            'h2{font-size:26px;margin:44px 0 16px;border-top:1px solid #aaa;padding-top:24px}'
            'h3{font-size:21px;margin:30px 0 12px}h4{font-size:17px;margin:22px 0 8px}p{margin:5px 0 10px;overflow-wrap:anywhere}'
            'h1,h2,h3,h4{overflow-wrap:anywhere;break-after:avoid}.indent-1{margin-left:16px}.indent-2{margin-left:32px}.indent-3,.indent-4{margin-left:48px}'
            'pre{font:14px/1.6 Helvetica,Arial,sans-serif;white-space:pre-wrap;overflow-wrap:anywhere}'
            '.diagram-container{width:100%;max-width:100%;min-width:0;overflow-x:auto;margin:20px 0}svg{display:block;width:100%;min-width:1120px}'
            'summary{cursor:pointer;padding:12px 0}summary:focus-visible,.diagram-container:focus-visible,a:focus-visible{outline:3px solid ' + INK + '}'
            '@media(max-width:600px){main{margin:0;padding:20px}h1{font-size:30px}}'
            '@media print{main{margin:0;padding:0}.diagram-container{overflow:visible;break-inside:avoid}svg{min-width:0}details{display:block}details>*{display:block!important}details::details-content{content-visibility:visible!important;display:block!important}summary{display:none}}'
            '</style></head><body><main><p><a href="#background">Background record and references</a></p>' + _html_blocks(blocks) +
            '<h2>Workflow diagrams</h2>' + figures +
            '<details id="background"><summary>Background record and references</summary><pre>' + html.escape(background) + '</pre></details></main>'
            '</body></html>')
    return {"revision": record.get("revision", 0), "text": text, "html": page, "diagrams": diagrams,
            "plan": plan, "findings": gaps, "usage": usage, "background": background}


def _png(panel):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError as error:
        raise ExportUnavailable("PNG export is unavailable: the local Pillow converter is missing.") from error
    font_bundle = _fonts()
    _check_glyphs([item["value"] for item in panel["primitives"] if item["type"] == "text"], font_bundle, "PNG")
    scale = 2
    image = Image.new("RGB", (panel["width"] * scale, panel["height"] * scale), PAPER)
    draw = ImageDraw.Draw(image)
    fonts = {}
    for item in panel["primitives"]:
        kind = item["type"]
        if kind == "rect":
            x, y, w, h = (item[key] * scale for key in ("x", "y", "w", "h"))
            draw.rounded_rectangle((x, y, x + w, y + h), radius=item["radius"] * scale,
                                   fill=item["fill"], outline=None if item["stroke"] == "none" or item.get("dashed") else item["stroke"], width=2)
            if item.get("dashed"):
                for start, stop, horizontal in (((x, y), (x + w, y), True), ((x, y + h), (x + w, y + h), True),
                                                 ((x, y), (x, y + h), False), ((x + w, y), (x + w, y + h), False)):
                    length = (stop[0] - start[0]) if horizontal else (stop[1] - start[1])
                    for offset in range(0, int(length), 10 * scale):
                        end = min(length, offset + 6 * scale)
                        a = (start[0] + offset, start[1]) if horizontal else (start[0], start[1] + offset)
                        b = (start[0] + end, start[1]) if horizontal else (start[0], start[1] + end)
                        draw.line((a, b), fill=INK, width=2)
        elif kind == "polygon":
            draw.polygon([(x*scale,y*scale) for x,y in item['points']],fill=item['fill'],outline=INK,width=2)
        elif kind == "text":
            size = item["size"] * scale
            font_key = (size, item["weight"])
            if font_key not in fonts:
                fonts[font_key] = ImageFont.truetype(font_bundle["bold"] if item["weight"] == "bold" else font_bundle["regular"], size=size)
            draw.text((item["x"] * scale, item["y"] * scale), _render_text(item["value"]), font=fonts[font_key], fill=item["colour"], anchor="ms" if item.get("anchor") == "middle" else "ls")
        else:
            points = [(x * scale, y * scale) for x, y in item["points"]]
            draw.line(points, fill=INK, width=2 * scale)
            x, y = points[-1]
            draw.line([(x - 10 * scale, y - 5 * scale), (x, y), (x - 10 * scale, y + 5 * scale)], fill=INK, width=2 * scale)
    output = io.BytesIO()
    image.save(output, format="PNG")
    return output.getvalue()


def _pdf(text, panels=(), blocks=None, background=""):
    # Read only the licensed renderer font bundle. Validate before writing so
    # unsupported glyphs fail clearly rather than become empty squares.
    font_bundle = _fonts()
    values = [text, background] + [item["value"] for panel in panels for item in panel["primitives"] if item["type"] == "text"]
    _check_glyphs(values, font_bundle, "PDF")
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4, landscape
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Flowable, KeepTogether
    except ImportError as error:
        raise ExportUnavailable("PDF export is unavailable: the local ReportLab converter is missing.") from error

    class Drawing(Flowable):
        def __init__(self, panel):
            super().__init__()
            self.panel = panel
            self.width = 760
            self.height = panel["height"] * self.width / panel["width"]

        def draw(self):
            c = self.canv
            factor = self.width / self.panel["width"]
            c.saveState()
            c.scale(factor, factor)
            height = self.panel["height"]
            for item in self.panel["primitives"]:
                kind = item["type"]
                if kind == "rect":
                    c.setFillColor(colors.HexColor(item["fill"]))
                    if item["stroke"] != "none":
                        c.setStrokeColor(colors.HexColor(item["stroke"]))
                    c.setDash([6, 4] if item.get("dashed") else [])
                    c.roundRect(item["x"], height - item["y"] - item["h"], item["w"], item["h"], item["radius"], stroke=int(item["stroke"] != "none"), fill=1)
                    c.setDash([])
                elif kind == "polygon":
                    c.setFillColor(colors.HexColor(item['fill']));c.setStrokeColor(colors.HexColor(INK))
                    path=c.beginPath()
                    for number,(x,y) in enumerate(item['points']):(path.moveTo if number==0 else path.lineTo)(x,height-y)
                    path.close();c.drawPath(path,stroke=1,fill=1)
                elif kind == "text":
                    c.setFillColor(colors.HexColor(item["colour"]))
                    c.setFont(font_bundle["bold_name"] if item["weight"] == "bold" else font_bundle["normal_name"], item["size"])
                    (c.drawCentredString if item.get("anchor") == "middle" else c.drawString)(item["x"], height - item["y"], _render_text(item["value"]))
                else:
                    c.setStrokeColor(colors.HexColor(INK))
                    c.setLineWidth(2)
                    path = c.beginPath()
                    for number, (x, y) in enumerate(item["points"]):
                        (path.moveTo if number == 0 else path.lineTo)(x, height - y)
                    c.drawPath(path)
                    x, y = item["points"][-1]
                    c.line(x - 10, height - y + 5, x, height - y)
                    c.line(x, height - y, x - 10, height - y - 5)
            c.restoreState()

    output = io.BytesIO()
    doc = SimpleDocTemplate(output, pagesize=landscape(A4), rightMargin=40, leftMargin=40,
                            topMargin=30, bottomMargin=34, title="Clarity Engine | Discovery", author="Clarity Engine")
    base = ParagraphStyle("CEBody", parent=getSampleStyleSheet()["Normal"],
                          fontName=font_bundle["normal_name"], fontSize=10.5, leading=14,
                          textColor=colors.HexColor(INK), spaceAfter=3, splitLongWords=True)
    styles = {}
    for level, size in ((1, 25), (2, 19), (3, 14), (4, 11.5)):
        styles[level] = ParagraphStyle("CEHeading" + str(level), parent=base,
                                       fontName=font_bundle["bold_name"], fontSize=size, leading=size*1.25,
                                       spaceBefore=16 if level > 1 else 0, spaceAfter=9, keepWithNext=True)
    story = []
    blocks = blocks if blocks is not None else [{"kind": "body", "text": line, "indent": 0} for line in text.splitlines() if line]
    group = []
    def finish_group():
        nonlocal group
        if group:
            # Include any preceding heading chain so a kept task/answer group
            # cannot strand its section heading on the previous page.
            while story and isinstance(story[-1], Paragraph) and story[-1].getKeepWithNext():
                group.insert(0, story.pop())
            height = sum(p.wrap(doc.width - 12, doc.height - 12)[1] + p.getSpaceBefore() + p.getSpaceAfter() for p in group)
            if height <= doc.height - 12:
                story.append(KeepTogether(group))
            else:
                story.extend(group)
            group = []
    for block in blocks:
        if block["kind"] == "heading":
            finish_group()
        style = styles[block["level"]] if block["kind"] == "heading" else ParagraphStyle(
            "CEIndented", parent=base, leftIndent=min(block["indent"], 4)*12, keepWithNext=block.get("keep", False))
        paragraph = Paragraph(escape(_render_text(block["text"])).replace("\n", "<br/>"), style)
        if block["kind"] == "heading" and block["level"] == 4 or group:
            group.append(paragraph)
        else:
            story.append(paragraph)
    finish_group()
    if panels:
        story.append(PageBreak())
        for number, panel in enumerate(panels):
            if number: story.append(PageBreak())
            story.append(Drawing(panel))
    if background:
        story.extend([PageBreak(), Paragraph("Background record and references", styles[2])])
        bg_style = ParagraphStyle("CEBackground", parent=base, fontSize=9.5, leading=12, spaceAfter=2)
        for line in background.splitlines():
            if line:
                indent = (len(line) - len(line.lstrip())) // 2
                style = ParagraphStyle("CEBackgroundIndent", parent=bg_style, leftIndent=min(indent, 8)*10)
                story.append(Paragraph(escape(_render_text(line.lstrip())), style))
    style = base

    def footer(canvas, document):
        canvas.saveState()
        canvas.setFont(font_bundle["normal_name"], 8)
        # The SIL licence permits notices in easily viewed metadata. No font
        # binaries are copied into the repository; PDFs embed needed glyphs.
        canvas.setSubject("Rendering font: Liberation Sans, SIL Open Font License 1.1.\n" + font_bundle["licence"])
        canvas.setFillColor(colors.HexColor(MUTED))
        canvas.drawString(40, 18, "Clarity Engine | Source version is recorded in the content")
        canvas.drawRightString(landscape(A4)[0] - 40, 18, str(document.page))
        canvas.restoreState()

    doc.build(story or [Paragraph("No permitted content recorded.", style)], onFirstPage=footer, onLaterPages=footer)
    return output.getvalue()


def _check_text(value):
    """Reject invalid XML characters consistently rather than corrupt an export."""
    if isinstance(value, dict):
        for key, item in value.items():
            _check_text(key)
            _check_text(item)
    elif isinstance(value, list):
        for item in value:
            _check_text(item)
    elif isinstance(value, str):
        for char in value:
            number = ord(char)
            if number not in (9, 10, 13) and (number < 32 or 0xD800 <= number <= 0xDFFF or number in (0xFFFE, 0xFFFF)):
                raise ValueError("An answer contains an unsupported control character. Correct it before exporting.")


def diagram_bundle(record, workflow_id="all", format="svg"):
    if format not in {"svg", "png", "pdf", "text", "zip"}:
        raise ValueError("Choose SVG, PNG, PDF, text or ZIP.")
    _check_text(record)
    workflows = record.get("workflows", [])
    selected = workflows if workflow_id == "all" else [w for w in workflows if _s(w.get("id")) == _s(workflow_id)]
    if workflow_id != "all" and not selected:
        raise ValueError("That workflow is not available in the permitted record.")
    revision = _s(record.get("revision", 0))
    stem = "Clarity-Engine-workflows-r" + re.sub(r"[^0-9A-Za-z_-]", "", revision)[:24]
    documents = [_workflow_document(record, w) for w in selected]
    texts = [_document_text(blocks) + "\n\n" + background for blocks, background, _ in documents]
    combined = "Clarity Engine | Workflow export\nSource revision: " + revision + "\n\n" + "\n\n".join(texts)
    if format == "text" and workflow_id != "all":
        return combined.encode(), "text/plain; charset=utf-8", stem + ".txt"
    if format == "pdf" and workflow_id != "all":
        blocks, background, scoped = documents[0]
        panels = _panels(scoped, scoped["workflows"][0])
        return _pdf(_document_text(blocks), panels, blocks, background), "application/pdf", stem + ".pdf"
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        index = {"brand": "Clarity Engine", "source_revision": record.get("revision", 0),
                 "schema": record.get("schema"), "format": format, "workflows": [],
                 "notes": "Every listed panel, matching text and background belong together. Task display order is not sequence. Generic ZIP contains SVG. Re-export after any saved change."}
        for workflow, (blocks, background, scoped) in zip(selected, documents):
            folder = _slug(workflow.get("id"))
            panels = _panels(scoped, scoped["workflows"][0])
            files = []
            if format == "pdf":
                name = folder + "/workflow.pdf"
                archive.writestr(name, _pdf(_document_text(blocks), panels, blocks, background))
                files.append(name)
            elif format != "text":
                for number, panel in enumerate(panels, 1):
                    extension = "png" if format == "png" else "svg"
                    name = folder + "/panel-" + str(number).zfill(2) + "." + extension
                    archive.writestr(name, _png(panel) if extension == "png" else _svg(panel, _s(workflow.get("id")) + "-panel-" + str(number)).encode())
                    files.append(name)
            text_name, bg_name = folder + "/matching-text.txt", folder + "/background.txt"
            archive.writestr(text_name, _document_text(blocks).encode())
            archive.writestr(bg_name, background.encode())
            index["workflows"].append({"id": workflow.get("id"), "name": workflow.get("name"), "panels": files, "text": text_name, "background": bg_name})
        archive.writestr("index.json", json.dumps(index, ensure_ascii=False, indent=2).encode())
        archive.writestr("READ-ME.txt", ("Clarity Engine | Workflow downloads\nOpen index.json to match panels, reading text and background references. Generic ZIP contains SVG.\n" + KEY + "\nSource revision: " + revision).encode())
        if format in ("png", "pdf"):
            archive.writestr("font-licence.txt", _fonts()["licence"].encode())
    return output.getvalue(), "application/zip", stem + "-" + format + ".zip"


def report_export(record, format="html"):
    report = build_report(record)
    stem = "Clarity-Engine-discovery-r" + re.sub(r"[^0-9A-Za-z_-]", "", _s(report["revision"]))[:24]
    if format == "html":
        return report["html"].encode(), "text/html; charset=utf-8", stem + ".html"
    if format == "json":
        return json.dumps(report, ensure_ascii=False, indent=2).encode(), "application/json", stem + ".json"
    if format == "pdf":
        reading, references = _reading_record(record)
        gaps = _gaps(reading)
        blocks = _plain_report(reading, [], gaps, _plan(reading, gaps), _usage(reading), structured=True)
        panels = []
        for workflow in record.get("workflows", []):
            scoped = _workflow_document(record, workflow, references)[2]
            panels.extend(_panels(scoped, scoped["workflows"][0]))
        return _pdf(_document_text(blocks), panels, blocks, report["background"]), "application/pdf", stem + ".pdf"
    raise ValueError("Choose HTML, PDF or JSON.")
