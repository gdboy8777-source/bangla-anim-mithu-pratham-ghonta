#!/usr/bin/env python3
import json, subprocess, sys, tempfile, unittest
from pathlib import Path
TOOLS=Path(__file__).resolve().parents[1]

def write_json(path,obj): path.write_text(json.dumps(obj),encoding='utf-8'); return path
class ValidatorTests(unittest.TestCase):
    def run_tool(self,script,*args): return subprocess.run([sys.executable,str(TOOLS/script),*map(str,args)],capture_output=True,text=True)
    def test_lipsync_full_coverage_passes(self):
        with tempfile.TemporaryDirectory() as td:
            t=Path(td); timeline=write_json(t/'timeline.json',{'fps':24,'durationFrames':100,'dialogueSpans':[{'id':'D1','speakerId':'ma','startFrame':10,'endFrame':20,'requiresLipSync':True,'voicedIntervals':[{'startFrame':10,'endFrame':20}]}]})
            lipsync=write_json(t/'lipsync.json',{'fps':24,'durationFrames':100,'audioDurationSeconds':100/24,'cues':[{'id':'c1','speakerId':'ma','startFrame':10,'endFrame':20,'shape':'OPEN'}],'chunks':[{'id':'c0','startFrame':0,'endFrame':50,'containsSpeech':True,'status':'SUCCEEDED','cueCount':1},{'id':'c1','startFrame':50,'endFrame':100,'containsSpeech':False,'status':'SUCCEEDED','cueCount':0}]})
            self.assertEqual(self.run_tool('validate_lipsync_coverage.py','--timeline',timeline,'--lipsync',lipsync).returncode,0)
    def test_lipsync_truncated_second_half_fails(self):
        with tempfile.TemporaryDirectory() as td:
            t=Path(td); timeline=write_json(t/'timeline.json',{'fps':24,'durationFrames':100,'dialogueSpans':[{'id':'D2','speakerId':'rasel','startFrame':70,'endFrame':90,'requiresLipSync':True}]})
            lipsync=write_json(t/'lipsync.json',{'fps':24,'durationFrames':100,'audioDurationSeconds':100/24,'cues':[],'chunks':[{'id':'late','startFrame':50,'endFrame':100,'containsSpeech':True,'status':'SUCCEEDED','cueCount':0}]})
            self.assertNotEqual(self.run_tool('validate_lipsync_coverage.py','--timeline',timeline,'--lipsync',lipsync).returncode,0)
    def test_unmapped_must_show_event_fails(self):
        with tempfile.TemporaryDirectory() as td:
            p=write_json(Path(td)/'matrix.json',{'utterances':[{'id':'U1','requiredEvents':[{'id':'EV1','priority':'MUST_SHOW','action':'hand over note','shotIds':[]}]}],'shots':[]})
            self.assertNotEqual(self.run_tool('validate_narration_visual_matrix.py','--input',p).returncode,0)
    def test_one_frame_shot_fails(self):
        with tempfile.TemporaryDirectory() as td:
            p=write_json(Path(td)/'shots.json',{'fps':24,'shots':[{'id':'A','startFrame':0,'endFrame':1,'locationId':'yard'}]})
            self.assertNotEqual(self.run_tool('validate_timeline_strobe.py','--input',p).returncode,0)
    def test_missing_location_or_fact_ref_fails(self):
        with tempfile.TemporaryDirectory() as td:
            p=write_json(Path(td)/'continuity.json',{'facts':[{'factId':'F1','required':True,'shotIds':['S2']}],'shots':[{'shotId':'S1','locationId':'','factIds':['F9']}]})
            self.assertNotEqual(self.run_tool('validate_continuity_ledger.py','--input',p).returncode,0)
    def test_identity_variant_drift_fails(self):
        with tempfile.TemporaryDirectory() as td:
            p=write_json(Path(td)/'identity.json',{'characters':[{'characterId':'nati','modelSheetId':'child-model','canonicalFeatureSetId':'child-face','requiredViews':['FRONT','PROFILE'],'availableViews':['FRONT'],'wardrobeStates':[{'stateId':'STRIPED'}],'variants':[{'variantId':'portrait','rigComponent':'PortraitCloseUp','modelSheetId':'adult-model','canonicalFeatureSetId':'adult-face','wardrobeStateId':'BLUE'}]}]})
            self.assertNotEqual(self.run_tool('validate_identity_ledger.py','--input',p).returncode,0)
    def test_visible_speaker_without_rig_binding_fails(self):
        with tempfile.TemporaryDirectory() as td:
            p=write_json(Path(td)/'binding.json',{'dialogueSpans':[{'id':'D1','speakerId':'ma','startFrame':10,'endFrame':20,'requiresLipSync':True,'visibleShotIds':['S1']}],'shots':[{'id':'S1','startFrame':0,'endFrame':30,'visibleSpeakers':['ma'],'rigBindings':[]}]})
            self.assertNotEqual(self.run_tool('validate_speaker_rig_bindings.py','--input',p).returncode,0)
    def test_zoom_one_pan_clamped_fails(self):
        with tempfile.TemporaryDirectory() as td:
            p=write_json(Path(td)/'camera.json',{'zoomTests':[{'zoom':1.0,'overscanEnabled':True,'requestedPanX':20,'requestedPanY':0,'actualPanX':0,'actualPanY':0,'blankEdgePixels':0}],'parallaxTests':[{'layer':'foreground','actualDisplacement':0},{'layer':'midground','actualDisplacement':0},{'layer':'background','actualDisplacement':0}]})
            self.assertNotEqual(self.run_tool('validate_camera_motion.py','--input',p).returncode,0)
    def test_duplicate_svg_literal_ids_detected(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); (root/'a.tsx').write_text('<clipPath id="mouthClip"/>',encoding='utf-8'); (root/'b.tsx').write_text('<mask id="mouthClip"/>',encoding='utf-8')
            self.assertNotEqual(self.run_tool('scan_svg_ids.py','--root',root,'--strict').returncode,0)
if __name__=='__main__': unittest.main(verbosity=2)
