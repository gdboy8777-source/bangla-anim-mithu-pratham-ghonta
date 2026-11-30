#!/usr/bin/env python3
"""Synthetic V8 tests for pose topology, hands, anchors, sets, hook and visual actions."""
import json, subprocess, sys, tempfile
from pathlib import Path
TOOLS=Path(__file__).resolve().parents[1]

def dump(p,obj): p.write_text(json.dumps(obj,ensure_ascii=False),encoding='utf-8'); return p
def run(script,*args): return subprocess.run([sys.executable,str(TOOLS/script),*map(str,args)],capture_output=True,text=True)
class Suite:
 def __init__(self): self.ok=0; self.fail=[]
 def check(self,n,f):
  try: f(); self.ok+=1; print('PASS',n)
  except Exception as e: self.fail.append((n,str(e))); print('FAIL',n,e)
 def tmp(self): return tempfile.TemporaryDirectory()
 def evidence(self,root,*names):
  for n in names:
   p=root/n; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(b'evidence')
 def pose(self):
  parts=['torso','pelvis','leftThigh','rightThigh','leftKnee','rightKnee','leftShin','rightShin','leftFoot','rightFoot']
  return {'schemaVersion':'1','coordinateSpace':'world-pixels','poses':[{'id':'p1','characterId':'rasel','poseType':'seated_floor','frameRange':[1,40],'requiredParts':parts,'presentParts':parts,'seams':[{'id':'torso-pelvis','gapPx':0,'maxGapPx':2,'overlapPx':10,'minOverlapPx':8}],'contacts':[{'id':'pelvis-mat','bodyPart':'pelvis','targetType':'mat','targetId':'mat1','gapPx':0,'maxGapPx':2,'contactCue':'compression','weightBearing':True}],'nativeFrameEvidence':'qa/p.png','motionEvidence':'qa/p.mp4','reviewStatus':'REVIEWED_PASS'}]}
 def test_pose_pass(self):
  with self.tmp() as td:
   r=Path(td); self.evidence(r,'qa/p.png','qa/p.mp4'); p=dump(r/'x.json',self.pose()); assert run('validate_pose_contacts.py','--input',p,'--root',r).returncode==0
 def test_floating_pose_fails(self):
  with self.tmp() as td:
   r=Path(td); self.evidence(r,'qa/p.png','qa/p.mp4'); d=self.pose(); d['poses'][0]['presentParts'].remove('rightFoot'); d['poses'][0]['seams'][0]['gapPx']=12; p=dump(r/'x.json',d); assert run('validate_pose_contacts.py','--input',p,'--root',r).returncode!=0
 def hand(self):
  digs=[]
  for name in ['thumb','index','middle','ring','little']:
   digs.append({'id':name,'visibility':'visible','jointCount':3,'nailDefined':True,'contactObjectId':'bundle'})
  return {'schemaVersion':'1','hands':[{'id':'h1','characterId':'ma','side':'right','forearmConnected':True,'forearmWristOverlapPx':5,'palmDefined':True,'digits':digs,'grip':{'objectId':'bundle','graspType':'wrap','thumbOpposition':True,'contactDigitIds':['thumb','index','middle'],'gripResponseVerified':True},'nativeEvidence':'qa/h.png','motionEvidence':'qa/h.mp4','reviewStatus':'REVIEWED_PASS'}]}
 def test_hand_pass(self):
  with self.tmp() as td:
   r=Path(td); self.evidence(r,'qa/h.png','qa/h.mp4'); p=dump(r/'x.json',self.hand()); assert run('validate_hand_anatomy.py','--input',p,'--root',r).returncode==0
 def test_mitten_hand_fails(self):
  with self.tmp() as td:
   r=Path(td); self.evidence(r,'qa/h.png','qa/h.mp4'); d=self.hand(); d['hands'][0]['digits']=d['hands'][0]['digits'][:3]; d['hands'][0]['forearmConnected']=False; p=dump(r/'x.json',d); assert run('validate_hand_anatomy.py','--input',p,'--root',r).returncode!=0
 def anchor(self):
  return {'schemaVersion':'1','anchors':[{'id':'a1','actorId':'ma','propId':'inhaler','anchorType':'mouth','actorAnchor':{'name':'mouth_center','x':10,'y':20,'coordinateSpace':'world'},'propAnchor':{'name':'mouthpiece_tip','x':11,'y':20,'coordinateSpace':'world'},'frameRange':[10,20],'measuredGapPx':1,'maxGapPx':3,'relativeDriftPx':1,'maxRelativeDriftPx':2,'interpenetration':False,'nativeEvidence':'qa/a.png','motionEvidence':'qa/a.mp4','reviewStatus':'REVIEWED_PASS'}]}
 def test_anchor_pass(self):
  with self.tmp() as td:
   r=Path(td); self.evidence(r,'qa/a.png','qa/a.mp4'); p=dump(r/'x.json',self.anchor()); assert run('validate_prop_anchors.py','--input',p,'--root',r).returncode==0
 def test_inhaler_neck_anchor_fails(self):
  with self.tmp() as td:
   r=Path(td); self.evidence(r,'qa/a.png','qa/a.mp4'); d=self.anchor(); d['anchors'][0]['propAnchor']['name']='canister_base'; d['anchors'][0]['measuredGapPx']=8; p=dump(r/'x.json',d); assert run('validate_prop_anchors.py','--input',p,'--root',r).returncode!=0
 def set_data(self):
  return {'schemaVersion':'1','sets':[{'id':'shop','locationId':'mudir','shotScale':'ESTABLISHING','cameraView':'three-quarter','referenceIds':['r1'],'depthLayers':['foreground','midground','background'],'items':[{'id':'counter','category':'furniture','storyRole':'customer-counter','count':1,'exactDuplicateCount':1,'uniqueVariants':1,'storyCritical':True,'recognitionPassed':True,'physicalScaleReviewed':True,'nativeEvidence':'qa/item.png'},{'id':'oil','category':'goods','storyRole':'shelf-stock','count':8,'exactDuplicateCount':2,'uniqueVariants':4,'storyCritical':False,'recognitionPassed':True,'physicalScaleReviewed':True}],'negativeSpaceIntentional':True,'negativeSpaceReason':'Keep customer interaction area clear.','visualHierarchyReviewed':True,'nativeEvidence':'qa/set.png','referenceResearchStatus':'VERIFIED'}]}
 def test_set_pass(self):
  with self.tmp() as td:
   r=Path(td); self.evidence(r,'qa/item.png','qa/set.png'); p=dump(r/'x.json',self.set_data()); assert run('validate_set_inventory.py','--input',p,'--root',r).returncode==0
 def test_duplicate_shelf_fails(self):
  with self.tmp() as td:
   r=Path(td); self.evidence(r,'qa/item.png','qa/set.png'); d=self.set_data(); d['sets'][0]['items'][1]['exactDuplicateCount']=36; d['sets'][0]['items'][1]['uniqueVariants']=1; p=dump(r/'x.json',d); assert run('validate_set_inventory.py','--input',p,'--root',r).returncode!=0
 def hook(self):
  return {'schemaVersion':'1','fps':24,'hookDurationFrames':144,'targetAverageShotSeconds':[3,4.5],'requiredEventIds':['e1','e2'],'reviewEvidence':'qa/hook.mp4','shots':[{'id':'s1','startFrame':0,'endFrame':72,'eventIds':['e1'],'visualAction':'Calendar moves toward the camera.','hookFunction':'mystery','cameraPlan':'push-in','motionMode':'ACTIVE','compositionFingerprint':'calendar','flipXSnapTurn':False,'evidencePath':'qa/1.png'},{'id':'s2','startFrame':72,'endFrame':144,'eventIds':['e2'],'visualAction':'House light turns off as Ma looks back.','hookFunction':'reveal','cameraPlan':'cut-to-wide','motionMode':'ACTIVE','compositionFingerprint':'courtyard','flipXSnapTurn':False,'evidencePath':'qa/2.png'}]}
 def test_hook_pass(self):
  with self.tmp() as td:
   r=Path(td); self.evidence(r,'qa/hook.mp4'); p=dump(r/'x.json',self.hook()); assert run('validate_opening_hook.py','--input',p,'--root',r).returncode==0
 def test_hook_snap_or_gap_fails(self):
  with self.tmp() as td:
   r=Path(td); self.evidence(r,'qa/hook.mp4'); d=self.hook(); d['shots'][0]['flipXSnapTurn']=True; d['shots'][1]['startFrame']=80; p=dump(r/'x.json',d); assert run('validate_opening_hook.py','--input',p,'--root',r).returncode!=0
 def action(self):
  return {'schemaVersion':'1','events':[{'id':'pillar','sourceLineIds':['L042'],'priority':'MUST_SHOW','actor':'ma','verb':'grips','target':'pillar','visibleResult':'Fingers close and body weight leans onto pillar.','shotIds':['S04_02'],'requiresMotion':True,'renderedActionVerified':True,'frameEvidence':['qa/pre.png','qa/contact.png'],'motionEvidence':'qa/action.mp4','reviewer':'independent','reviewStatus':'PASS'}]}
 def test_action_pass(self):
  with self.tmp() as td:
   r=Path(td); self.evidence(r,'qa/pre.png','qa/contact.png','qa/action.mp4'); p=dump(r/'x.json',self.action()); assert run('validate_visual_action_proof.py','--input',p,'--root',r).returncode==0
 def test_mentioned_only_event_fails(self):
  with self.tmp() as td:
   r=Path(td); self.evidence(r,'qa/pre.png'); d=self.action(); d['events'][0]['renderedActionVerified']=False; d['events'][0]['motionEvidence']=''; d['events'][0]['reviewStatus']='NOT_REVIEWED'; p=dump(r/'x.json',d); assert run('validate_visual_action_proof.py','--input',p,'--root',r).returncode!=0
 def main(self):
  tests=[('pose contact pass',self.test_pose_pass),('floating/disconnected pose rejected',self.test_floating_pose_fails),('hand anatomy pass',self.test_hand_pass),('mitten/disconnected hand rejected',self.test_mitten_hand_fails),('prop anchor pass',self.test_anchor_pass),('inhaler misalignment rejected',self.test_inhaler_neck_anchor_fails),('set inventory pass',self.test_set_pass),('duplicate shelf stock rejected',self.test_duplicate_shelf_fails),('opening hook pass',self.test_hook_pass),('snap turn/timeline gap rejected',self.test_hook_snap_or_gap_fails),('visual action proof pass',self.test_action_pass),('mere prop/mention without action rejected',self.test_mentioned_only_event_fails)]
  for n,f in tests:self.check(n,f)
  print(f'V8 RESULT: {self.ok}/{len(tests)} passed')
  if self.fail:
   for n,e in self.fail:print('FAILED:',n,e)
   return 1
  return 0
 def check(self,n,f):
  try:f(); self.ok+=1; print('PASS',n)
  except Exception as e:self.fail.append((n,str(e))); print('FAIL',n,e)
if __name__=='__main__': raise SystemExit(Suite().main())
