"""Check local neutral specimen artifacts. Does not test a live app or reader."""
from pathlib import Path
from html.parser import HTMLParser
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[4]
SKILL = ROOT / "11_Training_and_Adoption/Skills/Review/clarity-guide-creator"
inputs = json.loads((HERE / "INPUTS.json").read_text())
text = inputs["account_text"]
mac = (HERE / "Mac_section.md").read_text()
windows = (HERE / "Windows_section.md").read_text()
changed = (HERE / "Mac_changed_section.md").read_text()
assert (HERE / "account-instructions.txt").read_text().rstrip("\n") == text
assert len(text) <= min(inputs["fixture_capacity"], inputs["fixture_ceiling"])
for platform, specimen, wrong_keys in [("mac", mac, "Ctrl+"), ("windows", windows, "Command+")]:
    assert specimen.count("> " + text) == 1
    assert wrong_keys not in specimen
    for key in ["select", "copy"]:
        assert inputs["platforms"][platform][key] in specimen
    assert "Select Save. Close Settings." in specimen
assert mac.replace("on Mac", "on Windows").replace("TextEdit", "Notepad").replace("Command+", "Ctrl+") == windows
assert changed == mac.replace("Settings, then Account, then Instructions for Claude", "Settings, then Your Claude, then Instructions for Claude")
assert json.loads((HERE / "progress_old.json").read_text()) == inputs["old_progress"]
assert json.loads((HERE / "progress_new.json").read_text())["steps"] == {}
for name in ["HOLD_MISSING.md", "HOLD_WITHDRAWN.md"]:
    held = (HERE / name).read_text()
    assert text not in held and "[ ]" not in held

class PreparedTextParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []
        self.in_pre = False
        self.text = []
    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        if tag == "pre":
            self.in_pre = True
    def handle_endtag(self, tag):
        if tag == "pre":
            self.in_pre = False
    def handle_data(self, data):
        if self.in_pre:
            self.text.append(data)

parsed = PreparedTextParser()
parsed.feed((HERE / "literal_section.html").read_text())
assert "".join(parsed.text) == inputs["literal_text"]
assert "script" not in parsed.tags
for source in SKILL.rglob("*.md"):
    for target in re.findall(r"\]\(([^)]+)\)", source.read_text()):
        if not target.startswith(("http:", "https:")):
            assert (source.parent / target.split("#")[0]).is_file(), (source, target)
print("PASS: exact prepared text, platform separation, explicit simulated save, changed Mac route, preserved progress, held text, literal HTML data and skill reference paths.")
print("Scope: local authored artifacts only. Live OS/product/browser/print/participant checks NOT RUN. Skill completion HELD.")
