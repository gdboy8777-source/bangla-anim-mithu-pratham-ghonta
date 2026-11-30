#!/usr/bin/env python3
"""Validate package manifest hashes, required active files and playbook coverage."""
import argparse, hashlib, json, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve(); errors=[]
    mp=root/'PACKAGE_MANIFEST.json'
    if not mp.is_file(): print('FAIL: PACKAGE_MANIFEST.json missing'); return 1
    m=json.loads(mp.read_text(encoding='utf-8'))
    if m.get('version')!='8.0.0': errors.append(f"manifest version is {m.get('version')}, expected 8.0.0")
    if m.get('active_skill')!='SKILL.md': errors.append('active_skill must be SKILL.md')
    for rel in ['SKILL.md','README.md','V8.0.0_CHANGELOG.md','qa/PRODUCTION_QA_CHECKLIST.md','qa/AGENT_FAILURE_MODE_TAXONOMY.md','qa/V8_REBUILD_BLUEPRINT.md','qa/WAVE2_RENDERED_FILM_FAILURE_CATALOG.md','qa/TWO_WAVE_FORENSIC_PROTOCOL.md','tools/tests/test_validators.py','tools/tests/test_v6_validators.py','tools/tests/test_v7_validators.py','tools/analyze_rendered_video.py','tools/analyze_rendered_audio.py','tools/validate_rendered_audio_analysis.py','tools/generate_forensic_evidence.py','tools/validate_forensic_evidence_manifest.py','schemas/visual-evidence-plan.schema.json','templates/visual-evidence-plan.template.json','schemas/rendered-audio-analysis.schema.json','schemas/rendered-audio-review.schema.json','templates/rendered-audio-review.template.json','schemas/pose-contact.schema.json','schemas/hand-anatomy.schema.json','schemas/prop-anchor.schema.json','schemas/set-inventory.schema.json','schemas/opening-hook.schema.json','schemas/visual-action-proof.schema.json','templates/pose-contact.template.json','templates/hand-anatomy.template.json','templates/prop-anchor.template.json','templates/set-inventory.template.json','templates/opening-hook.template.json','templates/visual-action-proof.template.json','tools/validate_pose_contacts.py','tools/validate_hand_anatomy.py','tools/validate_prop_anchors.py','tools/validate_set_inventory.py','tools/validate_opening_hook.py','tools/validate_visual_action_proof.py','tools/v8_validation_common.py','tools/tests/test_v8_validators.py','.github/workflows/v8-skill-package-qa.yml']:
        if not (root/rel).is_file(): errors.append(f'missing required file: {rel}')
    forbidden = ['V4.1.1_CHANGELOG.md','V4.1_CHANGELOG.md','V4.2.0_CHANGELOG.md','V5.0.0_CHANGELOG.md','V6.0.0_CHANGELOG.md','V7.0.0_CHANGELOG.md','V8_AGENT_FAILURE_TAXONOMY.md','templates/V4.1_IMPLEMENTATION_AUDIT_TEMPLATE.md']
    for rel in forbidden:
        if (root/rel).exists(): errors.append(f'legacy or duplicate file must not be in the active V8 package: {rel}')
    listed={x['path']:x for x in m.get('files',[])}
    for rel,x in listed.items():
        p=root/rel
        if not p.is_file(): errors.append(f'manifest file missing: {rel}'); continue
        b=p.read_bytes()
        if len(b)!=x.get('bytes'): errors.append(f'{rel}: size mismatch')
        if hashlib.sha256(b).hexdigest()!=x.get('sha256'): errors.append(f'{rel}: SHA-256 mismatch')
    actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='PACKAGE_MANIFEST.json' and '__pycache__' not in p.parts and p.suffix!='.pyc'}
    for rel in sorted(actual-set(listed)): errors.append(f'unlisted file: {rel}')
    for rel in sorted(set(listed)-actual): errors.append(f'listed but absent: {rel}')
    names=[p.name for p in (root/'playbooks').glob('*.md')]
    for i in range(8,91):
        prefix=f'{i:02d}-'
        if not any(n.startswith(prefix) for n in names): errors.append(f'missing playbook prefix {prefix}')
    if errors:
        print('FAIL'); [print(' - '+e) for e in errors]; return 1
    print(f"PASS: V{m['version']} package manifest, {len(listed)} file hashes, audio/video forensic tools and playbooks 08–90 verified")
    return 0
if __name__=='__main__': sys.exit(main())
