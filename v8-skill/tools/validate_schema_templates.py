#!/usr/bin/env python3
"""Validate all JSON Schemas and the starter templates that have explicit schemas."""
import argparse,json,sys
from pathlib import Path
try:
 import jsonschema
except ImportError:
 print('ERROR: install jsonschema from tools/requirements-video-audit.txt'); raise SystemExit(2)
MAP={
 'soundscape-coverage.template.json':'soundscape-coverage.schema.json',
 'shot-rhythm.template.json':'shot-rhythm.schema.json',
 'dialogue-ui-geometry.template.json':'dialogue-ui-geometry.schema.json',
 'prop-scale.template.json':'prop-scale.schema.json',
 'expression-viseme-compatibility.template.json':'expression-viseme-compatibility.schema.json',
 'visual-proof-pack.template.json':'visual-proof-pack.schema.json',
 'rendered-film-review.template.json':'rendered-film-review.schema.json',
 'rendered-audio-review.template.json':'rendered-audio-review.schema.json',
 'visual-evidence-plan.template.json':'visual-evidence-plan.schema.json',
 'pose-contact.template.json':'pose-contact.schema.json',
 'hand-anatomy.template.json':'hand-anatomy.schema.json',
 'prop-anchor.template.json':'prop-anchor.schema.json',
 'set-inventory.template.json':'set-inventory.schema.json',
 'opening-hook.template.json':'opening-hook.schema.json',
 'visual-action-proof.template.json':'visual-action-proof.schema.json'
}
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve(); errors=[]; schema_count=0; template_count=0
 for p in (root/'schemas').glob('*.schema.json'):
  try:
   obj=json.loads(p.read_text(encoding='utf-8')); jsonschema.Draft202012Validator.check_schema(obj); schema_count+=1
  except Exception as e: errors.append(f'{p.relative_to(root)}: {e}')
 for name,schema_name in MAP.items():
  tp=root/'templates'/name; sp=root/'schemas'/schema_name
  if not tp.is_file() or not sp.is_file(): errors.append(f'missing template/schema: {name} / {schema_name}'); continue
  try:
   data=json.loads(tp.read_text(encoding='utf-8')); schema=json.loads(sp.read_text(encoding='utf-8'))
   errs=list(jsonschema.Draft202012Validator(schema).iter_errors(data))
   if errs: errors.append(f'{name}: '+ '; '.join(x.message for x in errs))
   else: template_count+=1
  except Exception as e: errors.append(f'{name}: {e}')
 if errors:
  print('FAIL'); [print(' - '+e) for e in errors]; return 1
 print(f'PASS: {schema_count} JSON Schemas structurally valid; {template_count} starter templates match their schemas')
 return 0
if __name__=='__main__': raise SystemExit(main())
