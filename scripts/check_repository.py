"""Check the publishable Git file set; never print credential values."""
from pathlib import Path
import csv
import hashlib
import io
import json
import re
import sqlite3
import subprocess
import tempfile
from urllib.parse import unquote
import zipfile

ROOT = Path(__file__).resolve().parents[1]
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
    names = sorted(set(n.decode() for n in result.stdout.split(b'\0') if n))
    names = [n for n in names if (ROOT / n).is_file()]
    errors = []; total = 0
    for name in names:
        path = ROOT / name; size = path.stat().st_size; total += size
        parts = path.relative_to(ROOT).parts
        if size >= 100 * 1024 * 1024:
            errors.append(name + ': exceeds GitHub regular-file limit')
        if (parts[0] in {'Data', '.demo', 'runtime', 'archive', '.deck_build'} or
            parts[:2] == ('donor_prediction_capstone_project', 'tables') or
            'local' in parts or '__pycache__' in parts or '.quarto' in parts or
            path.suffix in {'.sqlite', '.sqlite3', '.db', '.pyc', '.pem', '.key'} or
            path.name == '.env' or path.name.startswith('.env.') and path.name != '.env.example'):
            errors.append(name + ': local data, private state or generated cache in publishable set')
        if path.suffix in TEXT:
            content = path.read_text(errors='replace')
            for kind, pattern in PATTERNS.items():
                for match in re.finditer(pattern, content):
                    line = content.count('\n', 0, match.start()) + 1
                    errors.append(f'{name}:{line}: possible {kind} (value redacted)')
        if path.suffix == '.md':
            for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', path.read_text()):
                target = target.strip().strip('<>').split('#', 1)[0]
                if not target or re.match(r'^[a-zA-Z][\w+.-]*:', target):
                    continue
                dest = (path.parent / unquote(target)).resolve()
                if not dest.exists():
                    errors.append(name + ': broken local Markdown link: ' + target)

    final = json.loads((ROOT / 'Presentation/final_presentation.json').read_text())
    pdf = ROOT / final['path']
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != final['sha256']:
        errors.append('The selected final presentation changed; review and update its manifest deliberately.')
    presentation_pdfs = sorted(str(p.relative_to(ROOT)) for p in (ROOT / 'Presentation').rglob('*.pdf'))
    if presentation_pdfs != [final['path']]:
        errors.append('Unexpected extra presentation PDF: ' + ', '.join(presentation_pdfs))

    release = ROOT / 'deliverables/PBS_Giving_360_Team.zip'
    with zipfile.ZipFile(release) as archive:
        if archive.testzip():
            errors.append('Corrupt dashboard release')
        prefix = 'PBS_Outreach_Dashboard/'
        info = json.loads(archive.read(prefix + 'PACKAGE.json'))
        if not info.get('synthetic') or info.get('private_workspace_included'):
            errors.append('Dashboard package must contain a fresh synthetic workspace only')
        for name, expected in info['required_files'].items():
            if hashlib.sha256(archive.read(prefix + name)).hexdigest() != expected:
                errors.append('Dashboard release hash mismatch: ' + name)
        rows = list(csv.DictReader(io.StringIO(archive.read(prefix + 'outputs/donation_value/household_review_list.csv').decode())))
        if len(rows) != 1000 or len({r['household_id'] for r in rows}) != 1000:
            errors.append('Dashboard seed must have 1,000 unique households')
        with tempfile.TemporaryDirectory() as temporary:
            seed = Path(temporary) / 'seed.sqlite3'
            seed.write_bytes(archive.read(prefix + 'demo_seed.sqlite3'))
            with sqlite3.connect(seed.as_uri() + '?mode=ro', uri=True) as db:
                for table in ('activities', 'gifts', 'arms'):
                    if db.execute('SELECT count(*) FROM ' + table).fetchone()[0]:
                        errors.append('Private operational rows in bundled ' + table)
                if db.execute("SELECT name FROM users WHERE id='avery'").fetchone()[0] != 'Chance Hansen':
                    errors.append('Staff-name correction missing from demo')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'PASS: {len(names)} publishable files, {total / 1024 / 1024:.1f} MiB; final PDF unchanged; no large files, credential patterns or broken Markdown links; clean 1,000-household demo verified.')


if __name__ == '__main__':
    main()
