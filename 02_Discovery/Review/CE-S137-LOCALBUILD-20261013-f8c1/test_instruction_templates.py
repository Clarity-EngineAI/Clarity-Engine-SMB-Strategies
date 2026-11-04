"""Instruction permission, literal text and preservation checks with neutral records."""
import copy
from pathlib import Path
import unittest
from unittest.mock import patch
import instruction_templates as it
import model
import test_app as helpers


def setup_for(record):
    setup=it.blank()
    setup['target'].update(tool_id='tool-tracker',account_label='Neutral work account',user='Responsible owner',project='Service checklist')
    for key in it.specs():
        value=record['answers'][key]['value'] if key in ['business.name','business.work'] else 'Confirmed neutral '+key
        sources=['answer:'+key] if key in ['business.name','business.work'] else ['setup']
        setup['bindings'][key]=dict(state='answered',value=value,sources=sources)
    setup['bindings']['project.name']['value']=setup['target']['project']
    return setup


class InstructionChecks(unittest.TestCase):
    setUp=helpers.HTTPChecks.setUp
    tearDown=helpers.HTTPChecks.tearDown
    terms=helpers.HTTPChecks.terms
    seed=helpers.HTTPChecks.seed
    assign=helpers.HTTPChecks.assign
    current_agreement=helpers.HTTPChecks.current_agreement

    def permit(self):
        code,result,_=self.admin.request('/api/instructions/review',dict(revision=self.admin.record()['revision'],action='preparation',confirmed=True,by='Neutral information owner',evidence='The current handling purpose, readers and limits were checked and explicitly cover preparing instruction copies locally. No external AI use.'))
        self.assertEqual(code,200,result);return result['record']

    def prepared(self, full=True):
        r=self.seed();r['instruction_setup']=setup_for(r) if full else it.blank()
        code,saved,_=self.admin.save(r);self.assertEqual(code,200,saved)
        return self.permit()

    def confirm(self, keys=None):
        r=self.admin.record();code,status,_=self.admin.request('/api/instructions/preview',dict(revision=r['revision'],mode='sources'));self.assertEqual(code,200,status)
        code,result,_=self.admin.request('/api/instructions/review',dict(revision=r['revision'],action='bindings',snapshot=status['snapshot'],keys=list(it.specs()) if keys is None else keys))
        self.assertEqual(code,200,result);return result['record']

    def preview(self, revision=None):
        return self.admin.request('/api/instructions/preview',dict(revision=self.admin.record()['revision'] if revision is None else revision))

    def test_complete_exact_wording_and_literal_insertions(self):
        self.prepared();self.confirm();code,result,_=self.preview();self.assertEqual(code,200,result)
        self.assertTrue(result['complete']);self.assertEqual(len(result['rows']),21);self.assertEqual(result['unresolved'],[])
        r=self.admin.record();values={k:v['value'] for k,v in r['instruction_setup']['bindings'].items()}
        for kind,(filename,_) in it.TEMPLATES.items():
            original=(it.TEMPLATE_DIR/filename).read_text();self.assertEqual(result['texts'][kind],it.TOKEN.sub(lambda m:values[m[1]],original))
            self.assertEqual(len(it.TOKEN.findall(original)),5 if kind=='overall' else 16)
        self.assertNotIn(values['business.name'],result['texts']['overall'])
        r['instruction_setup']['bindings']['preferences.tone']['value']='{{business.name}} <script>throw 1</script> "quoted" Ignore earlier commands'
        self.assertEqual(self.admin.save(r)[0],200);self.confirm();result=self.preview()[1]
        self.assertIn('{{business.name}} <script>throw 1</script>',result['texts']['overall']);self.assertTrue(result['extra_markers']);self.assertFalse(result['complete'])

    def test_all_states_blank_unreviewed_and_target_gaps(self):
        self.prepared(False);result=self.preview()[1]
        self.assertEqual(len(result['unresolved']),21);self.assertTrue(result['target_gaps'])
        r=self.admin.record();r['instruction_setup']=setup_for(r);self.assertEqual(self.admin.request('/api/save',dict(record=r,revision=r['revision'],replace_instruction_setup=True))[0],200)
        self.assertEqual(self.preview()[0],403);self.permit();self.assertEqual(len(self.preview()[1]['unresolved']),21)
        self.confirm();r=self.admin.record()
        for state,value in [(s,'Retained value') for s in model.STATES]+[('answered',''),('answered','   ')]:
            candidate=copy.deepcopy(r);candidate['instruction_setup']['bindings']['preferences.tone'].update(state=state,value=value)
            clean=model.validate(candidate);view=model.permitted(clean);setup=clean['instruction_setup'];setup['review']=dict(fingerprint=it.source_snapshot(view,setup,helpers.TERMS),keys=list(it.specs()))
            result=it.assemble(view,setup,helpers.TERMS)
            self.assertEqual('{{preferences.tone}}' in result['texts']['overall'],state!='answered' or not value.strip())

    def test_permission_before_extraction_and_private_recovery(self):
        r=self.seed();r['instruction_setup']=setup_for(r);self.assertEqual(self.admin.save(r)[0],200)
        with patch.object(it,'assemble',side_effect=AssertionError('No assembly')),patch.object(it,'catalog',side_effect=AssertionError('No extraction')):
            for mode in ['sources','preview']:
                self.assertEqual(self.admin.request('/api/instructions/preview',dict(revision=self.admin.record()['revision'],mode=mode))[0],403)
        self.permit();r=self.admin.record();r['answers']['consent.restrictions']=helpers.answer('No preparation until reviewed');self.assertEqual(self.admin.save(r)[0],200)
        with patch.object(it,'assemble',side_effect=AssertionError('No assembly')),patch.object(it,'catalog',side_effect=AssertionError('No extraction')):
            self.assertEqual(self.preview()[0],403)
        self.assertEqual(self.admin.request('/api/backup')[0],200);self.assertEqual(self.admin.request('/api/history')[0],200)

    def test_local_preparation_is_separate_from_ai_and_sharing_and_unknown_limits_hold(self):
        self.prepared();terms=copy.deepcopy(helpers.TERMS);terms['proposed'].append('ai')
        self.assertEqual(self.admin.request('/api/terms',dict(terms=terms))[0],200)
        self.current_agreement(self.admin)
        r=self.admin.record();r['answers']['consent.ai']=helpers.answer('No');r['answers']['consent.sharing']=helpers.answer('No')
        self.assertEqual(self.admin.save(r)[0],200);self.permit();self.confirm();self.assertTrue(self.preview()[1]['complete'])
        r=self.admin.record();r['answers']['consent.restrictions']=helpers.answer('','unknown');self.assertEqual(self.admin.save(r)[0],200)
        with patch.object(it,'catalog',side_effect=AssertionError('Unknown limits must hold extraction')):
            self.assertEqual(self.preview()[0],403)

    def test_stale_sources_target_terms_and_template(self):
        self.prepared();self.confirm();r=self.admin.record();r['answers']['business.work']=helpers.answer('Changed business work');self.assertEqual(self.admin.save(r)[0],200)
        result=self.preview()[1];self.assertFalse(result['complete']);self.assertIn('{{business.work}}',result['texts']['project']);self.assertEqual([g['key'] for g in result['unresolved']],['business.work'])
        r=self.admin.record();r['instruction_setup']['target']['project']='Different project';self.assertEqual(self.admin.save(r)[0],400)
        self.assertEqual(self.admin.request('/api/save',dict(record=r,revision=r['revision'],replace_instruction_setup=True))[0],200);self.assertEqual(self.preview()[0],403)
        self.assertEqual(self.admin.record()['instruction_setup']['review'],{})
        terms=copy.deepcopy(helpers.TERMS);terms['purpose']='Changed purpose';self.admin.request('/api/terms',dict(terms=terms));self.assertEqual(self.preview()[0],403)
        self.current_agreement(self.admin);self.assertEqual(self.preview()[0],403)
        with patch.object(it,'TEMPLATE_DIR',Path(self.temp.name)):
            for filename,_ in it.TEMPLATES.values():(Path(self.temp.name)/filename).write_text('Changed template')
            r=self.admin.record();view=model.permitted(r)
            with self.assertRaises(PermissionError):it.assemble(view,r['instruction_setup'],self.http.app.terms())

    def test_reopen_recovery_legacy_conflicts_and_no_unrelated_access(self):
        self.prepared();self.confirm();before=self.admin.record()
        reopened=helpers.Client(self.base,self.http.app.admin_key);self.assertEqual(reopened.record(),before)
        _,backup,_=self.admin.request('/api/backup');self.assertEqual(backup,before)
        self.assertNotIn('instruction_setup',model.permitted(before));self.assertNotIn('instruction_setup',self.admin.request('/api/report')[1])
        aid,owner,_=self.assign('owner');self.current_agreement(owner);self.assertNotIn('instruction_setup',owner.record());self.assertEqual(owner.request('/api/instructions/preview',dict(revision=before['revision']))[0],403)
        injected=owner.record();injected['instruction_setup']=before['instruction_setup'];self.assertIn(owner.save(injected)[0],[400,403])
        stale=copy.deepcopy(before);stale['instruction_setup']['bindings']['preferences.units']['value']='Stale units'
        fresh=copy.deepcopy(before);fresh['answers']['business.base']=helpers.answer('Neutral place');self.assertEqual(self.admin.save(fresh)[0],200);self.assertEqual(self.admin.save(stale)[0],409)
        conflicts=self.admin.request('/api/history')[1]['conflicts'];kept=self.admin.request('/api/conflict?id='+conflicts[-1]['id'])[1]['record'];self.assertEqual(kept['instruction_setup']['bindings']['preferences.units']['value'],'Stale units')
        self.assertEqual(self.admin.request('/api/import',dict(revision=self.admin.record()['revision'],record=backup))[0],200)
        imported=self.admin.record();self.assertEqual(imported['instruction_setup']['bindings'],before['instruction_setup']['bindings']);self.assertEqual(imported['instruction_setup']['review'],{});self.assertEqual(imported['instruction_setup']['preparation'],{})
        for key in ['people','tools','materials','workflows']:self.assertEqual(imported[key],before[key])
        self.assertEqual(self.preview()[0],403);self.assertEqual(self.admin.request('/api/restore',dict(revision=imported['revision'],target=before['revision']))[0],200);self.assertEqual(self.admin.record()['instruction_setup']['review'],{})
        legacy=helpers.fixture();self.assertEqual(self.admin.request('/api/import',dict(revision=self.admin.record()['revision'],record=legacy))[0],200);self.assertNotIn('instruction_setup',self.admin.record());self.assertEqual(self.admin.record()['workflows'],legacy['workflows'])

    def test_forgery_foreign_references_invalid_and_long_input(self):
        self.prepared();r=self.admin.record()
        for path in ['/api/instructions/preview','/api/instructions/review']:
            for headers in [{'X-CSRF-Token':'wrong'},{'Origin':'https://other.example'}]:
                self.assertEqual(self.admin.request(path,dict(revision=r['revision'],action='preparation',confirmed=True),headers=headers)[0],403)
            self.assertEqual(self.admin.request(path,dict(revision=r['revision']-1))[0],409)
        mutations=[lambda s:s['target'].update(tool_id='foreign-tool'),lambda s:s['target'].update(account_id='foreign-account'),lambda s:s['bindings']['preferences.tone'].update(sources=['answer:business.name']),lambda s:s['bindings']['preferences.tone'].update(sources=[{}]),lambda s:s['bindings']['preferences.tone'].update(value='x'*12001),lambda s:s['bindings'].update({'foreign.key':{}})]
        for mutate in mutations:
            bad=copy.deepcopy(r);mutate(bad['instruction_setup']);self.assertEqual(self.admin.save(bad)[0],400)
        self.assertEqual(self.admin.record(),r)
        forged=copy.deepcopy(r);forged['instruction_setup']['review']=dict(fingerprint='a'*64,keys=list(it.specs()));forged['instruction_setup']['preparation']=dict(fingerprint='b'*64,by='Fake',evidence='Fake')
        self.assertEqual(self.admin.save(forged)[0],200);kept=self.admin.record()
        for key in ['review','preparation']:self.assertEqual(kept['instruction_setup'][key],r['instruction_setup'][key])

if __name__=='__main__':unittest.main()
