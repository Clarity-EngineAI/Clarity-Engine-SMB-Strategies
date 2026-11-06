"""Verify this review and inspect S114 without modifying earlier evidence."""
from pathlib import Path
import hashlib
import json
import re

BASE = Path(__file__).resolve().parent.parent
ROOT = BASE.parents[2]
OLD = BASE.parent / 'CE-S114-DISCOVERY-RESOLVE-20261012-72fa'


def rows(path, pattern):
    found = {}
    for line in path.read_text().splitlines():
        if not line.startswith('| '):
            continue
        cells = [c.strip() for c in line.strip('|').split('|')]
        match = re.match('(' + pattern + r')(?:\s|$)', cells[0])
        if match:
            assert match[1] not in found
            found[match[1]] = cells[1:]
    return found


findings = rows(OLD / 'REVIEW.md', r'I\d{2}')
rules = rows(OLD / 'RULES_REVIEW.md', r'C\d{2}')
requirements = rows(OLD / 'DOCUMENT_DEPENDENCIES_REVIEW.md', r'(?:ALL|BS|PR|SP|SW|CP|QG)\.\d')
groups = rows(OLD / 'DOCUMENT_DEPENDENCIES_REVIEW.md', r'E\d{2}')
cases = rows(OLD / 'Background/SCENARIO_CHECKS.md', r'W\d{2}')
trace = json.loads((OLD / 'Background/TRACEABILITY.json').read_text())
assert set(findings) == {f'I{n:02}' for n in range(1, 19)}
assert set(rules) == {f'C{n:02}' for n in range(1, 33)}
assert set(groups) == {f'E{n:02}' for n in range(1, 13)}
assert set(cases) == {f'W{n:02}' for n in range(1, 21)}
assert len(requirements) == 19
for item in trace['findings']:
    assert findings[item['id']][0] == item['treatment']
    assert set(re.findall(r'C\d{2}', findings[item['id']][1])) == set(item['rules'])
for item in trace['rules']:
    assert rules[item['id']][0] == item['resolvedRule']
for item in trace['requirements']:
    assert requirements[item['id']] == [item['minimum'], item['partial'], item['hold']]
for item in trace['evidenceGroups']:
    assert groups[item['id']] == [item['minimum'], item['dueAndOwner']]
forward = {(r['id'], q) for r in trace['rules'] for q in r['requirements']}
reverse = {(r, q['id']) for q in trace['requirements'] for r in q['rules']}
assert forward == reverse and len(forward) == 142
assert set(trace['baselineCoverage']) == ({f'DIS{n:02}' for n in range(1, 11)} |
                                         {f'S{n:02}' for n in range(1, 11)} |
                                         {f'R{n:02}' for n in range(1, 9)})
diagram = (OLD / 'DOCUMENT_DEPENDENCIES_REVIEW.md').read_text().split('```mermaid')[1].split('```')[0]
edges = re.findall(r'^\s+([A-Z])(?:\[.*?\])? --> ([A-Z])', diagram, re.M)
assert len(edges) == 11
graph = {}
for start, end in edges:
    graph.setdefault(start, []).append(end)


def visit(node, active):
    assert node not in active
    for child in graph.get(node, []):
        visit(child, active | {node})


for node in graph:
    visit(node, set())

protected = json.loads((BASE / 'Background/PROTECTED_START.json').read_text())
changed = [p for p, digest in protected.items() if not (ROOT / p).is_file() or
           hashlib.sha256((ROOT / p).read_bytes()).hexdigest() != digest]
assert not changed, changed
links = []
for base in [BASE, OLD]:
    for path in base.rglob('*.md'):
        if 'governance' in path.relative_to(base).parts:
            continue
        content = path.read_text()
        assert '\u2014' not in content
        assert path.read_bytes() == content.encode()
        for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', content):
            if '://' in target or target.startswith('#'):
                continue
            dest = (path.parent / target.split('#')[0]).resolve()
            if dest == BASE / 'Background/CHECKS.json':
                continue
            assert dest.is_file(), (path, target)
            links.append({'from': str(path.relative_to(ROOT)), 'target': str(dest.relative_to(ROOT))})

checks = {'asset': 'CE-DEPENDENCY-REVIEW-115', 'version': '1.0', 'status': 'PASS',
          'checkType': 'Read-only S114 structure/trace validation; S115 saved links/readback and scoped preservation',
          'findings': len(findings), 'rules': len(rules), 'requirements': len(requirements),
          'evidenceGroups': len(groups), 'baselineHeadings': len(trace['baselineCoverage']),
          'reciprocalRuleSectionLinks': len(forward), 'deskCasesPresent': len(cases),
          'acyclicDiagramEdges': len(edges), 'localLinksChecked': len(links),
          'protectedFiles': len(protected), 'protectedChanges': changed,
          'savedReadback': True, 'links': links,
          'semanticReview': 'Reviewer read all 20 written cases; conclusions in REVIEW_RECORD.md are not runtime test results',
          'limits': ['No complete original-field mapping/migration audit', 'No form/generation/runtime or rendered-output check',
                     'No participant/burden trial or actual client/account/control/financial test',
                     'No candidate acceptance, blueprint/build authority, master adoption or client release']}
output = BASE / 'Background/CHECKS.json'
output.write_text(json.dumps(checks, indent=2) + '\n')
assert json.loads(output.read_text()) == checks
print(json.dumps({k: v for k, v in checks.items() if k != 'links'}, indent=2))
