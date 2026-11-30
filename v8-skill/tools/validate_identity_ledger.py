#!/usr/bin/env python3
"""Validate canonical model-sheet, age variant, view and wardrobe references."""
import argparse, json, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--input',required=True); args=ap.parse_args()
    d=json.loads(Path(args.input).read_text(encoding='utf-8')); errors=[]; warnings=[]; char_ids=set(); variant_ids=set()
    for c in d.get('characters',[]):
        cid=c.get('characterId','?')
        if cid in char_ids: errors.append(f'{cid}: duplicate characterId')
        char_ids.add(cid)
        model=c.get('modelSheetId'); feature=c.get('canonicalFeatureSetId')
        if not model or not feature: errors.append(f'{cid}: missing canonical modelSheetId/canonicalFeatureSetId')
        required=set(c.get('requiredViews',[])); available=set(c.get('availableViews',[]))
        missing=required-available
        if missing: errors.append(f'{cid}: missing model-sheet views {sorted(missing)}')
        wardrobe={w.get('stateId') for w in c.get('wardrobeStates',[]) if w.get('stateId')}
        if not wardrobe: warnings.append(f'{cid}: no wardrobe states declared')
        for v in c.get('variants',[]):
            vid=v.get('variantId','?')
            if vid in variant_ids: errors.append(f'{vid}: duplicate variantId')
            variant_ids.add(vid)
            if v.get('modelSheetId')!=model: errors.append(f'{cid}/{vid}: variant uses a different modelSheetId')
            if v.get('canonicalFeatureSetId')!=feature: errors.append(f'{cid}/{vid}: variant uses a different canonicalFeatureSetId (identity drift risk)')
            if v.get('wardrobeStateId') not in wardrobe: errors.append(f'{cid}/{vid}: wardrobeStateId does not resolve')
            if not v.get('rigComponent'): errors.append(f'{cid}/{vid}: missing rigComponent')
    report={'status':'FAIL' if errors else ('REVIEW' if warnings else 'PASS'),'characterCount':len(char_ids),'variantCount':len(variant_ids),'errors':errors,'warnings':warnings}
    print(json.dumps(report,ensure_ascii=False,indent=2)); return 1 if errors else 0
if __name__=='__main__': sys.exit(main())
