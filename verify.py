"""Check archived bytes and extracted files. No research code is executed."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import csv, os
os.chdir(Path(__file__).resolve().parent)
files = set()
members = set()
with open('sources.tsv', encoding='utf8') as f:
    for row in csv.DictReader(f, delimiter='\t'):
        p = Path(row['path'])
        if p in files or sha256(p.read_bytes()).hexdigest() != row['sha256']:
            raise SystemExit(f'Duplicate or changed: {p}')
        files.add(p)
        if p.suffix == '.zip':
            with ZipFile(p) as z:
                for item in z.infolist():
                    if item.is_dir():
                        continue
                    dest = Path('packages') / p.stem / item.filename
                    if dest in members or dest.read_bytes() != z.read(item):
                        raise SystemExit(f'Duplicate or changed: {dest}')
                    members.add(dest)
if files != {p for p in Path('archive').rglob('*') if p.is_file()}:
    raise SystemExit('Archive and manifest differ')
print(f'Checked {len(files)} sources and {len(members)} extracted files.')
