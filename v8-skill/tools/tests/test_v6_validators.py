#!/usr/bin/env python3
import json, subprocess, sys, tempfile, hashlib
from pathlib import Path
TOOLS=Path(__file__).resolve().parents[1]
def dump(p,obj): p.write_text(json.dumps(obj),encoding='utf-8'); return p
class V6Tests:
    def run_tool(self,script,*args): return subprocess.run([sys.executable,str(TOOLS/script),*map(str,args)],capture_output=True,text=True)
    def run_all(self):
        checks=[self.test_timeline_pass, self.test_timeline_gap_fails, self.test_asset_pass, self.test_asset_unknown_rights_fails,
                self.test_audio_pass, self.test_audio_duration_fails, self.test_text_pass, self.test_text_overflow_fails, self.test_text_source_mismatch_fails,
                self.test_chunks_pass, self.test_chunk_gap_fails, self.test_release_blocker_fails, self.test_dependency_lock_pass,
                self.test_public_secret_fails, self.test_change_safety_fails, self.test_package_manifest_pass, self.test_nondeterministic_source_fails, self.test_nested_timeline_overlap_fails, self.test_release_with_evidence_passes]
        failed=[]
        for t in checks:
            try: t(); print('PASS',t.__name__)
            except Exception as e: failed.append((t.__name__,str(e))); print('FAIL',t.__name__,e)
        print(f'\n{len(checks)-len(failed)}/{len(checks)} synthetic V6 tests passed')
        return 1 if failed else 0
    def temp(self): return tempfile.TemporaryDirectory()
    def test_timeline_pass(self):
        with self.temp() as td:
            p=dump(Path(td)/'t.json',{'fps':24,'durationFrames':48,'segments':[{'id':'a','startFrame':0,'endFrame':24},{'id':'b','startFrame':24,'endFrame':48}]})
            assert self.run_tool('validate_timeline_contract.py','--input',p).returncode==0
    def test_timeline_gap_fails(self):
        with self.temp() as td:
            p=dump(Path(td)/'t.json',{'fps':24,'durationFrames':48,'segments':[{'id':'a','startFrame':0,'endFrame':20},{'id':'b','startFrame':24,'endFrame':48}]})
            assert self.run_tool('validate_timeline_contract.py','--input',p).returncode!=0
    def test_asset_pass(self):
        with self.temp() as td:
            root=Path(td); (root/'a.svg').write_text('<svg/>'); h=hashlib.sha256((root/'a.svg').read_bytes()).hexdigest()
            p=dump(root/'m.json',{'assets':[{'id':'a','path':'a.svg','used':True,'licenseStatus':'ORIGINAL','repoIncluded':True,'publicApproved':True,'sha256':h}]})
            assert self.run_tool('validate_asset_manifest.py','--input',p,'--root',root).returncode==0
    def test_asset_unknown_rights_fails(self):
        with self.temp() as td:
            root=Path(td); (root/'a.svg').write_text('<svg/>')
            p=dump(root/'m.json',{'assets':[{'id':'a','path':'a.svg','used':True,'licenseStatus':'UNKNOWN','repoIncluded':True,'publicApproved':True}]})
            assert self.run_tool('validate_asset_manifest.py','--input',p,'--root',root).returncode!=0
    def test_audio_pass(self):
        with self.temp() as td:
            p=dump(Path(td)/'a.json',{'expected':{'durationSeconds':10,'fps':24,'toleranceSeconds':.05,'sampleRate':48000,'channels':2,'codecName':'aac'},'probe':{'format':{'duration':'10.0'},'streams':[{'codec_type':'audio','codec_name':'aac','sample_rate':'48000','channels':2,'duration':'10.0'}]}})
            assert self.run_tool('validate_audio_delivery.py','--input',p).returncode==0
    def test_audio_duration_fails(self):
        with self.temp() as td:
            p=dump(Path(td)/'a.json',{'expected':{'durationSeconds':10,'fps':24,'toleranceSeconds':.05},'probe':{'format':{'duration':'8.0'},'streams':[{'codec_type':'audio','codec_name':'aac','sample_rate':'48000','channels':2,'duration':'8.0'}]}})
            assert self.run_tool('validate_audio_delivery.py','--input',p).returncode!=0
    def text_item(self): return {'id':'t','fontFamily':'BanglaFont','fontFile':'font.woff2','renderedEvidence':'qa/t.png','fontResolved':True,'glyphCoverageChecked':True,'insideSafeArea':True,'overflowX':False,'overflowY':False,'clipped':False,'measuredWidth':50,'maxWidth':100,'measuredHeight':20,'maxHeight':30,'sourceTextSha256':'a'*64,'renderedTextSha256':'a'*64}
    def test_text_pass(self):
        with self.temp() as td:
            p=dump(Path(td)/'t.json',{'textBlocks':[self.text_item()]}); assert self.run_tool('validate_text_layout.py','--input',p).returncode==0
    def test_text_overflow_fails(self):
        with self.temp() as td:
            x=self.text_item(); x['overflowX']=True; p=dump(Path(td)/'t.json',{'textBlocks':[x]}); assert self.run_tool('validate_text_layout.py','--input',p).returncode!=0
    def test_text_source_mismatch_fails(self):
        with self.temp() as td:
            x=self.text_item(); x['renderedTextSha256']='b'*64; p=dump(Path(td)/'t.json',{'textBlocks':[x]}); assert self.run_tool('validate_text_layout.py','--input',p).returncode!=0
    def make_chunks(self,root,second_start=10):
        (root/'a.mp4').write_bytes(b'a'); (root/'b.mp4').write_bytes(b'b')
        return {'fps':24,'totalFrames':20,'chunks':[{'id':'a','startFrame':0,'endFrame':10,'status':'SUCCEEDED','exitCode':0,'outputPath':'a.mp4','durationSeconds':10/24},{'id':'b','startFrame':second_start,'endFrame':20,'status':'SUCCEEDED','exitCode':0,'outputPath':'b.mp4','durationSeconds':(20-second_start)/24}]}
    def test_chunks_pass(self):
        with self.temp() as td:
            root=Path(td); p=dump(root/'c.json',self.make_chunks(root)); assert self.run_tool('validate_render_chunks.py','--input',p,'--root',root).returncode==0
    def test_chunk_gap_fails(self):
        with self.temp() as td:
            root=Path(td); p=dump(root/'c.json',self.make_chunks(root,12)); assert self.run_tool('validate_render_chunks.py','--input',p,'--root',root).returncode!=0
    def test_release_blocker_fails(self):
        with self.temp() as td:
            p=dump(Path(td)/'r.json',{'defects':[{'id':'d','severity':'P1','status':'OPEN'}],'claims':[]}); assert self.run_tool('validate_release_evidence.py','--input',p).returncode!=0
    def test_dependency_lock_pass(self):
        with self.temp() as td:
            root=Path(td); (root/'package.json').write_text(json.dumps({'packageManager':'npm@10.0.0','dependencies':{'react':'18.2.0'}})); (root/'package-lock.json').write_text('{}')
            assert self.run_tool('validate_dependency_lock.py','--root',root).returncode==0
    def test_public_secret_fails(self):
        with self.temp() as td:
            root=Path(td); fake = 'github' + '_pat_' + 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
            (root/'bad.txt').write_text('token = ' + repr(fake))
            assert self.run_tool('validate_public_repo_policy.py','--root',root).returncode!=0
    def test_change_safety_fails(self):
        with self.temp() as td:
            p=dump(Path(td)/'c.json',{'repositoryUrl':'https://github.com/a/b','baseCommit':'abc','preexistingChangesPreserved':False,'dedicatedBranch':False,'diffReviewed':False,'testsPassed':False,'protectedFileChanges':[],'destructiveOperations':[]})
            assert self.run_tool('validate_change_safety.py','--input',p).returncode!=0
    def test_package_manifest_pass(self):
        root=TOOLS.parent
        r=self.run_tool('validate_package.py','--root',root)
        assert r.returncode==0, r.stdout+r.stderr
    def test_nondeterministic_source_fails(self):
        with self.temp() as td:
            root=Path(td); (root/'src').mkdir(); (root/'src'/'Scene.tsx').write_text('const x = Math.random();')
            r=self.run_tool('validate_remotion_source_policy.py','--root',root)
            assert r.returncode!=0
    def test_nested_timeline_overlap_fails(self):
        with self.temp() as td:
            p=dump(Path(td)/'t.json',{'fps':24,'durationFrames':100,'segments':[{'id':'a','startFrame':0,'endFrame':100},{'id':'b','startFrame':10,'endFrame':20},{'id':'c','startFrame':30,'endFrame':40}]})
            assert self.run_tool('validate_timeline_contract.py','--input',p).returncode!=0
    def test_release_with_evidence_passes(self):
        with self.temp() as td:
            root=Path(td); (root/'before.mp4').write_bytes(b'b'); (root/'after.mp4').write_bytes(b'a'); (root/'clip.mp4').write_bytes(b'c')
            obj={'defects':[{'id':'d','severity':'P1','status':'FIXED','rootCause':'verified','regressionTestId':'test-d','beforeEvidence':'before.mp4','afterEvidence':'after.mp4'}],'claims':[{'id':'c','evidenceLevel':'E4','requiredEvidenceLevel':'E4','evidencePath':'clip.mp4'}]}
            p=dump(root/'r.json',obj); assert self.run_tool('validate_release_evidence.py','--input',p,'--root',root).returncode==0
if __name__=='__main__': sys.exit(V6Tests().run_all())

