#!/usr/bin/env python3
"""Compare ffprobe JSON audio metadata with an approved delivery contract."""
import argparse, json, sys
from pathlib import Path

def num(v):
    try: return float(v)
    except (TypeError,ValueError): return None

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); a=ap.parse_args()
    d=json.loads(a.input.read_text(encoding='utf-8')); exp=d.get('expected',{}); probe=d.get('probe',{}); errors=[]
    streams=[s for s in probe.get('streams',[]) if s.get('codec_type')=='audio']
    if not streams: errors.append('no audio stream found')
    else:
        s=streams[0]
        for k,field in [('codecName','codec_name'),('sampleRate','sample_rate'),('channels','channels'),('channelLayout','channel_layout')]:
            want=exp.get(k)
            if want is not None and str(s.get(field))!=str(want): errors.append(f'{k} mismatch: expected {want}, actual {s.get(field)}')
        duration=num(s.get('duration')) or num(probe.get('format',{}).get('duration'))
        expected=num(exp.get('durationSeconds'))
        tol=num(exp.get('toleranceSeconds'))
        if tol is None: tol=1.0/float(exp.get('fps',24)) if num(exp.get('fps')) else 1/24
        if expected is not None and (duration is None or abs(duration-expected)>tol): errors.append(f'duration mismatch: expected {expected}, actual {duration}, tolerance {tol}')
        start=num(s.get('start_time'))
        expected_start=num(exp.get('startTimeSeconds'))
        if expected_start is not None and (start is None or abs(start-expected_start)>tol): errors.append(f'audio start-time mismatch: expected {expected_start}, actual {start}')
    if errors:
        print('FAIL'); [print(' - '+e) for e in errors]; return 1
    print('PASS: ffprobe audio metadata matches approved contract'); return 0
if __name__=='__main__': sys.exit(main())
