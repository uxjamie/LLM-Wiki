---
name: backup
description: Back up the {{BRAIN_NAME}} brain so it survives losing this computer. Applies only when working inside the {{BRAIN_NAME}} folder, an LLM Wiki brain. Use on "back up", "backup", "make a backup", "save a copy somewhere safe", "is my brain backed up", "set up backups", "change where backups go", or "restore from a backup". Syncs to the git remote when the brain has one. Otherwise zips the brain, checks the zip, puts it in cloud storage and checks the copy there.
---

# Backup

A brain is one folder on one computer. If that computer is lost, so is the brain. A backup is a copy somewhere else that could rebuild the brain on a new computer by itself. A backup only counts once it has been checked.

## Guard, first, always

Confirm you are inside the {{BRAIN_NAME}} brain: the folder's root holds the rules file (the file `CLAUDE.md` and `AGENTS.md` tell you to read first), its frontmatter carries `llm-wiki: rules` and `brain: "{{BRAIN_NAME}}"`, and `wiki/index.md` exists. If not, say this skill belongs to the {{BRAIN_NAME}} brain and stop.

Backup reads the whole folder and writes only to `outputs/_backups/`, the log, and the decisions log in `wiki/open-items.md`. It never changes a page or a source.

## What a backup holds

Everything the owner made or collected and everything the brain needs to run: the rules file, the adapters, `wiki/`, `raw/` with its assets, `skills/` with their tools and `extra_checks.py`, `templates/`, `scripts/`, `outputs/`, Obsidian's settings, and `.git` when the brain has one. It leaves out copies of things already in it and files that belong to one computer. The exact list is `LEFT_OUT` in `skills/backup/tools/backup.py`, and `make` reports what it left out each time.

Some things live in the AI app, not the folder: installed skills (when the frontmatter says `skills: installed`), a scheduled health check, connected apps. A backup can't hold them. The decisions log records each one, so a restore can set them up again.

## Where backups go

One decision in the decisions log says where: `Backups: <route>, to <destination>.` Read it first. If there is none, or the owner wants to change it, do *Set up* below.

The routes, in the order to offer them:

1. **Git remote.** The brain is a git repository (the rules file has a *Git* section) and its remote is on another computer: an `https://` or `git@` address, not a folder path. The history is already kept off this computer, so the backup is a sync. Git with no remote, or a remote that is a folder on this computer, counts as no git.
2. **Storage app.** A connected app that stores files (Google Drive, OneDrive, Dropbox, Box, or similar) and can upload one. Look for its tools before saying there is none. Some load only on request.
3. **Synced folder.** A folder on this computer that a storage service keeps in sync with the cloud, and that you can write to. Copying the zip there puts it in the cloud.
4. **Hand-off.** None of the above. The zip stays in `outputs/_backups/`, and the owner copies it somewhere off this computer: cloud storage, an external drive.

## Set up

When there is no backup decision, or the owner asks to set up backups or change where they go:

1. **Find what's available.** Check for a git remote, connected storage apps, and synced folders the owner names. A decision or note saying a route didn't work is history, not a fact about today. Try the route again before ruling it out.
2. **Offer the routes** that are available, in the order above, and let the owner choose. For a storage app or synced folder, ask which folder.
3. **Check the destination is private.** Backups hold every page, including pages about the owner and people pages. If the storage app shows sharing, check that only the owner can open the folder. If others can, say who and ask before using it.
4. **Confidential material.** If the rules file has a *Confidentiality* section, the brain holds an employer's or client's material. Ask the owner to confirm that material is allowed at the destination. Storage from the same employer usually is. Personal storage often isn't.
5. **Run the first backup with the full check** (below).
6. **Record the decision** once it passes: the route, the destination (a folder name, or the remote's address without any password or token), and that the first backup passed the full check. If an earlier backup decision exists, retire it as the rules file's *Session protocol* says, naming the new one.

## Back up: git remote

1. Say what the sync will carry: changes not yet committed, commits not yet pushed. Name any files `.gitignore` leaves out beyond the template's own list, because the remote won't have them. Offer to stop ignoring them, or to make a zip as well.
2. Sync as the adapter's *Git* section describes, with the message `backup: <what changed since the last sync>`. Asking for a backup is the owner's trigger for this sync, and for no other.
3. Confirm the remote has the new commit. Log it (below).

## Back up: zip routes

1. **Make the zip.** From the brain's root: `python3 -B skills/backup/tools/backup.py make`. It writes `outputs/_backups/<brain>-backup-YYYY-MM-DD-HHMM.zip`, holding the brain in a folder named after it, a `RESTORE.txt` note and a manifest with a checksum for every file. It then checks the zip. Stop if that check fails. If `make` names zip files inside the backup, stop and show the owner: an earlier backup made by hand would ride along in every backup from now on. Offer to move each one that is a backup into `outputs/_backups/`, which backups leave out, then make the zip again. Leave a zip that is a source or a deliverable where it is.
2. **Put it at the destination.**
   - **Storage app:** upload the zip to the folder in the decision, with the app's own tool. Keep the file name.
   - **Synced folder:** copy the zip into it.
   - **Hand-off:** tell the owner the zip's full path on this computer and ask them to copy it somewhere off this computer. Wait for them to say it's done.
3. **Check the copy at the destination.**
   - **Full check:** on the first backup, after the destination changes, and whenever the owner asks. Get the copy back from the destination into `outputs/_backups/`, then run `python3 -B skills/backup/tools/backup.py check <copy> --against <zip>`. It must report the two the same byte for byte. Then run `python3 -B skills/backup/tools/backup.py restore-test <copy>`. It unzips into a temporary folder outside the brain and compares the result with the brain. Run it before writing the log entry, so nothing has changed since the zip was made. It must report nothing missing, extra or different.
   - **Quick check:** every other time. The destination's copy must have the same name and the same size in bytes as the local zip. For a synced folder, run `check <copy> --against <zip>`, which is cheap there.
   - **Hand-off:** ask the owner to confirm the copy's size matches the local zip.
4. **Remove the local copies** once the check passes: the zip and any copy fetched back for the full check. The destination keeps the history. If this folder refuses deletes, ask the owner for permission to delete in this folder, if the app offers a way, then delete. If it doesn't, or the owner says no, move them into `outputs/_to_delete/` and say so. A full zip lands there with every backup, so each report says how much is waiting.
5. **Log it** (below).

If any step fails, say what failed, keep the local zip, log the failure, and don't tell the owner the brain is backed up.

## Log and report

Log each run: `## [YYYY-MM-DD] backup | <route> to <destination>: <file name or commit>, <files>, <size>, <full or quick> check passed`. A failed run: `## [YYYY-MM-DD] backup | Failed at <step>: <what happened>`.

Then tell the owner in two or three sentences: where the backup is, how big, which check passed, and anything left out that they might expect to be in it. If `make` reported files waiting in `outputs/_to_delete/`, say how many and how big, and offer to clear them once deletes are allowed. Earlier backups stay at the destination. Removing old ones there is the owner's call.

## Restore

When the owner needs to rebuild the brain, or asks how:

1. **From a zip:** get the newest backup from the destination and unzip it. Inside are the brain's folder, `RESTORE.txt` and the manifest. Move the brain's folder to where it should live and open it in the AI app. Run `python3 -B skills/backup/tools/backup.py check <zip>` on the zip first if Python is available.
2. **From a git remote:** get a fresh copy of the repository from the remote into a new folder, as the adapter's *Git* section describes.
3. **Set up again what the folder can't hold.** Read the decisions log and go through each item with the owner: installed skills (the newest files for them may be in `outputs/skill-updates/`), the scheduled health check, connected apps, and the backup destination.
4. **Run lint** to confirm the restored brain is whole. Log it as `backup | Restored from <file name or commit>`.

## Without Python

If Python is not available, do the same steps with the tools you have: zip the folder leaving out what `LEFT_OUT` in `backup.py` lists, open the zip to confirm it reads, compare file counts and sizes, and say plainly which checks you couldn't run.

## Reminders

- A backup counts only once its copy at the destination has been checked.
- Backups go only where the decision says. Never send the brain anywhere else.
- The full rules are in the rules file.
