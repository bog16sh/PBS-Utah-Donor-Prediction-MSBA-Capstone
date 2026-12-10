"""Open the reviewed synthetic demo from a clone, without analysis dependencies.

    python3 start_dashboard.py
    python3 start_dashboard.py --check

The isolated .demo/ workspace is created once; staff notes survive restarts.
"""
from pathlib import Path, PurePosixPath
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
RELEASE = ROOT / 'deliverables/PBS_Giving_360_Team.zip'
WORKSPACE = ROOT / '.demo'
LAUNCHER = WORKSPACE / 'PBS_Outreach_Dashboard/start_dashboard.py'


def main():
    if sys.version_info < (3, 10):
        raise SystemExit('The dashboard requires Python 3.10 or newer.')
    if not LAUNCHER.exists():
        if not RELEASE.is_file():
            raise SystemExit('Missing synthetic demo release: ' + str(RELEASE))
        with zipfile.ZipFile(RELEASE) as archive:
            for name in archive.namelist():
                path = PurePosixPath(name)
                if path.is_absolute() or '..' in path.parts or not path.parts or path.parts[0] != 'PBS_Outreach_Dashboard':
                    raise SystemExit('Unexpected path in demo package.')
            corrupt = archive.testzip()
            if corrupt:
                raise SystemExit('Corrupt demo file: ' + corrupt)
            WORKSPACE.mkdir(exist_ok=True)
            archive.extractall(WORKSPACE)
    try:
        code = subprocess.call([sys.executable, '-S', str(LAUNCHER), *sys.argv[1:]], cwd=LAUNCHER.parent)
    except KeyboardInterrupt:
        code = 130
    raise SystemExit(code)


if __name__ == '__main__':
    main()
