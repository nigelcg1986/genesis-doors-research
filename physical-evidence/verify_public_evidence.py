from pathlib import Path
import hashlib, json

base = Path(__file__).resolve().parent
expected_files = {'Physical-camera-excerpts.png', 'Physical-observation-summary.json', 'README.md', 'verify_public_evidence.py'}
manifest = json.loads((base / 'SHA256SUMS.json').read_text(encoding='utf-8'))
if set(manifest) != expected_files:
    raise SystemExit('FAIL: unexpected manifest entries')
for name, expected in manifest.items():
    if hashlib.sha256((base / name).read_bytes()).hexdigest() != expected:
        raise SystemExit('FAIL: file integrity mismatch: ' + name)
s = json.loads((base / 'Physical-observation-summary.json').read_text(encoding='utf-8'))
r = s['separate_2026_12_28_diagnostic']
equalities = r['per_comparison_equal']
if not (len(equalities) == r['archived_photo_receipt_comparisons'] == 20 and all(type(x) is bool for x in equalities) and sum(equalities) == r['matching_comparisons'] == 20 and r['reported_errors'] == 0 and r['physical_admission'] is False):
    raise SystemExit('FAIL: inconsistent disclosed summary')
if s['camera_excerpts']['physical_gpu_computation'] is not False or s['separate_owner_metadata_diagnostic']['gpu_execution'] is not False:
    raise SystemExit('FAIL: unsupported physical GPU computation claim')
print('PASS: public bundle file integrity and disclosed summary consistency only.')
print('Physical GPU computation and integrated standalone boot remain UNPROVEN.')
