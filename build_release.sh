#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
ref="${1:-android/v0.8beta-Alpha}"
ver="v0.8beta-Alpha"
out_dir="${2:-../release}"
name="Phi-LocalAction-python-Android_${ver}"
mkdir -p "$out_dir"
git archive --format=zip -9 --prefix="${name}/" -o "$out_dir/${name}.zip" "$ref"
python3 - "$out_dir/${name}.zip" "$name/" <<'PY'
import sys, zipfile, hashlib, os
path, prefix = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(path) as zi:
    items = [(i, zi.read(i)) for i in zi.infolist()]
with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zo:
    lines = []
    for i, data in items:
        zo.writestr(i, data)
        if not i.is_dir():
            lines.append(f'{hashlib.sha256(data).hexdigest()}  {i.filename}')
    zo.writestr(zipfile.ZipInfo(prefix + 'SHA256SUMS.txt'), '\n'.join(lines) + '\n')
print('built', path, os.path.getsize(path), 'bytes')
print('sha256', hashlib.sha256(open(path, 'rb').read()).hexdigest())
PY
