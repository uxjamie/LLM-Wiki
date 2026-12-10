#!/usr/bin/env python3
"""Backup helper: makes a zip of the brain, checks it, and test-restores it.

This file belongs to the LLM Wiki template. Template updates replace it whole.
The backup skill (skills/backup/SKILL.md) says when to run each command.

    python3 -B skills/backup/tools/backup.py make                       # from the brain's root
    python3 -B skills/backup/tools/backup.py check <zip>
    python3 -B skills/backup/tools/backup.py check <zip> --against <zip>
    python3 -B skills/backup/tools/backup.py restore-test <zip>
    (add --vault <path> to any of them to run from somewhere else)

make          Zips everything a restore needs into outputs/_backups/, leaving out
              copies and per-machine files (LEFT_OUT below), and names any zip file
              it includes, which may be an earlier backup. The zip holds the brain
              in a folder named after it, plus RESTORE.txt and a manifest with a
              checksum for every file. It then checks the zip it wrote.
check         Opens a zip and checks every file against its manifest. With --against,
              also confirms the two zips are the same byte for byte, for a copy
              downloaded back from where the backup was put.
restore-test  Unzips into a temporary folder outside the brain and compares the
              result with the brain as it is now: anything missing, extra or different.

It reads the brain and writes only the new zip in outputs/_backups/. It never
changes, moves or deletes anything else.

Exit status: 0 = passed. 1 = a problem (listed). 2 = could not run.
"""
import argparse
import datetime
import hashlib
import os
import re
import shutil
import sys
import tempfile
import unicodedata
import zipfile

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_VAULT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
OUT_DIR = 'outputs/_backups'
MANIFEST = 'backup-manifest.txt'
RESTORE = 'RESTORE.txt'
CHUNK = 1024 * 1024

# What a backup leaves out. Everything else in the brain's folder goes in,
# including .git when the brain has one, so its history survives too.
LEFT_OUT_DIRS = {
    'outputs/_snapshots': 'copies taken before big changes, already in the backup',
    'outputs/_backups': 'earlier backup zips',
    'outputs/_to_delete': 'files waiting to be deleted',
    '.trash': "Obsidian's trash",
}
LEFT_OUT_DIR_NAMES = {'__pycache__'}
# Left-out folders the brain's own files name. The backup keeps each one, empty,
# so a restored brain still has the folders its rules file describes.
KEEP_EMPTY = {'outputs/_snapshots', 'outputs/_backups', 'outputs/_to_delete'}
LEFT_OUT_FILES = {
    '.obsidian/workspace.json', '.obsidian/workspace-mobile.json', '.obsidian/workspaces.json',
}
LEFT_OUT_FILE_NAMES = {'.DS_Store', 'Thumbs.db'}
# A connected folder parks a file under this name when it's deleted while still open.
# The ones left behind are leftovers, found anywhere in the brain.
LEFT_OUT_PREFIXES = ('.fuse_hidden',)
LEFT_OUT_SUFFIXES = ('.pyc',)

RESTORE_TEXT = """\
How to restore {brain} from this backup

1. Unzip this file. You get a folder named "{brain}", this note and a manifest.
2. Move the "{brain}" folder to where you want the brain to live.
3. Open that folder in your AI app, as you did when you first set up the brain,
   and say: "Read the rules file and run a health check."
4. Some things live in your AI app, not in the folder, so they need setting up
   again: skills installed in the app, a scheduled health check, connected apps,
   and backups. The brain's decisions list (wiki/open-items.md) records each one.
   Ask your AI to go through them with you.

Made {made}, from template version {version}. {count} files.
The manifest lists every file with a checksum, so your AI can confirm the restore.
"""


class CantRun(Exception):
    pass


def nfc(s):
    return unicodedata.normalize('NFC', s)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(CHUNK), b''):
            h.update(block)
    return h.hexdigest()


def frontmatter(path):
    try:
        with open(path, encoding='utf-8-sig', errors='replace') as f:
            text = f.read(20000)
    except OSError:
        return None
    m = re.match(r'---\r?\n(.*?)\r?\n---', text, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        mm = re.match(r'([A-Za-z_][\w-]*):\s*(.*)$', line)
        if mm:
            fm[mm.group(1)] = mm.group(2).strip().strip('"\'')
    return fm


def find_brain(root):
    """The rules file is the root .md file whose details block says `llm-wiki: rules`."""
    if not os.path.isdir(root):
        raise CantRun(f'{root} is not a folder')
    for name in sorted(os.listdir(root)):
        if name.endswith('.md') and os.path.isfile(os.path.join(root, name)):
            fm = frontmatter(os.path.join(root, name))
            if fm and fm.get('llm-wiki') == 'rules':
                return name, fm
    raise CantRun(f'no rules file (a root .md file marked "llm-wiki: rules") in {root}, so this is not a brain')


def safe_name(brain):
    name = re.sub(r'[^\w .-]', '', brain, flags=re.UNICODE).strip().replace(' ', '-')
    return name or 'brain'


def left_out(rel, is_dir):
    """The reason a path is left out of the backup, or None to keep it."""
    rel = rel.replace(os.sep, '/')
    base = rel.rsplit('/', 1)[-1]
    if is_dir:
        if rel in LEFT_OUT_DIRS:
            return LEFT_OUT_DIRS[rel]
        if base in LEFT_OUT_DIR_NAMES:
            return 'Python cache'
        return None
    if rel in LEFT_OUT_FILES:
        return "Obsidian's window layout for this computer"
    if base in LEFT_OUT_FILE_NAMES:
        return 'system file'
    if base.startswith(LEFT_OUT_PREFIXES):
        return 'leftovers from files deleted in a connected folder'
    if base.endswith(LEFT_OUT_SUFFIXES):
        return 'Python cache'
    return None


def collect(root):
    """Files and empty folders to back up, plus what was left out and why."""
    files, empty_dirs, links, skipped = [], [], [], {}
    kept_empty = []
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        rel_dir = os.path.relpath(dirpath, root)
        rel_dir = '' if rel_dir == '.' else rel_dir.replace(os.sep, '/')
        keep = []
        for d in sorted(dirnames):
            rel = f'{rel_dir}/{d}' if rel_dir else d
            if os.path.islink(os.path.join(dirpath, d)):
                links.append(rel + '/')
                continue
            why = left_out(rel, True)
            if why:
                n, size = count_files(os.path.join(dirpath, d))
                if n:
                    tally(skipped, f'{rel}/ ({why})', n, size)
                if rel in KEEP_EMPTY:
                    kept_empty.append(rel)
            else:
                keep.append(d)
        dirnames[:] = keep
        kept_here = 0
        for f in sorted(filenames):
            rel = f'{rel_dir}/{f}' if rel_dir else f
            full = os.path.join(dirpath, f)
            if os.path.islink(full):
                links.append(rel)
                continue
            if not os.path.isfile(full):
                continue
            why = left_out(rel, False)
            if why:
                tally(skipped, why, 1, os.path.getsize(full))
                continue
            files.append(rel)
            kept_here += 1
        if rel_dir and not kept_here and not keep and rel_dir not in KEEP_EMPTY:
            empty_dirs.append(rel_dir)
    return files, sorted(empty_dirs + kept_empty), links, skipped


def tally(skipped, why, n, size):
    count, total = skipped.get(why, (0, 0))
    skipped[why] = (count + n, total + size)


def count_files(path):
    """Files and bytes in a folder, not counting the placeholder that keeps an empty folder in git."""
    n, size = 0, 0
    for dirpath, _, fs in os.walk(path, followlinks=False):
        for f in fs:
            full = os.path.join(dirpath, f)
            if f != '.gitkeep' and not os.path.islink(full) and os.path.isfile(full):
                n += 1
                size += os.path.getsize(full)
    return n, size


def read_manifest(zf):
    try:
        text = zf.read(MANIFEST).decode('utf-8')
    except KeyError:
        raise CantRun(f'the zip has no {MANIFEST}, so it was not made by this tool')
    entries = {}
    for line in text.splitlines():
        if line.startswith('#') or not line.strip():
            continue
        digest, size, path = line.split('\t', 2)
        entries[path] = (digest, int(size))
    return entries


def check_zip(path):
    """Problems found in a backup zip. An empty list means it checked out."""
    problems = []
    try:
        zf = zipfile.ZipFile(path)
    except (OSError, zipfile.BadZipFile) as e:
        return [f'the zip does not open: {e}']
    with zf:
        bad = zf.testzip()
        if bad:
            problems.append(f'damaged inside the zip: {bad}')
        entries = read_manifest(zf)
        names = {i.filename for i in zf.infolist() if not i.is_dir()}
        for arc, (digest, size) in entries.items():
            if arc not in names:
                problems.append(f'listed in the manifest but missing from the zip: {arc}')
                continue
            h, n = hashlib.sha256(), 0
            with zf.open(arc) as src:
                for block in iter(lambda: src.read(CHUNK), b''):
                    h.update(block)
                    n += len(block)
            if h.hexdigest() != digest or n != size:
                problems.append(f'does not match its checksum: {arc}')
        for arc in sorted(names - set(entries) - {MANIFEST, RESTORE}):
            problems.append(f'in the zip but not in the manifest: {arc}')
    return problems


def same_bytes(a, b):
    if os.path.getsize(a) != os.path.getsize(b):
        return False
    with open(a, 'rb') as fa, open(b, 'rb') as fb:
        while True:
            x, y = fa.read(CHUNK), fb.read(CHUNK)
            if x != y:
                return False
            if not x:
                return True


def human(n):
    if n < 1024:
        return '1 byte' if n == 1 else f'{n:,} bytes'
    size = n
    for unit in ('KB', 'MB', 'GB', 'TB'):
        size /= 1024
        if size < 1024 or unit == 'TB':
            return f'{size:.1f} {unit} ({n:,} bytes)'


# ── commands ───────────────────────────────────────────────────────────────

def cmd_make(root, now=None):
    rules_file, fm = find_brain(root)
    brain = fm.get('brain') or os.path.basename(root.rstrip(os.sep))
    now = now or datetime.datetime.now()
    out_dir = os.path.join(root, OUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    stem = f'{safe_name(brain)}-backup-{now:%Y-%m-%d-%H%M}'
    zpath, n = os.path.join(out_dir, stem + '.zip'), 2
    while os.path.exists(zpath):
        zpath, n = os.path.join(out_dir, f'{stem}-{n}.zip'), n + 1
    top = safe_name(brain)
    files, empty_dirs, links, skipped = collect(root)
    lines, total = [], 0
    with zipfile.ZipFile(zpath, 'w', compression=zipfile.ZIP_DEFLATED, allowZip64=True,
                         strict_timestamps=False) as zf:
        for rel in files:
            full = os.path.join(root, rel)
            arc = f'{top}/{rel}'
            info = zipfile.ZipInfo.from_file(full, arc, strict_timestamps=False)
            info.compress_type = zipfile.ZIP_DEFLATED
            h, size = hashlib.sha256(), 0
            with open(full, 'rb') as src, zf.open(info, 'w', force_zip64=True) as dst:
                for block in iter(lambda: src.read(CHUNK), b''):
                    h.update(block)
                    size += len(block)
                    dst.write(block)
            lines.append(f'{h.hexdigest()}\t{size}\t{arc}')
            total += size
        for rel in empty_dirs:
            info = zipfile.ZipInfo(f'{top}/{rel}/', date_time=now.timetuple()[:6])
            info.external_attr = (0o40755 << 16) | 0x10      # a folder, readable by everyone
            zf.writestr(info, b'')
        made = now.strftime('%Y-%m-%d %H:%M')
        version = fm.get('template_version', '?')
        head = [f'# Backup of {brain}, made {made}, template version {version}',
                f'# Rules file: {rules_file}. {len(files)} files. Columns: sha256, bytes, path.']
        zf.writestr(MANIFEST, '\n'.join(head + lines) + '\n')
        zf.writestr(RESTORE, RESTORE_TEXT.format(brain=top, made=made, version=version, count=len(files)))
    problems = check_zip(zpath)
    rel_zip = os.path.relpath(zpath, root).replace(os.sep, '/')
    print(f'Backup made: {rel_zip}')
    print(f'Files: {len(files)} ({human(total)} before compression)'
          + ('. Includes .git, so the history is kept.' if any(f.startswith('.git/') for f in files) else ''))
    print(f'Zip size: {human(os.path.getsize(zpath))}')
    print(f'Zip SHA-256: {sha256_file(zpath)}')
    for why, (count, size) in sorted(skipped.items()):
        print(f'Left out: {why}: {count} file{"" if count == 1 else "s"}, {human(size)}')
    inner = [f for f in files if f.lower().endswith('.zip')]
    if inner:
        print(f'Zip files inside this backup: {len(inner)}. If any is an earlier backup, move it into '
              f'{OUT_DIR}/ and make the backup again, so backups stop carrying each other.')
        for rel in inner:
            print(f'  {rel} ({human(os.path.getsize(os.path.join(root, rel)))})')
    for rel in links:
        print(f'Not followed (a link to somewhere else): {rel}')
    if problems:
        print('Zip check: FAILED')
        for p in problems:
            print(f'  {p}')
        return 1
    print('Zip check: passed. Every file matches its checksum.')
    return 0


def cmd_check(zpath, against=None):
    if not os.path.isfile(zpath):
        raise CantRun(f'{zpath} does not exist')
    problems = check_zip(zpath)
    print(f'Zip: {zpath}')
    print(f'Zip size: {human(os.path.getsize(zpath))}')
    print(f'Zip SHA-256: {sha256_file(zpath)}')
    if against:
        if not os.path.isfile(against):
            raise CantRun(f'{against} does not exist')
        if same_bytes(zpath, against):
            print(f'Byte-for-byte: the same as {against}.')
        else:
            problems.append(f'not the same, byte for byte, as {against} '
                            f'({os.path.getsize(zpath):,} and {os.path.getsize(against):,} bytes)')
    if problems:
        print('Check: FAILED')
        for p in problems:
            print(f'  {p}')
        return 1
    print('Check: passed.')
    return 0


def cmd_restore_test(root, zpath):
    if not os.path.isfile(zpath):
        raise CantRun(f'{zpath} does not exist')
    find_brain(root)
    problems = check_zip(zpath)
    if problems:
        print('Restore test: the zip itself failed its check')
        for p in problems:
            print(f'  {p}')
        return 1
    tmp = tempfile.mkdtemp(prefix='llmwiki-restore-test-')
    try:
        with zipfile.ZipFile(zpath) as zf:
            tops = {i.filename.split('/', 1)[0] for i in zf.infolist() if '/' in i.filename}
            if len(tops) != 1:
                raise CantRun('the zip does not hold exactly one brain folder')
            for info in zf.infolist():
                parts = info.filename.split('/')
                if info.filename.startswith('/') or '..' in parts:
                    raise CantRun(f'unsafe path in the zip: {info.filename}')
            zf.extractall(tmp)
        restored = os.path.join(tmp, tops.pop())
        got = {nfc(f): f for f in collect(restored)[0]}
        live = {nfc(f): f for f in collect(root)[0]}
        missing = sorted(set(live) - set(got))
        extra = sorted(set(got) - set(live))
        changed = sorted(f for f in set(live) & set(got)
                         if not same_bytes(os.path.join(root, live[f]), os.path.join(restored, got[f])))
        print(f'Restore test: unzipped {len(got)} files and compared them with the brain as it is now.')
        if not (missing or extra or changed):
            print('Restore test: passed. Nothing missing, nothing extra, nothing different.')
            return 0
        for label, items in (('In the brain but not in the backup', missing),
                             ('In the backup but no longer in the brain', extra),
                             ('Different now from the backup (changed since, or damaged)', changed)):
            if items:
                print(f'{label}: {len(items)}')
                for f in items[:50]:
                    print(f'  {f}')
                if len(items) > 50:
                    print(f'  ...and {len(items) - 50} more')
        return 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Make, check and test-restore a backup of an LLM Wiki brain.')
    ap.add_argument('--vault', default=DEFAULT_VAULT, help="the brain's folder (default: the one this file is in)")
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('make', help='zip the brain into outputs/_backups/ and check the zip')
    c = sub.add_parser('check', help="check a backup zip against its manifest")
    c.add_argument('zip')
    c.add_argument('--against', help='a second copy that must match byte for byte')
    r = sub.add_parser('restore-test', help='unzip into a temporary folder and compare with the brain')
    r.add_argument('zip')
    args = ap.parse_args(argv)
    root = os.path.abspath(args.vault)
    try:
        if args.cmd == 'make':
            return cmd_make(root)
        if args.cmd == 'check':
            return cmd_check(args.zip, args.against)
        return cmd_restore_test(root, args.zip)
    except CantRun as e:
        print(f'Could not run: {e}', file=sys.stderr)
        return 2
    except OSError as e:
        print(f'Could not run: {e}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
