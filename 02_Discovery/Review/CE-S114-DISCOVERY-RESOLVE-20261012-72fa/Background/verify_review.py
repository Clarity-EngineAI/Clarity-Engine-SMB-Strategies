"""Check saved review structure and trace links. This does not test form behaviour."""
from pathlib import Path
import hashlib
import json
import re

BASE = Path(__file__).resolve().parent.parent
ROOT = BASE.parents[2]
OLD = BASE.parent / 'CE-S113-DISCOVERY-AUDIT-20261012-cb79'


def rows(path, pattern):
    result = {}
    for line in path.read_text().splitlines():
        if not line.startswith('| '):
            continue
        parts = [s.strip() for s in line.strip('|').split('|')]
        match = re.match('(' + pattern + r')(?:\s|$)', parts[0])
        if match:
            key = match[1]
            assert key not in result, key
            result[key] = parts[1:]
    return result


original = json.loads((OLD / 'Background/TRACEABILITY.json').read_text())
findings = rows(BASE / 'REVIEW.md', r'I\d{2}')
rules = rows(BASE / 'RULES_REVIEW.md', r'C\d{2}')
requirements = rows(BASE / 'DOCUMENT_DEPENDENCIES_REVIEW.md', r'(?:ALL|BS|PR|SP|SW|CP|QG)\.\d')
groups = rows(BASE / 'DOCUMENT_DEPENDENCIES_REVIEW.md', r'E\d{2}')
scenarios = rows(BASE / 'Background/SCENARIO_CHECKS.md', r'W\d{2}')
assert set(findings) == {f'I{n:02}' for n in range(1, 19)}
assert set(rules) == {f'C{n:02}' for n in range(1, 33)}
assert set(requirements) == {q['id'] for q in original['requirements']}
assert set(groups) == {f'E{n:02}' for n in range(1, 13)}
assert set(scenarios) == {f'W{n:02}' for n in range(1, 21)}

trace = {'asset': 'CE-DISCOVERY-RESOLVE-114', 'version': '1.0', 'status': 'Review',
         'designResolutionOnly': True,
         'sourceTrace': '../CE-S113-DISCOVERY-AUDIT-20261012-cb79/Background/TRACEABILITY.json',
         'findings': [], 'rules': [], 'requirements': [], 'evidenceGroups': [],
         'baselineCoverage': {}}
for item in original['findings']:
    current = findings[item['id']]
    assert set(re.findall(r'C\d{2}', current[1])) == set(item['branches'])
    trace['findings'].append({'id': item['id'], 'sourceLocator': item['sourceLocator'],
                             'treatment': current[0], 'rules': item['branches'], 'check': current[2]})
for item in original['branches']:
    trace['rules'].append({'id': item['id'], 'sourceCondition': item['condition'],
                          'sourceEvidenceLocator': item['evidence'],
                          'resolvedRule': rules[item['id']][0], 'requirements': item['documents'],
                          'findings': [f['id'] for f in trace['findings'] if item['id'] in f['rules']]})
for item in original['requirements']:
    current = requirements[item['id']]
    trace['requirements'].append({'id': item['id'], 'originalMinimum': item['minimum'],
                                 'rules': item['branches'], 'minimum': current[0],
                                 'partial': current[1], 'hold': current[2],
                                 'inherits': [] if item['id'].startswith('ALL.') else ['ALL.1', 'ALL.2']})
for key, values in groups.items():
    trace['evidenceGroups'].append({'id': key, 'minimum': values[0], 'dueAndOwner': values[1]})
forward = {(r['id'], q) for r in trace['rules'] for q in r['requirements']}
reverse = {(c, q['id']) for q in trace['requirements'] for c in q['rules']}
assert forward == reverse, {'forwardOnly': sorted(forward - reverse), 'reverseOnly': sorted(reverse - forward)}
for q in trace['requirements']:
    for ident in re.findall(r'E\d{2}', q['minimum']):
        assert ident in groups, (q['id'], ident)

source_map = (OLD / 'CONDITIONAL_EVIDENCE_MAP_REVIEW.md').read_text().split('## Approved baseline coverage check')[1]
for line in source_map.splitlines():
    if not line.startswith('| '):
        continue
    cells = [s.strip() for s in line.strip('|').split('|')]
    if not re.match(r'(DIS\d|S\d|R\d)', cells[0]):
        continue
    identifiers = []
    for prefix, start, end in re.findall(r'\b(DIS|S|R)(\d{2})(?:-(?:DIS|S|R)(\d{2}))?\b', cells[0]):
        identifiers.extend(f'{prefix}{n:02}' for n in range(int(start), int(end or start) + 1))
    linked = set(re.findall(r'C\d{2}', cells[1]))
    for start, end in re.findall(r'C(\d{2})-C(\d{2})', cells[1]):
        linked.update(f'C{n:02}' for n in range(int(start), int(end) + 1))
    assert linked and linked <= set(rules)
    for ident in identifiers:
        trace['baselineCoverage'][ident] = {'rules': sorted(linked), 'meaning': cells[2]}
for n in range(1, 9):
    trace['baselineCoverage'][f'R{n:02}']['rules'] = [f'C{18+n:02}']
assert set(trace['baselineCoverage']) == ({f'DIS{n:02}' for n in range(1, 11)} |
                                         {f'S{n:02}' for n in range(1, 11)} |
                                         {f'R{n:02}' for n in range(1, 9)})

doc = (BASE / 'DOCUMENT_DEPENDENCIES_REVIEW.md').read_text()
diagram = doc.split('```mermaid')[1].split('```')[0]
edges = re.findall(r'^\s+([A-Z])(?:\[.*?\])? --> ([A-Z])', diagram, re.M)
assert len(edges) == 11, edges
graph = {}
for start, end in edges:
    graph.setdefault(start, []).append(end)


def walk(node, active):
    assert node not in active, ('cycle', node)
    for child in graph.get(node, []):
        walk(child, active | {node})


for node in graph:
    walk(node, set())

trace_path = BASE / 'Background/TRACEABILITY.json'
trace_path.write_text(json.dumps(trace, indent=2, ensure_ascii=False) + '\n')
assert json.loads(trace_path.read_text()) == trace
links = []
for path in BASE.rglob('*.md'):
    if 'governance' in path.relative_to(BASE).parts:
        continue
    text = path.read_text()
    assert '\u2014' not in text, path
    for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', text):
        if '://' in target or target.startswith('#'):
            continue
        resolved = (path.parent / target.split('#')[0]).resolve()
        assert resolved.exists(), (path, target)
        links.append({'from': str(path.relative_to(ROOT)), 'target': str(resolved.relative_to(ROOT))})

protected = json.loads((BASE / 'Background/PROTECTED_START.json').read_text())
changed = [p for p, expected in protected.items() if not (ROOT / p).is_file() or
           hashlib.sha256((ROOT / p).read_bytes()).hexdigest() != expected]
assert not changed, changed
checks = {'asset': trace['asset'], 'version': '1.0', 'status': 'PASS',
          'checkType': 'Structural checks plus separately recorded document-based scenario review',
          'findings': len(findings), 'rules': len(rules), 'requirements': len(requirements),
          'evidenceGroups': len(groups), 'baselineHeadings': len(trace['baselineCoverage']),
          'reciprocalRuleSectionLinks': len(forward), 'deskCases': len(scenarios),
          'acyclicDiagramEdges': len(edges), 'localLinksChecked': len(links),
          'protectedFiles': len(protected), 'protectedChanges': changed,
          'savedReadback': True, 'links': links,
          'limits': ['No original-field inventory/migration audit', 'No runtime/form/generation test',
                     'No participant or burden trial', 'No actual client/account/control or finance check',
                     'No rendered diagram/document, physical-print or accessibility check',
                     'No external action, installation, connection, settings, subagents or Git mutation']}
(BASE / 'Background/CHECKS.json').write_text(json.dumps(checks, indent=2) + '\n')
print(json.dumps({key: value for key, value in checks.items() if key != 'links'}, indent=2))
