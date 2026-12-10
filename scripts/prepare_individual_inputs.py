"""Rebuild the curated individual notebook's inputs locally, never in Git.

Requires the matching authorized prepared panel and original individual
model-comparison outputs. Verifies historical versions before writing.
"""
import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
NEEDED = ('growth_cv_features.csv', 'modeling_cohort_summary.csv',
          'model_comparison/validation_metrics.csv',
          'model_comparison/validation_difference_intervals.csv')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'Individual modeling/local_inputs')
    args = parser.parse_args()
    manifest = json.loads((ROOT / 'Individual modeling/input_manifest.json').read_text())['files']
    prepared = ROOT / 'outputs/modeling_v1'
    outputs = {}
    for name in NEEDED:
        if name == 'growth_cv_features.csv':
            source = ROOT / manifest[name]['prepared_source']
            if not source.is_file():
                raise SystemExit('Supply or reproduce the approved prepared person-year panel first.')
            columns = manifest[name]['columns']
            frame = pd.read_csv(source, usecols=columns,
                dtype={'constituent_id': 'string', 'household_id': 'string'})
            content = frame[columns].to_csv(index=False).encode()
        else:
            source = prepared / name
            if not source.is_file():
                raise SystemExit('Missing historical individual aggregate output: ' + name)
            content = source.read_bytes()
        if hashlib.sha256(content).hexdigest() != manifest[name]['sha256']:
            raise SystemExit('Rebuilt input differs from the recorded individual version: ' + name)
        dest = args.output_dir / name
        if dest.exists() and dest.read_bytes() != content:
            raise SystemExit('Existing input differs and was preserved: ' + str(dest))
        outputs[dest] = content
    # Validate every input before writing any of the requested local files.
    for dest, content in outputs.items():
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists(): dest.write_bytes(content)
    print('Four individual inputs reproduced and verified locally; no data belong in Git.')


if __name__ == '__main__': main()
