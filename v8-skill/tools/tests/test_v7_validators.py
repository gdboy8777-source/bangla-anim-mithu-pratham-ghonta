#!/usr/bin/env python3
"""Synthetic V7 tests. Install tools/requirements-video-audit.txt before running."""
import json, subprocess, sys, tempfile, wave, math, struct, shutil
from pathlib import Path
TOOLS=Path(__file__).resolve().parents[1]

def dump(p,obj): p.write_text(json.dumps(obj,ensure_ascii=False),encoding='utf-8'); return p

def run(script,*args): return subprocess.run([sys.executable,str(TOOLS/script),*map(str,args)],capture_output=True,text=True)

class V7Tests:
 def __init__(self): self.failed=[]; self.passed=0
 def check(self,name,fn):
  try: fn(); self.passed+=1; print('PASS',name)
  except Exception as e: self.failed.append((name,str(e))); print('FAIL',name,e)
 def tmp(self): return tempfile.TemporaryDirectory()
 def test_sound_pass(self):
  with self.tmp() as td:
   root=Path(td); (root/'bolt.wav').write_bytes(b'fake-fixture'); (root/'qa').mkdir(); (root/'qa/audio.md').write_text('listened')
   d={'fps':24,'durationFrames':100,'requiredEvents':[{'id':'bolt_event','startFrame':10,'endFrame':20,'mustHear':True,'cueIds':['bolt'],'audibleReviewPassed':True,'audibleReviewEvidence':'qa/audio.md'}], 'cues':[{'id':'bolt','kind':'FOLEY','startFrame':10,'endFrame':20,'assetPath':'bolt.wav','status':'APPROVED'}], 'scorePlan':{'planned':False,'intentionalNoScoreReason':'This test fixture intentionally has no score','reviewEvidence':'qa/audio.md'}, 'mix':{'truePeakDbtp':-2,'maxTruePeakDbtp':-1,'listeningReview':True,'reviewEvidence':'qa/audio.md'}}
   p=dump(root/'s.json',d); assert run('validate_soundscape_coverage.py','--input',p,'--root',root).returncode==0
 def test_missing_foley_fails(self):
  with self.tmp() as td:
   root=Path(td); d={'fps':24,'durationFrames':100,'requiredEvents':[{'id':'footstep','startFrame':10,'endFrame':20,'mustHear':True,'cueIds':[]}], 'cues':[], 'scorePlan':{'planned':False,'intentionalNoScoreReason':'fixture','reviewEvidence':'missing.md'}, 'mix':{}}
   p=dump(root/'s.json',d); assert run('validate_soundscape_coverage.py','--input',p,'--root',root).returncode!=0
 def base_shots(self): return {'nearStillThreshold':.55,'shots':[{'id':'a','startFrame':0,'endFrame':100,'scale':'TWO_SHOT','dialogue':True,'motionMode':'ACTIVE','motionRequired':True,'visualBeatIds':['b1','b2'],'measuredMedianDiff':1.2,'motionEvidencePath':'qa/a.mp4'},{'id':'b','startFrame':100,'endFrame':220,'scale':'MS_TWO_SHOT','dialogue':True,'motionMode':'ACTIVE','motionRequired':True,'visualBeatIds':['b3','b4'],'measuredMedianDiff':1.1,'motionEvidencePath':'qa/b.mp4'}]}
 def test_shot_rhythm_pass(self):
  with self.tmp() as td:
   root=Path(td); (root/'qa').mkdir(); (root/'qa/a.mp4').write_bytes(b'a'); (root/'qa/b.mp4').write_bytes(b'b'); p=dump(root/'s.json',self.base_shots()); assert run('validate_shot_rhythm.py','--input',p,'--root',root).returncode==0
 def test_short_cut_fails(self):
  with self.tmp() as td:
   root=Path(td); d=self.base_shots(); d['shots'][0]['endFrame']=20; d['shots'][0]['intentionalShortCutReason']=''; p=dump(root/'s.json',d); assert run('validate_shot_rhythm.py','--input',p,'--root',root).returncode!=0
 def test_long_hold_needs_reason(self):
  with self.tmp() as td:
   root=Path(td); d={'shots':[{'id':'long','startFrame':0,'endFrame':600,'scale':'WIDE','dialogue':False,'motionMode':'INTENTIONAL_STILLNESS','visualBeatIds':[]}]}; p=dump(root/'s.json',d); assert run('validate_shot_rhythm.py','--input',p,'--root',root).returncode!=0
 def ui_block(self): return {'id':'b','mode':'BUBBLE','x':100,'y':40,'width':400,'height':120,'textMeasuredWithFinalFont':True,'visibleSpeakerId':'rasel','tailTip':{'x':200,'y':160},'speakerMouth':{'x':210,'y':170},'tailRecomputedAfterPlacement':True,'maxTailDistance':100,'native1080pEvidence':'qa/b.png'}
 def test_ui_pass(self):
  with self.tmp() as td:
   root=Path(td); (root/'qa').mkdir(); (root/'qa/b.png').write_bytes(b'x'); p=dump(root/'u.json',{'frameWidth':1920,'frameHeight':1080,'safeMargin':28,'blocks':[self.ui_block()]}); assert run('validate_dialogue_ui_geometry.py','--input',p,'--root',root).returncode==0
 def test_ui_clipping_fails(self):
  with self.tmp() as td:
   root=Path(td); (root/'qa').mkdir(); (root/'qa/b.png').write_bytes(b'x'); b=self.ui_block(); b['y']=0; p=dump(root/'u.json',{'frameWidth':1920,'frameHeight':1080,'safeMargin':28,'blocks':[b]}); assert run('validate_dialogue_ui_geometry.py','--input',p,'--root',root).returncode!=0
 def prop(self): return {'id':'fish','storyCritical':True,'renderedRatio':.45,'expectedRatioMin':.25,'expectedRatioMax':.60,'recognitionTestPassed':True,'native1080pReadable':True,'materialReviewPassed':True,'nativeEvidencePath':'qa/fish.png','scaleEvidencePath':'qa/scale.png','handInteractionRequired':True,'contactGeometryPassed':True}
 def test_prop_scale_pass(self):
  with self.tmp() as td:
   root=Path(td); (root/'qa').mkdir(); (root/'qa/fish.png').write_bytes(b'x'); (root/'qa/scale.png').write_bytes(b'x'); p=dump(root/'p.json',{'props':[self.prop()]}); assert run('validate_prop_scale.py','--input',p,'--root',root).returncode==0
 def test_monster_prop_fails(self):
  with self.tmp() as td:
   root=Path(td); (root/'qa').mkdir(); (root/'qa/fish.png').write_bytes(b'x'); (root/'qa/scale.png').write_bytes(b'x'); x=self.prop(); x['renderedRatio']=2.5; p=dump(root/'p.json',{'props':[x]}); assert run('validate_prop_scale.py','--input',p,'--root',root).returncode!=0
 def expr(self): return {'compatibilityMatrix':{'ANGRY':{'D':['ANGRY_OPEN']},'SAD':{'B':['SAD_OPEN']}},'samples':[{'id':'r','emotion':'ANGRY','viseme':'D','mouthShape':'ANGRY_OPEN','toothless':False,'teethVisible':True,'jawMotionRequired':True,'jawMotionVerified':True,'dialogueVisible':True,'mouthCoverageVerified':True,'nativeScaleEvidence':'qa/r.mp4'},{'id':'m','emotion':'SAD','viseme':'B','mouthShape':'SAD_OPEN','toothless':True,'teethVisible':False,'jawMotionRequired':True,'jawMotionVerified':True,'dialogueVisible':True,'mouthCoverageVerified':True,'nativeScaleEvidence':'qa/m.mp4'}]}
 def test_expression_pass(self):
  with self.tmp() as td:
   root=Path(td); (root/'qa').mkdir(); (root/'qa/r.mp4').write_bytes(b'r'); (root/'qa/m.mp4').write_bytes(b'm'); p=dump(root/'e.json',self.expr()); assert run('validate_expression_visemes.py','--input',p,'--root',root).returncode==0
 def test_angry_smile_fails(self):
  with self.tmp() as td:
   d=self.expr(); d['samples'][0]['mouthShape']='SMILE'; root=Path(td); p=dump(root/'e.json',d); assert run('validate_expression_visemes.py','--input',p,'--root',root).returncode!=0
 def test_toothless_teeth_fails(self):
  with self.tmp() as td:
   d=self.expr(); d['samples'][1]['teethVisible']=True; root=Path(td); p=dump(root/'e.json',d); assert run('validate_expression_visemes.py','--input',p,'--root',root).returncode!=0
 def proof(self,root):
  cats=['all_shot_contact_sheets','pixel_anomaly_sheets','viseme_motion_samples','character_identity_sheets','story_critical_prop_sheets','dialogue_ui_sheets','must_show_event_reel','soundscape_review','opening_climax_ending_clips','chunk_seam_clips']; ev=[]
  for i,c in enumerate(cats):
   p=root/f'{i}.evidence'; p.write_text('fixture'); ev.append({'category':c,'path':p.name,'reviewStatus':'REVIEWED'})
  return {'sourceCommit':'abc','sourceVideoSha256':'a'*64,'renderRunId':'123','evidence':ev,'independentReviewer':'critic','implementationAgentApprovedAlone':False,'defectClosures':[]}
 def test_proof_pack_pass(self):
  with self.tmp() as td:
   root=Path(td); p=dump(root/'v.json',self.proof(root)); assert run('validate_visual_proof_pack.py','--input',p,'--root',root).returncode==0
 def test_proof_pack_missing_category_fails(self):
  with self.tmp() as td:
   root=Path(td); d=self.proof(root); d['evidence'].pop(); p=dump(root/'v.json',d); assert run('validate_visual_proof_pack.py','--input',p,'--root',root).returncode!=0
 def test_pixel_review_fails_unapproved_exposure(self):
  with self.tmp() as td:
   root=Path(td); report={'video':{'sha256':'a'*64},'scan':{'decodeComplete':True,'decodeErrors':[]},'shortSegments':[],'exposureJumps':[{'frame':50,'absoluteDelta':80,'delta':80}],'shotMetrics':[]}; review={'reviewer':'x','reviewedAt':'today','sourceVideoSha256':'a'*64}; rp=dump(root/'r.json',report); vp=dump(root/'v.json',review); assert run('validate_rendered_film_analysis.py','--analysis',rp,'--review',vp,'--root',root).returncode!=0
 def test_pixel_review_pass_with_approved_exposure(self):
  with self.tmp() as td:
   root=Path(td); report={'video':{'sha256':'a'*64},'scan':{'decodeComplete':True,'decodeErrors':[]},'shortSegments':[],'exposureJumps':[{'frame':50,'absoluteDelta':80,'delta':80}],'shotMetrics':[]}; review={'reviewer':'x','reviewedAt':'today','sourceVideoSha256':'a'*64,'approvedExposureJumps':[{'frame':50,'reason':'motivated lightning transition','evidencePath':'qa/frame.png'}]}; (root/'qa').mkdir(); (root/'qa/frame.png').write_bytes(b'frame'); rp=dump(root/'r.json',report); vp=dump(root/'v.json',review); assert run('validate_rendered_film_analysis.py','--analysis',rp,'--review',vp,'--root',root).returncode==0
 def test_video_analyzer_synthetic_mp4(self):
  import cv2, numpy as np
  with self.tmp() as td:
   root=Path(td); v=root/'synthetic.mp4'; out=root/'out'; writer=cv2.VideoWriter(str(v),cv2.VideoWriter_fourcc(*'mp4v'),24,(320,180))
   if not writer.isOpened(): raise RuntimeError('MP4 test writer unavailable')
   for i in range(60):
    value=20 if i<24 or i>=30 else 235
    writer.write(np.full((180,320,3),value,dtype=np.uint8))
   writer.release(); p=run('analyze_rendered_video.py','--video',v,'--output-dir',out)
   assert p.returncode==0,p.stderr+p.stdout
   report=json.loads((out/'rendered-film-analysis.json').read_text()); assert report['video']['decodedFrameCount']==60; assert len(report['cutCandidates'])>=2; assert any(x['frameCount']==6 for x in report['flashSegments']); assert len(report['contactSheets'])>=1; assert len(report['nativeFrames'])>=1; assert (out/report['nativeFrames'][0]).is_file()

 def test_pixel_review_fails_unapproved_flash(self):
  with self.tmp() as td:
   root=Path(td); report={'video':{'sha256':'a'*64},'scan':{'decodeComplete':True,'decodeErrors':[]},'shortSegments':[],'flashSegments':[{'startFrame':10,'endFrame':16,'frameCount':6}],'exposureJumps':[],'shotMetrics':[]}; review={'reviewer':'x','reviewedAt':'today','sourceVideoSha256':'a'*64}; rp=dump(root/'r.json',report); vp=dump(root/'v.json',review); assert run('validate_rendered_film_analysis.py','--analysis',rp,'--review',vp,'--root',root).returncode!=0
 def test_required_motion_near_static_fails(self):
  with self.tmp() as td:
   root=Path(td); report={'video':{'sha256':'a'*64},'scan':{'decodeComplete':True,'decodeErrors':[]},'shortSegments':[],'flashSegments':[],'exposureJumps':[],'withinShotExposureAlerts':[],'shotMetrics':[{'shotId':'S1','medianDiff':.1}]}; review={'reviewer':'x','reviewedAt':'today','sourceVideoSha256':'a'*64,'motionContracts':[{'shotId':'S1','motionRequired':True}]}; rp=dump(root/'r.json',report); vp=dump(root/'v.json',review); assert run('validate_rendered_film_analysis.py','--analysis',rp,'--review',vp,'--root',root).returncode!=0
 def test_schema_templates_pass(self):
  root=TOOLS.parent; r=run('validate_schema_templates.py','--root',root); assert r.returncode==0,r.stdout+r.stderr

 def make_audio(self,root):
  audio=root/'tone_silence_tone.wav'; sr=48000
  with wave.open(str(audio),'wb') as w:
   w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
   frames=[]
   for i in range(sr*2):
    t=i/sr
    sample=0 if 0.5<=t<1.5 else int(6000*math.sin(2*math.pi*440*t))
    frames.append(struct.pack('<h',sample))
   w.writeframes(b''.join(frames))
  analysis=root/'audio-analysis.json'
  proc=run('analyze_rendered_audio.py','--input',audio,'--output',analysis)
  assert proc.returncode==0,proc.stdout+proc.stderr
  report=json.loads(analysis.read_text(encoding='utf-8'))
  assert report['audioStream']['sampleRate']==48000
  assert len(report['silenceDetection']['ranges'])==1
  return audio,analysis,report
 def audio_review(self,root,report,overlap=False,approve_silence=True):
  (root/'qa').mkdir(exist_ok=True); (root/'qa/listening.md').write_text('Synthetic fixture listened; not a real programme mix.')
  (root/'qa/silence.md').write_text('Synthetic fixture: middle interval is intentionally silent.')
  review={'reviewer':'synthetic-test','reviewedAt':'2026-11-29T12:00:00Z','containerSha256':report['input']['containerSha256'],'fps':24,'expected':{'durationSeconds':2.0,'durationToleranceSeconds':0.02,'maxAvDurationDriftSeconds':0.05,'maxStartOffsetSeconds':0.05,'sampleRate':48000,'channels':1,'codecName':'pcm_s16le','maxTruePeakDbfs':-1.0},'intentionalSilenceRanges':([{'startSeconds':0.49,'endSeconds':1.51,'reason':'Synthetic silent middle section','evidencePath':'qa/silence.md'}] if approve_silence else []),'mustHearEvents':[{'id':'tone-event','startFrame':12 if overlap else 0,'endFrame':24 if overlap else 10}],'actualListeningReview':True,'listeningEvidencePath':'qa/listening.md'}
  return dump(root/'audio-review.json',review)
 def test_audio_analyzer_detects_silence(self):
  with self.tmp() as td:
   root=Path(td); audio,analysis,report=self.make_audio(root)
   assert report['input']['durationSeconds']==2.0
   assert report['loudness']['ebur128SummaryParsed'] is True
   assert report['silenceDetection']['ranges'][0]['durationSeconds']>=0.95
 def test_audio_review_passes_with_evidenced_intentional_silence(self):
  with self.tmp() as td:
   root=Path(td); _,analysis,report=self.make_audio(root); review=self.audio_review(root,report); p=run('validate_rendered_audio_analysis.py','--analysis',analysis,'--review',review,'--root',root)
   assert p.returncode==0,p.stdout+p.stderr
 def test_audio_review_fails_unapproved_silence(self):
  with self.tmp() as td:
   root=Path(td); _,analysis,report=self.make_audio(root); review=self.audio_review(root,report,approve_silence=False); p=run('validate_rendered_audio_analysis.py','--analysis',analysis,'--review',review,'--root',root)
   assert p.returncode!=0,p.stdout+p.stderr
 def test_audio_must_hear_event_cannot_overlap_silence(self):
  with self.tmp() as td:
   root=Path(td); _,analysis,report=self.make_audio(root); review=self.audio_review(root,report,overlap=True); p=run('validate_rendered_audio_analysis.py','--analysis',analysis,'--review',review,'--root',root)
   assert p.returncode!=0,p.stdout+p.stderr


 def test_forensic_evidence_generator_creates_native_crops_and_motion_clip(self):
  import cv2, numpy as np
  with self.tmp() as td:
   root=Path(td); video=root/'evidence.mp4'; out=root/'evidence'; writer=cv2.VideoWriter(str(video),cv2.VideoWriter_fourcc(*'mp4v'),24,(320,180))
   if not writer.isOpened(): raise RuntimeError('MP4 test writer unavailable')
   for i in range(60):
    frame=np.zeros((180,320,3),dtype=np.uint8); cv2.rectangle(frame,(40+i,40),(100+i,100),(20,180,240),-1); writer.write(frame)
   writer.release()
   plan={'requiredCategories':['viseme_motion_samples','character_identity_sheets'],'items':[{'id':'angry-mouth-d','category':'viseme_motion_samples','startFrame':10,'endFrame':22,'roi':{'coordinateSpace':'pixels','x':30,'y':25,'width':100,'height':100},'motionClip':True},{'id':'child-identity','category':'character_identity_sheets','frames':[30],'roi':{'coordinateSpace':'normalized','x':0.1,'y':0.1,'width':0.5,'height':0.7}}]}
   pp=dump(root/'plan.json',plan); proc=run('generate_forensic_evidence.py','--video',video,'--plan',pp,'--output-dir',out)
   assert proc.returncode==0,proc.stdout+proc.stderr
   manifest=json.loads((out/'forensic-evidence-manifest.json').read_text()); assert len(manifest['items'])==2; assert len(manifest['categorySheets'])==2
   item=manifest['items'][0]; crop=out/item['frames'][0]['cropPath']; clip=out/item['motionClip']['path']
   assert crop.is_file() and item['frames'][0]['cropWidth']==100 and item['frames'][0]['cropHeight']==100
   assert clip.is_file() and clip.stat().st_size>0
   check=run('validate_forensic_evidence_manifest.py','--input',out/'forensic-evidence-manifest.json','--video',video)
   assert check.returncode==0,check.stdout+check.stderr
   # Corrupting the proof file must be detected rather than silently accepted.
   crop.write_bytes(b'corrupted')
   check=run('validate_forensic_evidence_manifest.py','--input',out/'forensic-evidence-manifest.json','--video',video)
   assert check.returncode!=0 and 'hash mismatch' in check.stdout
 def test_forensic_evidence_generator_rejects_out_of_bounds_roi(self):
  import cv2, numpy as np
  with self.tmp() as td:
   root=Path(td); video=root/'evidence.mp4'; writer=cv2.VideoWriter(str(video),cv2.VideoWriter_fourcc(*'mp4v'),24,(320,180))
   if not writer.isOpened(): raise RuntimeError('MP4 test writer unavailable')
   for _ in range(10): writer.write(np.zeros((180,320,3),dtype=np.uint8))
   writer.release(); plan=dump(root/'plan.json',{'requiredCategories':['test'],'items':[{'id':'bad-roi','category':'test','frames':[2],'roi':{'coordinateSpace':'pixels','x':310,'y':10,'width':50,'height':40}}]})
   proc=run('generate_forensic_evidence.py','--video',video,'--plan',plan,'--output-dir',root/'out')
   assert proc.returncode!=0 and 'ROI' in proc.stderr


 def test_audio_review_fails_av_duration_drift(self):
  with self.tmp() as td:
   root=Path(td); _,analysis,report=self.make_audio(root); report['input']['avDurationDriftSeconds']=0.2; dump(analysis,report); review=self.audio_review(root,report); p=run('validate_rendered_audio_analysis.py','--analysis',analysis,'--review',review,'--root',root)
   assert p.returncode!=0 and 'duration drift' in p.stdout

 def run_all(self):
  tests=[x for x in dir(self) if x.startswith('test_')]
  for name in tests: self.check(name,getattr(self,name))
  print(f'\n{self.passed}/{self.passed+len(self.failed)} synthetic V7 tests passed')
  for x in self.failed: print('FAILED:',x)
  return 1 if self.failed else 0
if __name__=='__main__': raise SystemExit(V7Tests().run_all())
