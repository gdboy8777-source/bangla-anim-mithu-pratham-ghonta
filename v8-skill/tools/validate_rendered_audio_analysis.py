#!/usr/bin/env python3
"""Validate actual MP4 audio metrics against duration, event and intentional-silence review."""
import argparse,json,sys
from pathlib import Path

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--analysis',required=True,type=Path); ap.add_argument('--review',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve()
 try:r=json.loads(a.analysis.read_text(encoding='utf-8')); v=json.loads(a.review.read_text(encoding='utf-8'))
 except Exception as e: print('FAIL: cannot read input:',e); return 2
 errors=[]; audio=r.get('audioStream',{}); loud=r.get('loudness',{}); sil=r.get('silenceDetection',{})
 if not v.get('reviewer') or not v.get('reviewedAt'): errors.append('reviewer/reviewedAt required')
 if v.get('containerSha256')!=r.get('input',{}).get('containerSha256'): errors.append('review containerSha256 does not match analyzed media')
 if not audio.get('codecName') or not audio.get('sampleRate') or not audio.get('channels'): errors.append('audio codec/sampleRate/channels metadata incomplete')
 if sil.get('analysisSucceeded') is not True: errors.append('silence-detection analysis did not complete')
 if loud.get('ebur128SummaryParsed') is not True: errors.append('EBU R128 loudness/true-peak analysis incomplete')
 if loud.get('integratedLufs') is None or loud.get('truePeakDbfs') is None: errors.append('loudness/true-peak values are missing')
 if not isinstance(r.get('input',{}).get('containerSha256'),str) or len(r.get('input',{}).get('containerSha256',''))!=64: errors.append('analyzed media SHA-256 missing or malformed')
 expected=v.get('expected',{})
 dur=float(r.get('input',{}).get('durationSeconds',0)); expdur=expected.get('durationSeconds'); tol=float(expected.get('durationToleranceSeconds',.05))
 if expdur is None: errors.append('expected.durationSeconds required')
 elif abs(dur-float(expdur))>tol: errors.append(f'audio duration mismatch: {dur} vs {expdur}')
 if expected.get('sampleRate') and int(audio.get('sampleRate',0))!=int(expected['sampleRate']): errors.append('audio sample-rate mismatch')
 if expected.get('channels') and int(audio.get('channels',0))!=int(expected['channels']): errors.append('audio channel-count mismatch')
 if expected.get('codecName') and audio.get('codecName')!=expected['codecName']: errors.append('audio codec mismatch')
 max_av_drift=expected.get('maxAvDurationDriftSeconds')
 av_drift=r.get('input',{}).get('avDurationDriftSeconds')
 if max_av_drift is not None and av_drift is not None and abs(float(av_drift))>float(max_av_drift): errors.append('audio/video container duration drift exceeds configured maximum')
 max_start=expected.get('maxStartOffsetSeconds')
 if max_start is not None and abs(float(audio.get('startTime',0)))>float(max_start): errors.append('audio stream start offset exceeds configured maximum')
 if expected.get('channelLayout') and audio.get('channelLayout')!=expected['channelLayout']: errors.append('audio channel-layout mismatch')
 max_peak=expected.get('maxTruePeakDbfs')
 if max_peak is not None and loud.get('truePeakDbfs') is not None and float(loud['truePeakDbfs'])>float(max_peak): errors.append('true peak exceeds configured maximum')
 min_lufs=expected.get('minIntegratedLufs'); max_lufs=expected.get('maxIntegratedLufs'); val=loud.get('integratedLufs')
 if val is not None and min_lufs is not None and float(val)<float(min_lufs): errors.append('integrated loudness below configured range')
 if val is not None and max_lufs is not None and float(val)>float(max_lufs): errors.append('integrated loudness above configured range')
 if expected.get('maxLoudnessRangeLu') is not None and loud.get('loudnessRangeLu') is not None and float(loud['loudnessRangeLu'])>float(expected['maxLoudnessRangeLu']): errors.append('loudness range exceeds configured maximum')
 allowed=v.get('intentionalSilenceRanges',[])
 def allowed_for(s):
  for x in allowed:
   if float(x.get('startSeconds',-1))<=float(s.get('startSeconds',0)) and float(x.get('endSeconds',-1))>=float(s.get('endSeconds') or s.get('startSeconds',0)) and x.get('reason') and x.get('evidencePath') and (root/x.get('evidencePath')).is_file(): return True
  return False
 for s in sil.get('ranges',[]):
  if s.get('endSeconds') is None: errors.append('silence range runs to end-of-file; review required')
  elif not allowed_for(s): errors.append(f"unapproved detected silence {s.get('startSeconds')}..{s.get('endSeconds')}s")
 fps=float(v.get('fps',24))
 for e in v.get('mustHearEvents',[]):
  st=float(e.get('startFrame',0))/fps; en=float(e.get('endFrame',0))/fps
  for s in sil.get('ranges',[]):
   ss=float(s.get('startSeconds',0)); se=float(s.get('endSeconds') or ss)
   if min(en,se)>max(st,ss): errors.append(f"mustHear event overlaps detected silence: {e.get('id')}")
 if not v.get('actualListeningReview'): errors.append('actual listening review must be recorded true')
 if not v.get('listeningEvidencePath') or not (root/v['listeningEvidencePath']).is_file(): errors.append('listening review evidence file missing')
 if errors:
  print('FAIL'); [print(' - '+x) for x in errors]; return 1
 print('PASS: rendered audio metrics, silence dispositions and listening review verified')
 return 0
if __name__=='__main__': raise SystemExit(main())
