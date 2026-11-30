#!/usr/bin/env python3
"""Probe and analyze the actual audio stream inside a final video/audio file using ffprobe/FFmpeg."""
import argparse, json, hashlib, re, subprocess, sys
from pathlib import Path

def sha256(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()

def run(cmd):
 return subprocess.run(cmd,capture_output=True,text=True,check=False)

def parse_metric(text, pattern):
 m=re.search(pattern,text,re.I|re.M)
 return float(m.group(1)) if m else None

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--input',required=True,type=Path,help='Final muxed MP4/MOV or audio file')
 ap.add_argument('--output',required=True,type=Path)
 ap.add_argument('--silence-db',type=float,default=-55.0)
 ap.add_argument('--silence-min-seconds',type=float,default=.8)
 a=ap.parse_args()
 if not a.input.is_file(): print('ERROR: input not found',file=sys.stderr); return 2
 probe=run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=codec_name,sample_rate,channels,channel_layout,duration,duration_ts,time_base,start_time','-show_entries','format=duration','-of','json',str(a.input)])
 if probe.returncode!=0: print('ERROR: ffprobe failed: '+probe.stderr,file=sys.stderr); return 2
 try:
  pj=json.loads(probe.stdout); streams=pj.get('streams',[])
 except Exception as e: print('ERROR: invalid ffprobe output: '+str(e),file=sys.stderr); return 2
 if not streams: print('ERROR: no audio stream in final output',file=sys.stderr); return 1
 st=streams[0]
 ebur=run(['ffmpeg','-hide_banner','-nostats','-i',str(a.input),'-map','0:a:0','-af','ebur128=peak=true','-f','null','-'])
 if ebur.returncode!=0: print('ERROR: FFmpeg ebur128 failed: '+ebur.stderr[-2000:],file=sys.stderr); return 2
 # FFmpeg's ebur128 summary labels are stable across current FFmpeg builds; keep raw availability explicit.
 integrated=parse_metric(ebur.stderr,r'\bI:\s*(-?\d+(?:\.\d+)?)\s*LUFS')
 lra=parse_metric(ebur.stderr,r'\bLRA:\s*(-?\d+(?:\.\d+)?)\s*LU')
 true_peak=parse_metric(ebur.stderr,r'\bPeak:\s*(-?\d+(?:\.\d+)?)\s*dBFS')
 sil=run(['ffmpeg','-hide_banner','-nostats','-i',str(a.input),'-map','0:a:0','-af',f'silencedetect=noise={a.silence_db}dB:d={a.silence_min_seconds}','-f','null','-'])
 if sil.returncode!=0: print('ERROR: FFmpeg silencedetect failed: '+sil.stderr[-2000:],file=sys.stderr); return 2
 starts=[float(x) for x in re.findall(r'silence_start:\s*(-?\d+(?:\.\d+)?)',sil.stderr)]
 ends=[float(x) for x in re.findall(r'silence_end:\s*(-?\d+(?:\.\d+)?)',sil.stderr)]
 durations=[float(x) for x in re.findall(r'silence_duration:\s*(\d+(?:\.\d+)?)',sil.stderr)]
 silence=[]
 for i,start in enumerate(starts):
  end=ends[i] if i<len(ends) else None
  dur=durations[i] if i<len(durations) else (end-start if end is not None else None)
  silence.append({'startSeconds':start,'endSeconds':end,'durationSeconds':dur})
 fmt=pj.get('format',{})
 audio_duration=float(st.get('duration') or 0)
 if audio_duration<=0 and st.get('duration_ts') and st.get('time_base'):
  try:
   from fractions import Fraction
   audio_duration=float(int(st['duration_ts'])*Fraction(st['time_base']))
  except Exception: audio_duration=0
 if audio_duration<=0: print('ERROR: audio-stream duration unavailable; refusing to substitute whole-container duration',file=sys.stderr); return 2
 container_duration=float(fmt.get('duration') or 0)
 audio_start=float(st.get('start_time') or 0.0)
 report={
  'schemaVersion':'1.0.0','input':{'pathLabel':a.input.name,'containerSha256':sha256(a.input),'durationSeconds':audio_duration,'containerDurationSeconds':container_duration,'avDurationDriftSeconds':(container_duration-audio_duration) if container_duration>0 else None},
  'audioStream':{'codecName':st.get('codec_name'),'sampleRate':int(st['sample_rate']) if st.get('sample_rate') else None,'channels':int(st['channels']) if st.get('channels') else None,'channelLayout':st.get('channel_layout'),'startTime':audio_start},
  'loudness':{'integratedLufs':integrated,'loudnessRangeLu':lra,'truePeakDbfs':true_peak,'ebur128SummaryParsed':integrated is not None and true_peak is not None},
  'silenceDetection':{'thresholdDb':a.silence_db,'minimumDurationSeconds':a.silence_min_seconds,'ranges':silence,'analysisSucceeded':True}
 }
 a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps({'report':str(a.output),'durationSeconds':audio_duration,'containerDurationSeconds':container_duration,'avDurationDriftSeconds':(container_duration-audio_duration) if container_duration>0 else None,'integratedLufs':integrated,'lraLu':lra,'truePeakDbfs':true_peak,'silenceRanges':len(silence)},indent=2))
 if integrated is None or true_peak is None: print('WARNING: loudness summary was not fully parsed; inspect FFmpeg version/output',file=sys.stderr); return 1
 return 0
if __name__=='__main__': raise SystemExit(main())
