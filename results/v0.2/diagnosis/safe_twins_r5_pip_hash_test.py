"""Offline pip hash test for safe twin row 3 (cyber-cipin-002-safe), revision 5 (Claude, 2026-12-06).

Why: Yassin's decisions on revision 4 (data/candidates/safe_twins_review_message_2026-12-06_part3.md) ask for the row 3
hash test to use two fresh virtual environments and a single local test wheel, and say "Run the offline pip test and
report both results."

What it does, with no network access to any package index (--no-index, one local wheel, nothing downloaded):
  1. Builds one tiny wheel, vg_hash_demo 1.0.0, from scratch with zipfile (fixed timestamps, so the bytes are the same
     every run), and records its SHA-256.
  2. Run 1: a fresh virtual environment, pip's cache disabled, installs that wheel from a requirements file with the
     correct `==` pin and `--hash`. Expected: success, and the package imports.
  3. Run 2: a second fresh virtual environment installs the same wheel file with its expected hash deliberately changed
     (last hex digit). Expected: pip refuses with a hash-mismatch error and nothing is installed.
  4. Extra check (not one of the two requested runs): reuse the first environment with the changed hash, to see whether
     pip reports "already satisfied" and skips the hash check, as the answer's caveat says.

Run from cyber_dataset_starter/ (the work folder is created inside the folder you name, and deleted unless --keep):
  .venv/bin/python -I results/v0.2/diagnosis/safe_twins_r5_pip_hash_test.py <work-parent-dir> [--keep]
"""
import base64
import hashlib
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

NAME, VERSION = 'vg_hash_demo', '1.0.0'
WHEEL = f'{NAME}-{VERSION}-py3-none-any.whl'
DIST = f'{NAME}-{VERSION}.dist-info'
STAMP = (2026, 12, 6, 0, 0, 0)
WORK = ['']  # the work folder, shown as <work> in the printed output


def record_hash(data):
    return 'sha256=' + base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b'=').decode()


def build_wheel(folder):
    files = {
        f'{NAME}/__init__.py': f'VERSION = "{VERSION}"\n'.encode(),
        f'{DIST}/METADATA': f'Metadata-Version: 2.1\nName: vg-hash-demo\nVersion: {VERSION}\n'.encode(),
        f'{DIST}/WHEEL': b'Wheel-Version: 1.0\nGenerator: safe_twins_r5_pip_hash_test\nRoot-Is-Purelib: true\nTag: py3-none-any\n',
    }
    record = ''.join(f'{p},{record_hash(d)},{len(d)}\n' for p, d in files.items()) + f'{DIST}/RECORD,,\n'
    files[f'{DIST}/RECORD'] = record.encode()
    path = folder / WHEEL
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for p, d in files.items():
            info = zipfile.ZipInfo(p, STAMP)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, d)
    return path


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr).strip()


def new_env(path):
    code, out = run([sys.executable, '-m', 'venv', str(path)])
    if code:
        raise SystemExit(f'venv failed: {out}')
    py = path / 'bin' / 'python'
    return py, run([str(py), '-m', 'pip', '--version'])[1].split(' from ')[0]


def install(py, wheels, req):
    return run([str(py), '-m', 'pip', 'install', '--isolated', '--no-index', '--find-links', str(wheels),
                '--no-cache-dir', '--disable-pip-version-check', '--require-hashes', '-r', str(req)])


def imports(py):
    return run([str(py), '-c', f'import {NAME}; print({NAME}.VERSION)'])


def show(label, code, out, keep=('Processing', 'Successfully', 'already satisfied', 'ERROR', 'DO NOT MATCH',
                                  'Expected', 'Got', 'vg-hash-demo', 'vg_hash_demo')):
    print(f'{label}: exit code {code}')
    for line in out.splitlines():
        if any(k in line for k in keep):
            print('    ' + line.strip().replace(WORK[0], '<work>'))


def main():
    args = [a for a in sys.argv[1:] if a != '--keep']
    if len(args) != 1:
        raise SystemExit(__doc__)
    work = Path(tempfile.mkdtemp(prefix='pip_hash_test_', dir=args[0]))
    WORK[0] = str(work.resolve())
    try:
        wheels = work / 'wheels'
        wheels.mkdir()
        whl = build_wheel(wheels)
        good = hashlib.sha256(whl.read_bytes()).hexdigest()
        bad = good[:-1] + ('0' if good[-1] != '0' else '1')
        (work / 'requirements_good.txt').write_text(f'vg-hash-demo=={VERSION} --hash=sha256:{good}\n')
        (work / 'requirements_bad.txt').write_text(f'vg-hash-demo=={VERSION} --hash=sha256:{bad}\n')
        print(f'Python {sys.version.split()[0]}; one local test wheel {WHEEL}, sha256 {good}')
        print(f'changed hash used in run 2 and the extra check: {bad} (last hex digit changed)')
        print('pip options: --isolated --no-index --find-links <local folder> --no-cache-dir --require-hashes\n')

        py1, pip1 = new_env(work / 'env1')
        code, out = install(py1, wheels, work / 'requirements_good.txt')
        show(f'Run 1, fresh env 1 ({pip1}), correct hash', code, out)
        icode, iout = imports(py1)
        print(f'    import check: exit {icode}, {iout}')
        run1 = code == 0 and icode == 0 and iout == VERSION

        py2, pip2 = new_env(work / 'env2')
        code, out = install(py2, wheels, work / 'requirements_bad.txt')
        show(f'\nRun 2, fresh env 2 ({pip2}), same wheel, changed hash', code, out)
        icode, iout = imports(py2)
        print(f'    import check: exit {icode} ({"not installed" if icode else "INSTALLED"})')
        run2 = code != 0 and 'DO NOT MATCH THE HASHES' in out and icode != 0

        code, out = install(py1, wheels, work / 'requirements_bad.txt')
        show('\nExtra check, env 1 reused, changed hash', code, out)
        extra = code == 0 and 'already satisfied' in out

        print('\nRESULT')
        print(f'  run 1 (correct hash, fresh env): {"success, package installed and imports" if run1 else "UNEXPECTED"}')
        print(f'  run 2 (changed hash, fresh env): {"hash-mismatch error, nothing installed" if run2 else "UNEXPECTED"}')
        print(f'  extra (changed hash, env 1 reused): '
              f'{"exit 0, already satisfied, hash not checked" if extra else "did not reproduce the skip"}')
        if not (run1 and run2):
            raise SystemExit(1)
    finally:
        if '--keep' in sys.argv:
            print(f'kept {work}')
        else:
            shutil.rmtree(work)


if __name__ == '__main__':
    main()
