"""Check team/individual attribution artifacts and approved synthetic data."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import csv
import io
import sqlite3
import tempfile
import zipfile
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DATA_SUFFIXES = {'.csv', '.tsv', '.parquet', '.feather', '.xlsx', '.xls', '.zip', '.gz',
                '.sqlite', '.sqlite3', '.db', '.jsonl', '.ndjson', '.h5', '.hdf5',
                '.rds', '.rdata', '.arrow', '.pkl', '.pickle', '.npz', '.npy', '.quarto_ipynb'}
TEXT = {'.py', '.qmd', '.md', '.js', '.json', '.yml', '.yaml', '.toml', '.txt', '.ini', '.env'}
PATTERNS = {
    'OpenAI-style token': r'\bsk-(?:proj-)?[A-Za-z0-9_-]{24,}',
    'GitHub token': r'\b(?:gh[pousr]_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{30,})',
    'AWS access key': r'\bAKIA[A-Z0-9]{16}\b',
    'Private key': r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
}


def main():
    result = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
                            cwd=ROOT, check=True, capture_output=True)
    names = sorted({n.decode() for n in result.stdout.split(b'\0') if n})
    names = [n for n in names if (ROOT / n).is_file()]
    allowed_synthetic = set(json.loads((ROOT / 'docs/synthetic_artifacts.json').read_text())['allowed_files'])
    published = set(names); errors = []; total = 0
    for name in names:
        path = ROOT / name; size = path.stat().st_size; total += size
        parts = path.relative_to(ROOT).parts
        if size >= 100 * 1024 * 1024:
            errors.append(name + ': exceeds GitHub regular-file limit')
        if (path.suffix.lower() in DATA_SUFFIXES and name not in allowed_synthetic or
            parts[0] in {'Data', '.demo', 'runtime', 'archive', '.deck_build'} or
            parts[:2] == ('donor_prediction_capstone_project', 'tables') or
            'local_inputs' in parts or 'local' in parts or '__pycache__' in parts or '.quarto' in parts or
            path.suffix in {'.pyc', '.pem', '.key'} or
            path.name == '.env' or path.name.startswith('.env.') and path.name != '.env.example'):
            errors.append(name + ': unapproved data, private state, archive or cache in publication set')
        if path.suffix in TEXT:
            content = path.read_text(errors='replace')
            for kind, pattern in PATTERNS.items():
                for match in re.finditer(pattern, content):
                    line = content.count('\n', 0, match.start()) + 1
                    errors.append(f'{name}:{line}: possible {kind} (value redacted)')
            # The historical individual QMD contained gzip/base64-encoded CSVs.
            if name == 'Individual modeling/modeling_report_bogdan_shalimov.qmd' and ('"gzip_b64"' in content or re.search(r'base64\.b64decode\(', content)):
                errors.append(name + ': compressed input payload or decoder in notebook source')
        if path.suffix == '.md':
            for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', path.read_text()):
                target = target.strip().strip('<>').split('#', 1)[0]
                if not target or re.match(r'^[a-zA-Z][\w+.-]*:', target):
                    continue
                dest = (path.parent / unquote(target)).resolve()
                try: relative = str(dest.relative_to(ROOT))
                except ValueError:
                    errors.append(name + ': local link leaves repository'); continue
                if relative not in published and not any(p.startswith(relative.rstrip('/') + '/') for p in published):
                    errors.append(name + ': link is not in the publishable repository: ' + target)
        if path.suffix == '.ipynb':
            nb = json.loads(path.read_text())
            for i, cell in enumerate(nb['cells'], 1):
                if cell['cell_type'] != 'code': continue
                if cell.get('execution_count') is None:
                    errors.append(f'{name}: code cell {i} has not been executed')
                for output in cell.get('outputs', []):
                    if output.get('output_type') == 'error':
                        errors.append(f'{name}: execution error in cell {i}')
                    # Charts may have PNG encodings; input-record payloads may not.
                    data = output.get('data', {})
                    for mime in ('text/plain', 'text/html'):
                        body = data.get(mime, '')
                        body = ''.join(body) if isinstance(body, list) else body
                        if any(field in body for field in ('constituent_id', 'household_id', 'spouse_id', 'primary_person')):
                            errors.append(f'{name}: possible record-level output in cell {i}')
    final = json.loads((ROOT / 'Presentation/final_presentation.json').read_text())
    if hashlib.sha256((ROOT / final['path']).read_bytes()).hexdigest() != final['sha256']:
        errors.append('Selected final presentation changed; review before updating its manifest.')
    release = ROOT / 'deliverables/PBS_Giving_360_Team.zip'
    with zipfile.ZipFile(release) as archive:
        if archive.testzip(): errors.append('Corrupt dashboard release')
        prefix = 'PBS_Outreach_Dashboard/'
        info = json.loads(archive.read(prefix + 'PACKAGE.json'))
        if not info.get('synthetic') or info.get('private_workspace_included'):
            errors.append('The demo package must contain a fresh synthetic workspace only')
        for name, expected in info['required_files'].items():
            if hashlib.sha256(archive.read(prefix + name)).hexdigest() != expected:
                errors.append('Demo artifact hash mismatch: ' + name)
        rows = list(csv.DictReader(io.StringIO(archive.read(prefix + 'outputs/donation_value/household_review_list.csv').decode())))
        if len(rows) != 1000 or len({r['household_id'] for r in rows}) != 1000:
            errors.append('The demo requires 1,000 unique synthetic households')
        with tempfile.TemporaryDirectory() as temporary:
            seed = Path(temporary) / 'seed.sqlite3'
            seed.write_bytes(archive.read(prefix + 'demo_seed.sqlite3'))
            with sqlite3.connect(seed.as_uri() + '?mode=ro', uri=True) as db:
                for table in ('activities', 'gifts', 'arms'):
                    if db.execute('SELECT count(*) FROM ' + table).fetchone()[0]:
                        errors.append('Private operational records found in bundled ' + table)
    if errors: raise SystemExit('\n'.join(errors))
    print(f'PASS: {len(names)} files, {total / 1024 / 1024:.1f} MiB; only approved synthetic artifacts; clean demo; individual notebook checked; final PDF unchanged; publication links checked.')


if __name__ == '__main__': main()
