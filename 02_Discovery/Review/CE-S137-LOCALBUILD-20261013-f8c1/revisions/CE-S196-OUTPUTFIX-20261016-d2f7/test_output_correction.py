"""Local neutral regressions. No listening service, private archive or target access."""
import copy
import importlib.util
import io
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
import zipfile
from pypdf import PdfReader
from reportlab.pdfbase.pdfmetrics import stringWidth
import model, policies, outputs
from server import App, TERMS_KEYS
from test_outputs import fixture


def payload_text(data, name):
    if name.endswith('.pdf'):
        return '\n'.join(p.extract_text() for p in PdfReader(io.BytesIO(data)).pages)
    if name.endswith('.zip'):
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            return '\n'.join(archive.namelist()) + '\n' + '\n'.join(payload_text(archive.read(n), n) for n in archive.namelist())
    if name.endswith('.png'):
        # Pixels share the independently checked scoped primitive content.
        from PIL import Image
        Image.open(io.BytesIO(data)).verify()
        return ''
    return data.decode()


class CorrectionTests(unittest.TestCase):
    def test_saved_values_plan_findings_usage_and_json_shape(self):
        original = Path.cwd() / '03_Security/Internal/CE-S185-PY315-20261015-b3f6/local-evidence/final-readback/ClarityEngineRecovery/outputs.py'
        spec = importlib.util.spec_from_file_location('preserved_exporter', original)
        old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
        record = fixture(); before = copy.deepcopy(record)
        record['extra_permitted'] = {'plain_value': 'EXTENSION_KEEP_āēīōū'}
        before = copy.deepcopy(record)
        prior, current = old.build_report(record), outputs.build_report(record)
        self.assertEqual(set(prior), set(current))
        self.assertNotIn('No workflows recorded.', current['html'])
        for key in ('revision', 'findings', 'plan', 'usage'):
            self.assertEqual(prior[key], current[key])
        self.assertEqual(record, before)
        self.assertIn('EXTENSION_KEEP_āēīōū', current['background'])
        self.assertIn('EXTENSION_KEEP_āēīōū', payload_text(outputs.report_export(record, 'pdf')[0], 'report.pdf'))
        self.assertEqual(json.loads(outputs.report_export(record, 'json')[0])['plan'], prior['plan'])
        self.assertEqual([d['workflow'] for d in prior['diagrams']], [d['workflow'] for d in current['diagrams']])

    def test_selected_workflow_cannot_export_unrelated_data(self):
        record = fixture()
        record['answers']['hidden_business'] = {'value': 'FORBIDDEN_BUSINESS_769', 'state': 'answered'}
        record['workflows'][1]['name'] = 'FORBIDDEN_WORKFLOW_769'
        record['workflows'][1]['tasks'][0]['name'] = 'FORBIDDEN_TASK_769'
        record['private_history'] = {'value': 'FORBIDDEN_HISTORY_769'}
        record['people'].append({'id': 'unrelated-person', 'name': 'FORBIDDEN_PERSON_769'})
        # A mention in prose is not authority to fetch an entity's full record.
        record['workflows'][0]['review'] = 'unrelated-person'
        record['improvements'][0]['title'] = 'FORBIDDEN_IMPROVEMENT_769'
        record['workflows'][0]['extension'] = {'value': 'PERMITTED_WORKFLOW_EXTENSION_769'}
        for fmt in ('svg', 'png', 'pdf', 'text', 'zip'):
            with self.subTest(fmt=fmt):
                data, mime, name = outputs.diagram_bundle(record, 'workflow-1', fmt)
                text = payload_text(data, name)
                self.assertNotIn('FORBIDDEN_', text)
                self.assertIn('PERMITTED_WORKFLOW_EXTENSION_769', text)
                self.assertIn('Unresolved reference', text)
                scoped = outputs._workflow_document(record, record['workflows'][0])[2]
                self.assertNotIn('FORBIDDEN_', json.dumps(scoped))

    def test_assigned_download_and_permission_holds_without_service(self):
        record = fixture()
        terms = dict.fromkeys(TERMS_KEYS, 'Neutral handling details')
        terms.update(restrictions='None', proposed=['notes', 'sharing'])
        def answer(value): return {'value': value, 'state': 'answered'}
        record['answers'].update({'consent.terms': answer('Yes'), 'consent.terms_version': answer(policies.fingerprint(terms)),
                                 'consent.notes': answer('Yes'), 'consent.sharing': answer('Yes')})
        record['answers']['ai.personal'] = answer('No')
        record['answers']['ai.tried'] = answer('FORBIDDEN_INACTIVE_FOLLOWUP_769')
        record['workflows'][1]['name'] = 'FORBIDDEN_ASSIGNED_WORKFLOW_769'
        app = App.__new__(App)
        app.store = SimpleNamespace(record=lambda: copy.deepcopy(record), own=lambda a: copy.deepcopy(record), setting=lambda key, default=None: terms)
        assignment = dict(role='owner', downloads=True, download_workflows=['workflow-1'], terms=terms)
        filtered = app.filtered_diagram(assignment, 'workflow-1')
        for fmt in ('html', 'json', 'pdf'):
            data, _, name = outputs.report_export(filtered, fmt)
            self.assertNotIn('FORBIDDEN_', payload_text(data, name))
        for fmt in ('svg', 'png', 'pdf', 'text', 'zip'):
            data, _, name = outputs.diagram_bundle(filtered, 'workflow-1', fmt)
            self.assertNotIn('FORBIDDEN_', payload_text(data, name))
        permitted = app.permitted(record)
        self.assertNotIn('ai.tried', permitted['answers'])
        self.assertEqual(record['answers']['ai.tried']['value'], 'FORBIDDEN_INACTIVE_FOLLOWUP_769')
        for key, value in (('downloads', False), ('role', 'staff'), ('download_workflows', [])):
            blocked = {**assignment, key: value}
            with self.assertRaises(PermissionError): app.filtered_diagram(blocked, 'workflow-1')
        for key, value in (('consent.terms', 'No'), ('consent.notes', 'No'), ('consent.sharing', 'No'),
                           ('consent.restrictions', 'Do not disclose'), ('consent.terms_version', 'old')):
            prior = record['answers'].get(key); record['answers'][key] = answer(value)
            with self.assertRaises(PermissionError): app.filtered_diagram(assignment, 'workflow-1')
            if prior is None: record['answers'].pop(key)
            else: record['answers'][key] = prior
        terms['restrictions'] = 'Specific limit'; record['answers']['consent.terms_version'] = answer(policies.fingerprint(terms))
        with self.assertRaises(PermissionError): app.filtered_diagram(assignment, 'workflow-1')

    def test_diamond_centred_with_measured_inset_and_full_label(self):
        fonts = outputs._fonts()
        for title in ('Check', 'Check the finished work', 'Māori ā ē ī ō ū', 'A very long title ' * 15, 'W'*90):
            with self.subTest(title=title[:30]):
                primitives=[]; outputs._box(primitives, 40, 164, 320, 124, title, 'INTERNAL_CODE_NOT_ON_DIAMOND', decision=True)
                lines = [p for p in primitives if p['type'] == 'text']
                self.assertTrue(1 <= len(lines) <= 2)
                self.assertTrue(all(p['anchor'] == 'middle' and p['x'] == 200 for p in lines))
                self.assertNotIn('INTERNAL_CODE_NOT_ON_DIAMOND', json.dumps(lines))
                for line in lines:
                    width=stringWidth(line['value'], fonts['bold_name'], 12)
                    extent=max(abs(line['y']-11-226), abs(line['y']+3-226))
                    available=320*(1-extent/62)-24
                    self.assertLessEqual(width, available)
                record=fixture();record['workflows'][0]['tasks'][1]['name']=title
                report=outputs.build_report(record)
                self.assertIn(title, report['background'])

    def test_answer_punctuation_is_never_a_heading_and_text_is_escaped(self):
        record=fixture();marker='Answer: a colon.\n3. Recommended project plan\n<script>neutral</script>'
        record['answers']['business']['value']=marker
        report=outputs.build_report(record)
        self.assertNotIn('<script>', report['html'])
        self.assertIn('Answer: a colon.<br>3. Recommended project plan<br>&lt;script&gt;', report['html'])
        self.assertEqual(report['html'].count('<h2 class="indent-0">3. Recommended project plan</h2>'), 1)
        self.assertLess(report['html'].index('1. Discovery:'), report['html'].index('Workflow diagrams'))
        self.assertIn('tabindex="0"', report['html'])

    def test_download_shapes_indexes_and_generic_zip_alias(self):
        record=fixture()
        for fmt in ('svg','png','text','pdf','zip'):
            data,mime,name=outputs.diagram_bundle(record, 'all', fmt)
            self.assertEqual(mime,'application/zip')
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                index=json.loads(z.read('index.json'))
                self.assertEqual(index['source_revision'],record['revision'])
                for item in index['workflows']:
                    for member in item['panels']+[item['text'],item['background']]: self.assertIn(member,z.namelist())
                self.assertIn('Generic ZIP contains SVG',z.read('READ-ME.txt').decode())
                if fmt=='zip': self.assertTrue(any(n.endswith('.svg') for n in z.namelist()))
        data,mime,name=outputs.diagram_bundle(record,'workflow-1','pdf')
        self.assertEqual(mime,'application/pdf');self.assertTrue(name.endswith('.pdf'))
        text=payload_text(data,name)
        self.assertIn('Background record and references',text)
        self.assertNotIn(str(Path.home()),text)

if __name__=='__main__': unittest.main()
