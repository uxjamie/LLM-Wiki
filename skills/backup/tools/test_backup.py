#!/usr/bin/env python3
"""Tests for backup.py. Run: python3 -B test_backup.py

Belongs to the LLM Wiki template: updates replace it.
"""
import datetime
import io
import os
import shutil
import sys
import tempfile
import zipfile
from contextlib import redirect_stderr, redirect_stdout

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backup as bk                              # noqa: E402

fails, passed = [], 0


def ok(name, cond, detail=''):
    global passed
    if cond:
        passed += 1
    else:
        fails.append(f'{name}: {detail}')


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = bk.main(argv)
    return code, out.getvalue() + err.getvalue()


def write(root, rel, text='x'):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)


RULES = ('---\nllm-wiki: rules\nbrain: "Atlas"\nowner: "Sam Rivera"\n'
         'template_version: 0.3.0\nskills: folder\n---\n\n# Atlas: Operating Rules\n')

KEPT = ['ATLAS.md', 'CLAUDE.md', 'wiki/index.md', 'wiki/log.md', 'wiki/People — Ada Lovelace.md',
        'raw/notes.md', 'raw/assets/.gitkeep', 'outputs/shared/.gitkeep', 'outputs/report-WIP.md',
        'skills/lint/tools/extra_checks.py', '.obsidian/app.json', '.gitignore', '.git/HEAD']
LEFT = ['outputs/_snapshots/2026-12-01-open-items.md', 'outputs/_backups/old.zip',
        'outputs/_to_delete/stale.md', '.trash/Deleted Page.md', '.obsidian/workspace.json',
        'skills/lint/tools/__pycache__/vault_check.cpython-312.pyc', '.DS_Store', 'wiki/Thumbs.db',
        '.fuse_hidden0000000e00000004', 'wiki/.fuse_hidden0000008a00000043']

# ── the rules for what is left out ─────────────────────────────────────────
ok('snapshots are left out', bk.left_out('outputs/_snapshots', True))
ok('earlier backups are left out', bk.left_out('outputs/_backups', True))
ok('Obsidian window layout is left out', bk.left_out('.obsidian/workspace.json', False))
ok('Obsidian settings are kept', bk.left_out('.obsidian/app.json', False) is None)
ok('git history is kept', bk.left_out('.git', True) is None)
ok('a page is kept', bk.left_out('wiki/index.md', False) is None)
ok('connected-folder leftovers are left out, at the root and deeper',
   bk.left_out('.fuse_hidden0000000e00000004', False) and bk.left_out('wiki/.fuse_hidden0000008a00000043', False))
ok('a page whose name only contains fuse is kept', bk.left_out('wiki/Ideas — fuse_hidden notes.md', False) is None)
ok('a folder named like a left-out one elsewhere is kept', bk.left_out('wiki/_snapshots', True) is None)
ok('brain names become safe file names', bk.safe_name('Sam\'s Brain: v2') == 'Sams-Brain-v2', bk.safe_name("Sam's Brain: v2"))

root = tempfile.mkdtemp(prefix='llmwiki-backup-')
try:
    # ── not a brain ────────────────────────────────────────────────────────
    write(root, 'notes.md', '# Not a brain\n')
    code, out = run(['--vault', root, 'make'])
    ok('exit 2 in a folder with no rules file', code == 2, out)
    ok('nothing is written outside a brain', not os.path.exists(os.path.join(root, bk.OUT_DIR)))
    os.remove(os.path.join(root, 'notes.md'))

    # ── make ───────────────────────────────────────────────────────────────
    write(root, 'ATLAS.md', RULES)
    for rel in KEPT[1:]:
        write(root, rel, f'content of {rel}\n')
    for rel in LEFT:
        write(root, rel, f'content of {rel}\n')
    os.makedirs(os.path.join(root, 'templates'))          # an empty folder survives the round trip
    code, out = run(['--vault', root, 'make'])
    ok('make exits 0', code == 0, out)
    zips = sorted(f for f in os.listdir(os.path.join(root, bk.OUT_DIR)) if f.startswith('Atlas-backup-'))
    ok('the zip is named after the brain, in outputs/_backups/', len(zips) == 1, zips)
    zpath = os.path.join(root, bk.OUT_DIR, zips[0])
    with zipfile.ZipFile(zpath) as zf:
        names = set(zf.namelist())
        manifest = zf.read(bk.MANIFEST).decode()
        restore = zf.read(bk.RESTORE).decode()
    for rel in KEPT:
        ok(f'kept: {rel}', f'Atlas/{rel}' in names, sorted(names))
    for rel in LEFT:
        ok(f'left out: {rel}', f'Atlas/{rel}' not in names)
    ok('an empty folder is kept', 'Atlas/templates/' in names)
    with zipfile.ZipFile(zpath) as zf:
        folder = zf.getinfo('Atlas/templates/')
    ok('an empty folder carries the backup time, not 1980', folder.date_time[0] >= 2026, folder.date_time)
    ok('an empty folder is marked as a folder', folder.is_dir() and folder.external_attr & 0x10)
    ok('left-out output folders are kept, empty', all(f'Atlas/{d}/' in names for d in bk.KEEP_EMPTY), sorted(names))
    ok('nothing inside a left-out folder is kept', not any(n.startswith('Atlas/outputs/_snapshots/') and n != 'Atlas/outputs/_snapshots/' for n in names))
    ok('the manifest lists every kept file', all(f'\tAtlas/{rel}' in manifest for rel in KEPT))
    ok('the manifest names the template version', '0.3.0' in manifest)
    ok('the restore note is in the zip, with the brain name', 'How to restore Atlas' in restore)
    ok('make reports what was left out', 'Left out: outputs/_snapshots/' in out, out)
    ok('make reports what is waiting to be deleted, with its size',
       'Left out: outputs/_to_delete/ (files waiting to be deleted): 1 file, ' in out, out)
    ok('make reports connected-folder leftovers', 'leftovers from files deleted in a connected folder: 2 files' in out, out)
    ok('no zip files inside, so no warning', 'Zip files inside this backup' not in out, out)
    ok('make reports that git history is kept', 'Includes .git' in out, out)
    ok('make reports the zip passed its check', 'Zip check: passed' in out, out)
    ok('sizes read plainly', bk.human(1) == '1 byte' and bk.human(500) == '500 bytes' and bk.human(5744912) == '5.5 MB (5,744,912 bytes)', bk.human(5744912))

    # Two backups in the same minute get different names.
    now = datetime.datetime(2026, 12, 10, 16, 30)
    with redirect_stdout(io.StringIO()):
        bk.cmd_make(root, now)
        bk.cmd_make(root, now)
    same_minute = sorted(f for f in os.listdir(os.path.join(root, bk.OUT_DIR)) if '2026-12-10-1630' in f)
    ok('a second backup in the same minute gets its own name',
       same_minute == ['Atlas-backup-2026-12-10-1630-2.zip', 'Atlas-backup-2026-12-10-1630.zip'], same_minute)
    ok('an earlier zip in outputs/_backups/ is never inside a new one',
       not any('_backups/' in n and not n.endswith('_backups/')
               for n in zipfile.ZipFile(os.path.join(root, bk.OUT_DIR, same_minute[0])).namelist()))

    # An earlier backup left outside outputs/_backups/ is named before upload.
    write(root, 'outputs/Atlas-backup-2026-11-02.zip', 'an old backup made by hand\n')
    before = set(os.listdir(os.path.join(root, bk.OUT_DIR)))
    code, out = run(['--vault', root, 'make'])
    ok('make still succeeds with a zip inside', code == 0, out)
    ok('make names a zip file it includes', 'Zip files inside this backup: 1' in out
       and 'outputs/Atlas-backup-2026-11-02.zip' in out, out)
    os.remove(os.path.join(root, 'outputs/Atlas-backup-2026-11-02.zip'))
    for f in set(os.listdir(os.path.join(root, bk.OUT_DIR))) - before:
        os.remove(os.path.join(root, bk.OUT_DIR, f))

    # ── check ──────────────────────────────────────────────────────────────
    code, out = run(['--vault', root, 'check', zpath])
    ok('check passes on a good zip', code == 0, out)
    copy = os.path.join(root, 'downloaded.zip')
    shutil.copyfile(zpath, copy)
    code, out = run(['--vault', root, 'check', copy, '--against', zpath])
    ok('check --against passes on an identical copy', code == 0 and 'Byte-for-byte' in out, out)
    other = os.path.join(root, bk.OUT_DIR, same_minute[0])
    code, out = run(['--vault', root, 'check', copy, '--against', other])
    ok('check --against fails on a different zip', code == 1, out)
    with open(copy, 'r+b') as f:                   # damage the last stored byte of a file's data
        data = bytearray(f.read())
        at = data.find(b'PK\x01\x02') - 20
        data[at] ^= 0xFF
        f.seek(0)
        f.write(data)
    code, out = run(['--vault', root, 'check', copy])
    ok('check fails on a damaged zip', code == 1, out)
    with open(copy, 'wb') as f:
        f.write(b'not a zip')
    code, out = run(['--vault', root, 'check', copy])
    ok('check fails when the file is not a zip', code == 1 and 'does not open' in out, out)
    plain = os.path.join(root, 'plain.zip')
    with zipfile.ZipFile(plain, 'w') as zf:
        zf.writestr('Atlas/ATLAS.md', RULES)
    code, out = run(['--vault', root, 'check', plain])
    ok('exit 2 for a zip this tool did not make', code == 2, out)
    code, out = run(['--vault', root, 'check', os.path.join(root, 'nope.zip')])
    ok('exit 2 when the zip is missing', code == 2, out)
    for f in (copy, plain):
        os.remove(f)

    # ── restore-test ───────────────────────────────────────────────────────
    code, out = run(['--vault', root, 'restore-test', zpath])
    ok('restore-test passes straight after make', code == 0, out)
    write(root, 'wiki/log.md', 'changed after the backup\n')
    write(root, 'wiki/New Page.md', 'added after the backup\n')
    os.remove(os.path.join(root, 'raw/notes.md'))
    code, out = run(['--vault', root, 'restore-test', zpath])
    ok('restore-test fails when the brain changed since', code == 1, out)
    ok('restore-test names a changed file', 'wiki/log.md' in out, out)
    ok('restore-test names a file added since', 'wiki/New Page.md' in out, out)
    ok('restore-test names a file removed since', 'raw/notes.md' in out, out)
    ok('restore-test leaves no files in the brain',
       not any(n.startswith('llmwiki-restore-test') for n in os.listdir(root)))
finally:
    shutil.rmtree(root)

if fails:
    print(f'{len(fails)} FAILED, {passed} passed')
    for f in fails:
        print('  FAIL', f)
    sys.exit(1)
print(f'all {passed} checks passed')
