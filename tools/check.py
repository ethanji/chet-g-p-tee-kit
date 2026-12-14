"""Check file references in a kit checkout or extracted release."""
import json
import re
from pathlib import Path
from character import ROOT, verify

verify()
for file in list(ROOT.rglob('*.md')) + [ROOT/'index.html']:
    for ref in re.findall(r'(?:href="|src="|\]\()([^")]+)',file.read_text(encoding='utf-8')):
        if ref.startswith('https://'):
            continue
        path=(file.parent/ref).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise SystemExit(f'{file.name} has a missing reference: {ref}')
book=ROOT/'examples/book.json'
b=json.loads(book.read_text())
for ref in [b['sheet'],b['lyric'],*b['stills']['C1']['images']]:
    if not (book.parent/ref).is_file():
        raise SystemExit(ref)
print('All local links and example inputs resolved.')
