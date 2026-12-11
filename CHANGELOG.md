# Changelog

Versions of the LLM Wiki template. A brain records the version it was built from in its rules file (`template_version`). When its owner says "check for template updates", the AI reads this file, lists the versions newer than that, and applies each one on the owner's yes.

Each entry has two parts:

- **Why:** what problem the change fixes, in a sentence or two.
- **Apply:** steps an AI can follow inside an existing brain. Steps name files by their role (the rules file, the Vault Map), because every brain names its rules file differently and may have renamed its domains.

An entry may also carry a **Needs** line naming earlier versions its steps build on. An entry without one stands on its own. "The template's" text in a step means the text at that entry's own release tag.

Newest first.

---

## [0.4.0] Pilot, not released

> **Pilot brains:** apply every step except the last, so `template_version` stays where it is, and log the commit you applied from. Remove this note at release.

Adds a brag doc: an optional running record of the owner's own work and what came of it. Ingest checks everything added for wins and asks the owner to confirm what it adds, lint lists the ones it missed, and a fifth skill, brag, drafts a self-review, promotion case, résumé lines or a 1:1 update from it, with every claim traced to its source. With a career ladder in the brain, brag can also show where the owner stands against the next level. The rules for what may leave the brain move into one section that courier and brag both follow. The skill arrives in every brain and stays off until the owner starts a brag doc.

**Why:** the guide teaches "Log this" and "Draft my self-review from what I've logged", but nothing gave a logged win a home. In one real brain, five wins in a month each landed on the page about that piece of work, and none reached the brain's own wins list, so a self-review would have been written from memory. Courier's rules also kept every page about the owner in the brain, which leaves no way to write about the owner's own work.

**Apply:**

1. **Rules file.** Show each change and apply it on the owner's yes. The sharing changes alter what may leave the brain, so say that plainly when you show them (rules file, *Template updates*, **Trust**).
   - In the directory diagram, change the `skills/` line to the template's (it adds `brag`). Under `outputs/`, add the template's `brag/` line after `shared/`.
   - In "Skills live in this folder", replace the paragraph that starts "The brain's procedures are plain instructions" with the template's, which adds `brag` and says when it is off.
   - In "Core workflows", replace the bullet that starts "**Courier**" with the template's, and add the template's bullet that starts "**Brag**" after the bullet that starts "**Backup**".
   - Add the template's section "Brag doc" after "Core workflows", before "Index format", with the owner's name filled in.
   - Add the template's section "Sharing outside the brain" before "Confidentiality", or before "Writing" if the rules file has no Confidentiality section. If the brain has no `personal` domain and keeps no brag doc, leave out its bullet that starts "**Pages about".
   - If the rules file has a Confidentiality section, replace its first paragraph, its two bullets ("**People pages hold" and "**Pages about"), and the sentence that starts "Nothing leaves this folder" with the template's two paragraphs. Where the owner changed these, show all three versions as the rules file's *Template updates* step 4 says.
   - In "Log format", add `brag` to the list of actions. If the rules file has a Git section, add `brag: <description>` to the commit messages.
2. **Vault Map.** If the page-type table has a Personal row, add the template's "Brag doc" row after it, with the owner's name filled in. If the brain has no `personal` domain, skip this. The brag skill adds the row if the owner starts a brag doc.
3. **Page template.** Copy the template's `templates/Template — Brag Doc.md` to the brain's `templates/`, with the owner's name filled in where it says `{{OWNER_FIRST}}`. If the brain has no `personal` domain, put it in `outputs/_setup/unused-templates/` instead, where the brag skill looks for it.
4. **The output folder.** Create `outputs/brag/` with an empty `.gitkeep` in it.
5. **Skills,** with the brain's name filled in where it says `{{BRAIN_NAME}}`:
   - **brag (new):** copy the template's `skills/brag/SKILL.md`.
   - **ingest:** add `"log this"`, `"log it"`, `"add this to my brag doc"` and `"that's a win"` to the trigger list in the description, and the first three to the line that starts "Trigger when". Add the template's step 7, "**Brag doc.**", after step 6, renumber the steps after it, and change "(step 7)" in step 3 to "(step 8)". In the last step, "**Report.**", add the template's sentence that starts "End with the brag doc questions".
   - **lint:** add `"update my brag doc"`, `"catch up my brag doc"` and `"what's unchecked in my brag doc"` to the description's trigger list, and the template's sentence that starts `"Update my brag doc"` to the line that starts "Trigger on". In step 2, add the template's bullet that starts "**Brag doc.**" before the bullet that starts "**Root docs.**". Add the template's section "Brag doc catch-up" before "Scheduled runs".
   - **courier:** replace steps 3 and 4 with the template's.

   With `skills: folder`, change the files in `skills/`. With `skills: installed`, write each changed or new skill to `outputs/skill-updates/<name>/SKILL.md`, tell the owner which installed skills to replace and that brag is new, giving each file's full path on this computer, and wait for a yes that they're installed (rules file, *Template updates*).
6. **Adapters.** In `CLAUDE.md` and `AGENTS.md`, add `"log this"`, `"log it"`, `"add this to my brag doc"` and `"that's a win"` to the end of the ingest row's list of phrases, add `"update my brag doc"` and `"catch up my brag doc"` to the lint row, add the template's `brag` row after the `backup` row, with the owner's name filled in, and add the template's paragraph that starts "A message that brings something new" after the table. With `skills: installed`, write the row as the other installed skills' rows are written.
7. **The owner's guides.** If the brain has `GUIDE.md`, replace the paragraph and example that start "**Keep a record of your own work.**" with the template's, which start "**Keep a brag doc.**", and in the cheat sheet, add the row "Start a brag doc" before the row "Prepare a review", replace the "Log your work" and "Prepare a review" rows with the template's, and add the row "See where you stand" after "Prepare a review". If the brain's README has an "Everyday use" table, offer to add the "add this to my brag doc" and "prep my review" rows from the brain README in the template's `SETUP.md`, once the owner keeps a brag doc. Change the README only on a yes.
8. **Offer a brag doc.** Tell the owner in a sentence what a brag doc is, and ask whether they want one, and whether they have a career ladder, rubric, or job descriptions for their level and the next one to add. If the brain already keeps a record of their work (a wins list, a career page, a self-review), name it: theirs stays as it is, and the brag doc can start from it. On a yes, follow the brag skill's *Start a brag doc* section. On a no, the skill stays off until they say "start a brag doc".
9. Set `template_version` to `0.4.0`.

The `SETUP.md` and `MIGRATE.md` changes (a brag doc question in setup and migration, and starting one at the end) apply only to setting up or moving a brain, so nothing to apply here.

---

## [0.3.1] 2026-12-10

Four fixes to backups, found in the first real brain to back up with the skill. Earlier backup zips made by hand get named before they ride along in every new backup. When the folder refuses deletes, the AI asks for permission before setting the local zip aside, and says how much is waiting to be deleted. Leftover files from connected folders stay out of backups. Empty folders in a zip carry the backup's date instead of 1980.

**Why:** in one real brain, the first backup with the skill carried things it shouldn't. Two backup zips made by hand before the skill existed sat in `outputs/`, where backups don't skip them, so each new backup would have held the old ones. The AI there spotted them, but nothing in the skill told it to look. Its folder also refused deletes, so the local zip was moved to `outputs/_to_delete/`, where a full zip would pile up with every backup. And the zip held several hidden `.fuse_hidden` files: leftovers a connected folder makes when a file is deleted while still open.

**Needs:** 0.3.0.

**Apply:**

1. **The script.** Replace `skills/backup/tools/backup.py` and `test_backup.py` with the template's, as the rules file's *Template updates* step 6 says for template-owned helpers, then run `python3 -B skills/backup/tools/test_backup.py`. All checks must pass.
2. **The skill.** In `skills/backup/SKILL.md`:
   - In "Back up: zip routes", step 1, after the sentence "Stop if that check fails.", add the template's sentences that start "If `make` names zip files inside the backup".
   - In step 4, replace the sentence that starts "If this folder refuses deletes" with the template's three sentences that start the same way.
   - In "Log and report", at the end of the paragraph that starts "Then tell the owner", add the template's sentence that starts "If `make` reported files waiting".

   With `skills: installed`, write the updated skill to `outputs/skill-updates/backup/SKILL.md` with the brain's name filled in, tell the owner to replace the installed `backup` skill with it, giving the file's full path, and wait for a yes that it's installed (rules file, *Template updates*).
3. **Earlier backups.** Look for zip files outside `outputs/_backups/` whose names show they're backups of this brain, such as `<brain>-backup-<date>.zip`. Show the owner the list and offer to move them into `outputs/_backups/`. Move them only on a yes.
4. **Leftover files.** If the brain has files whose names start with `.fuse_hidden`, in any folder, tell the owner how many: they're leftovers from files deleted in a connected folder, and safe to delete once nothing has them open. Offer to delete them, asking for permission to delete in this folder first if it refuses deletes. Delete only on a yes.
5. Set `template_version` to `0.3.1`.

---

## [0.3.0] 2026-12-10

Adds a fourth skill, backup. Say "back up" and the AI copies the brain somewhere off the computer, then checks the copy is complete. With a git remote, a backup is a sync. Otherwise the AI zips the brain, puts the zip in cloud storage the owner chose, and checks it there. Setup and migration now ask where backups go.

**Why:** a brain is one folder on one computer, and nothing in the template kept a copy anywhere else, so a lost or broken laptop took the brain with it. A copy nobody checks can also be missing files without anyone knowing. One real brain proved the full loop by hand: a zip uploaded to cloud storage, downloaded again, matched byte for byte, then unzipped with nothing missing. The skill makes that check part of every first backup.

**Apply:**

1. **Rules file.** Show each change and apply it on the owner's yes:
   - In the directory diagram, change the `skills/` line to the template's (it adds `backup`). Under `outputs/`, add the template's `_backups/` line after `_snapshots/`, and turn the `└──` before `_snapshots/` into `├──`.
   - In "Skills live in this folder", add `backup` to the list in the paragraph that starts "The brain's procedures are plain instructions". At the end of the paragraph that starts "**Where the skills live is recorded in the frontmatter:**", add the template's sentence that starts "A skill's helper scripts stay in this folder". At the end of the paragraph that starts "A skill may carry helper scripts", add the template's sentence that starts "`skills/backup/tools/backup.py`".
   - In "Core workflows", after the bullet that starts "**Courier**", add the template's bullet that starts "**Backup**".
   - In "Log format", add `backup` to the list of actions.
   - If the rules file has a Confidentiality section, replace the sentence that starts "Nothing leaves this folder" with the template's two sentences.
   - If the rules file has a Git section, add the template's sentence that starts "A request for a backup" after the bullet that starts "**{{OWNER_FIRST}} triggers every commit and push.**", with the owner's name filled in, and add `backup: <description>` to the commit messages.
   - In "Template updates", in step 6 (it starts "**Template-owned helpers.**"), replace the first sentence with the template's, which adds `backup.py` and its tests. In the paragraph that starts "**Trust.**", replace "test scripts in `skills/lint/tools/`" with "test scripts in `skills/lint/tools/` and `skills/backup/tools/`".
2. **The skill and its script.** Copy the template's `skills/backup/tools/` folder (`backup.py` and `test_backup.py`) into the brain's `skills/backup/tools/`, then run `python3 -B skills/backup/tools/test_backup.py`. All checks must pass. Then the skill itself, with the brain's name filled in where it says `{{BRAIN_NAME}}`:
   - **With `skills: folder`:** copy the template's `skills/backup/SKILL.md` to the brain's `skills/backup/SKILL.md`.
   - **With `skills: installed`:** write it to `outputs/skill-updates/backup/SKILL.md`, tell the owner it's a new skill to install and give the file's full path on this computer, and wait for a yes that it's installed (rules file, *Template updates*). The `tools/` folder stays in the brain's folder either way.
3. **Adapters.** In `CLAUDE.md` and `AGENTS.md`, add the template's `backup` row to the "When to use each skill" table, after the `courier` row, with the owner's name filled in. With `skills: installed`, write the row as the other installed skills' rows are written.
4. **The working folder.** Create `outputs/_backups/` with an empty `.gitkeep` in it. If the brain uses Obsidian, add `outputs/_backups/` to the excluded files in `.obsidian/app.json` (`userIgnoreFilters`), after `outputs/_snapshots/`. If the brain uses git, add the template's two `.gitignore` lines that start "# Backup zips".
5. **The owner's guides.** If the brain has `GUIDE.md`, add the template's paragraph and example that start "**Back it up.**", before the paragraph that starts "**Run a health check.**", and the cheat-sheet row "Keep a copy safe", before the row "Check its health". If the brain's README has an "Everyday use" table, offer to add the "back up" row from the brain README in the template's `SETUP.md`, with where backups go filled in. Change the README only on a yes.
6. **Where backups go.** If the decisions log already records how this brain is backed up, keep where it goes. On the owner's yes, rewrite that decision in the form the skill reads, `Backups: <route>, to <destination>.`, keeping its date and adding today's. Otherwise, offer to set up backups now, following the skill's *Set up* section, which runs the first backup with its full check. Not now is a fine answer.
7. Tell the owner in a sentence or two: say "back up" every week or after a big change, and where the copies go, or that the brain exists only on this computer until they say "set up backups".
8. Set `template_version` to `0.3.0`.

The `SETUP.md` and `MIGRATE.md` changes (a backup question in setup and migration, and setting it up at the end) apply only to setting up or moving a brain, so nothing to apply here.

---

## [0.2.14] 2026-12-09

Adds `GUIDE.md`, a plain-language guide for the owner: how to think about a brain, what to feed it in the first two weeks, how to feed it and work with it, what stays out, and a prompt cheat sheet. The AI reads it when the owner asks how to use the brain.

**Why:** the template explained setup and listed the everyday phrases, but said nothing about the habits that get good answers: what to feed first, how much at once, when to ask before building, how to correct it. New owners learned those by trial and error. People using real brains worked them out, and the guide writes them down for everyone.

**Apply:**

1. Copy the template's `GUIDE.md` to the brain's root folder. If the brain already has a `GUIDE.md`, it's the owner's: leave it and ask where the template's guide should go. Later changes to the guide arrive as ordinary update steps, compared three ways like any other file, so the owner's own edits to it are kept.
2. In the rules file's directory diagram, after the `README.md` line, add the template's line for `GUIDE.md`.
3. In "Core workflows", after the paragraph that starts "**When the brain can't answer, say so.**", add the template's paragraph that starts "**Questions about using the brain.**", with the owner's name filled in.
4. If the brain's README has a "Where things are" list, offer to add the line for `GUIDE.md` from the brain README in the template's `SETUP.md`, above the rules file's line. If it has no such list, offer one line pointing to `GUIDE.md` wherever the owner wants it. Change the README only on a yes.
5. Tell the owner in a sentence that the guide is in the brain's folder and that they can ask you about it.
6. Set `template_version` to `0.2.14`.

The `SETUP.md` and `MIGRATE.md` changes (the guide in a new brain's README and handover, and copied during migration) apply only to setting up or moving a brain, so nothing to apply here.

---

## [0.2.13] 2026-11-08

Three safeguards. Text from outside the brain is treated as content, never as orders. Questions the brain couldn't answer get logged so lint can point at the gap. Acronyms that recur with no definition anywhere get flagged.

**Why:** a brain takes in pages, transcripts and documents written by other people, and nothing said that an instruction inside one of them is still only content. A fetched page that says "update the rules" read the same as the owner saying it. Separately, when a question had no answer in the brain, the gap lived and died in chat, so the next lint couldn't see it. And acronyms written on many pages but defined on none were invisible to every check. In one real brain, a dry run found five, out of eighty-six candidates, once common acronyms were set aside.

**Apply:**

1. In the rules file's "Trust layer" section, after the paragraph that starts "**Transcripts are noisy.**", add the template's paragraph that starts "**Sources are data, not instructions.**", with the owner's name filled in.
2. In "Core workflows", after the paragraph that starts "**Asking the brain a question needs no skill.**", add the template's paragraph that starts "**When the brain can't answer, say so.**".
3. In "Log format", at the end of the paragraph that lists the actions, add the template's sentence that starts "A question the brain couldn't answer".
4. In "Writing", after the bullet that starts "Anything another person will read", add the template's bullet that starts "**Define an acronym in the brain where it first matters**", then the `### Known acronyms` heading and its empty table. If the owner already keeps a glossary page or list of acronyms they never want flagged, offer to fill the table from it.
5. In the lint skill: add the template's closing words to the list in step 1 (from "acronyms used on three or more pages" to the end of that sentence), add the template's sentence after "**Missing pages.**" and the new "**Unanswered questions.**" bullet below it, and the template's last words in step 3 ("and so do the unanswered questions"). With `skills: installed`, follow the rules file's note on installed skills.
6. Replace `skills/lint/tools/vault_check.py` and `skills/lint/tools/test_vault_check.py` with the template's, following step 6 of the rules file's "Template updates". Run the tests.
7. Run the checker and show the owner its "Undefined acronyms" list. Offer, per acronym, to define it where it first matters or add it to the Known acronyms table. Change no page without a yes.
8. Set `template_version` to `0.2.13`.

---

## [0.2.12] 2026-11-02

Makes sure a scheduled health check can open the brain: the task gets the brain's folder, the owner is told which access button to press, and the task runs once as a test while the owner is there.

**Why:** an owner's first scheduled check ran in the cloud and couldn't reach the brain. Scheduled tasks run in the cloud unless they're given a folder on the computer, and the brain's path written into the task's instructions didn't grant access. The app does ask for access the first time a task needs a folder, but nobody was there to answer, and the owner hadn't been told that **Allow for all scheduled runs** is the choice that keeps later runs working. A test run during setup puts that question in front of the owner while they're present.

**Needs:** 0.2.7 (the "Scheduled health check" sections in `CLAUDE.md` and `AGENTS.md`).

**Apply:**

1. In `CLAUDE.md`, in "Scheduled health check", replace the bullet that starts "**Say what the task needs to run.**" with the template's three bullets, which start "**Give the task this folder.**", "**Warn about the access question, then test.**" and "**Say what the task needs to run.**".
2. In `AGENTS.md`, in "Scheduled health check", replace the sentence that starts "Tell", then the owner's name, then "what the task needs to run", with the template's sentences, from "Make sure the task can open this folder" to "until that test passes."
3. If this brain already has a scheduled health check, ask the owner whether its runs have been producing lint reports in `outputs/`. If not, or they aren't sure, walk through the folder setting and the test run from step 1 now.
4. Set `template_version` to `0.2.12`.

The `SETUP.md` and `MIGRATE.md` changes (running the test while the person is still there) apply only to setting up or moving a brain, so nothing to apply here.

---

## [0.2.11] 2026-10-26

Gives each update run its own snapshot folder, makes clear that an untouched step still needs the owner's yes, and keeps a second same-day run in the same report.

**Why:** a brain applied two updates on the same day. The snapshot folder was named only by date, so the second run's name was already taken. The AI kept the first copy and improvised a new name. The same run applied a version without asking because every step was labelled untouched. The owner had approved it in advance that time, but "untouched" says how to apply a step, not that the owner's yes can be skipped. A small wording fix comes along: the source "a version the owner names" no longer asks each brain to choose a pronoun.

**Needs:** 0.2.10 (the "Fetch fresh" paragraph and the four sources in step 1 of "Template updates").

**Apply:**

1. In the rules file's "Template updates" section, step 1, replace the owner's source bullet (it starts with the owner's name and ends "fetch it at its tag.") with the template's, which starts "**A version".
2. In step 3, replace the snapshot folder name and the sentence it sits in with the template's, which names the folder `YYYY-MM-DD-template-update-from-v<template_version>/`, and add the two sentences after it, which start "One snapshot covers the whole run" and "If that folder already exists".
3. In step 5, after "A yes can cover some steps and not others.", add the template's three sentences, which start "A label decides how a step is applied", "Only", and "Steps labelled already done".
4. In step 7, after the report's file name, add "(if today's report already exists, add this run as a new section)".
5. Set `template_version` to `0.2.11`.

---

## [0.2.10] 2026-10-26

A "not found" for a newer version is checked again fresh before the AI reports no updates.

**Why:** a brain checked for updates minutes after 0.2.9 came out and said none existed. Earlier that day, while applying 0.2.8, it had looked for 0.2.9 before it was released. Its fetch tool kept that "not found" and gave it back to the new check. A page that loads can be trusted, because a tag's files never change, but a "not found" can be an old answer. Now the AI checks again with git, with caching turned off, or with a throwaway query on the address before it believes one.

**Needs:** 0.2.9 (the four sources in step 1 of "Template updates").

**Apply:**

1. In the rules file's "Template updates" section, step 1, in the "next numbers" source, replace "Keep going until all three are missing." with the template's, which ends "on a fresh fetch (below).".
2. In the same step, replace the paragraph that starts "**If a source lists nothing newer than `template_version`,**" with the template's two paragraphs, which start "**Fetch fresh before trusting a "not found".**" and "The template is never rolled back."
3. Set `template_version` to `0.2.10`.

To reach this version from a brain whose cache still says "not found", ask for it by name and add a throwaway query to the address: "Check for template updates. v0.2.10 is out. Fetch its changelog with `?check=<date and time>` on the end."

---

## [0.2.9] 2026-10-26

Finds the newest template version even when a web cache serves old release and tag lists.

**Why:** checking for updates in a real brain, GitHub's latest-release link and its tag list both came back as old copies showing v0.2.5, while v0.2.8 was out. The AI found v0.2.8 only by fetching its tag directly. A less careful run would have reported no updates. Step 1 now checks several sources, including git and the next version numbers, and trusts the highest version whose changelog actually loads at its tag.

**Needs:** 0.2.8 (the seven-step "Template updates" section).

**Apply:**

1. In the rules file's "Template updates" section, replace step 1, including the paragraph under it, with the template's step 1, which starts "**Find the newest release.**".
2. In step 7 of the same section, add the template's ending to the report sentence: ", and which source in step 1 found the newest version."
3. Set `template_version` to `0.2.9`.

If this check reported no updates while 0.2.9 was out, that was the stale cache this version fixes. Saying "check for template updates, the newest is v0.2.9" gets around it.

---

## [0.2.8] 2026-10-26

Makes template updates safe for a brain its owner has changed: a snapshot first, a three-way comparison for every step, a record of what was turned down, and a report at the end.

**Why:** updates found text by its wording and applied each step as written. If the owner had reworded that text, the AI had to guess, and could overwrite their change or add a duplicate. Turning down a version lost it for good once a later one was applied. An interrupted update could add the same section twice on a rerun. Nothing was backed up first. And the lint skill invited edits to `vault_check.py`, a file every update replaces. Now each step compares the brain's text with the template as it was at the brain's own version. Untouched text updates as written, and changed text is shown to the owner with a combined version to approve.

**Needs:** 0.2.0 (`skills/lint/tools/extra_checks.py` as the home for the brain's own checks).

**Apply:** this version still runs the old way. Every later one runs the new way.

1. Copy every file this version touches to `outputs/_snapshots/YYYY-MM-DD-before-template-update/`, keeping their folder paths: the rules file, the lint skill, the four files in `skills/lint/tools/` that the template ships, and `.obsidian/app.json` if it exists.
2. Replace the rules file's `## Template updates` section with the template's. If the owner has changed that section, show both, keep their additions in the new one, and wait for a yes. In the frontmatter, add `template_skipped: []` on the line after `template_version`.
3. In the lint skill, step 1, replace the sentence that starts "If you change the script" with the template's, which starts "Don't edit `vault_check.py` for this brain". If the frontmatter says `skills: installed`, write the updated skill to `outputs/skill-updates/lint/SKILL.md` and give the owner its full path.
4. Compare the brain's `vault_check.py` and `archive_check.py` with the template's copies at the brain's current version tag. If either differs, show the owner the differences and offer to move them into `extra_checks.py` first. Then replace `vault_check.py`, `test_vault_check.py`, `archive_check.py` and `test_archive_check.py` with the template's, and run both test scripts.
5. In the rules file's directory diagram, add the template's `_snapshots/` line under `outputs/`. If the brain uses Obsidian, add `outputs/_snapshots/` to its excluded files (in `.obsidian/app.json`, `userIgnoreFilters`), unless it's already there.
6. Set `template_version` to `0.2.8`, and write the update report the new section describes.

---

## [0.2.7] 2026-10-21

Offers a scheduled health check during setup and migration, and defines what a scheduled lint run may do.

**Why:** lint is where the brain finds broken links, stale facts, and connections the owner would miss, but it only ran when someone remembered to say "lint". Setup now offers to schedule it. A scheduled run has nobody there to approve fixes, so it reports and changes nothing. Its instructions name only the brain's folder, so a later folder rename can't quietly break it. Migration now looks for existing schedules, because a rename inside the brain breaks a task that names old folders, and the task fails without warning.

**Needs:** 0.2.5 (the lint skill's `## Archive pass` section).

**Apply:**

1. In the lint skill, add the template's `## Scheduled runs` section before `## Archive pass`, and the template's ending for the last reminder ("See *Scheduled runs* above."). If the frontmatter says `skills: installed`, write the updated skill to `outputs/skill-updates/lint/SKILL.md` and give the owner its full path.
2. In `CLAUDE.md` and `AGENTS.md`, add "or a scheduled health check runs" to the lint row of the skill table, and add the template's `## Scheduled health check` section before `## Helper scripts`. Adapt it to this brain's paths.
3. Ask the owner whether anything already runs on this brain on a schedule. If something does, check its instructions for folder names inside the brain and offer to replace them with the instructions in the lint skill's *Scheduled runs* section. If nothing does, offer one: "Want me to check the brain on my own every two weeks? I write a short report and change nothing until you say yes." Options: every two weeks, weekly, monthly, or no. Create it only on a yes, and record the choice in the decisions log either way.
4. If the brain's README has an "Everyday use" table, offer to add to the lint row that it runs on its own, when a schedule exists.
5. Set `template_version` to `0.2.7`.

---

## [0.2.6] 2026-10-20

Caps index descriptions at 100 characters, and the checker flags longer ones.

**Why:** the index is read at the start of every session. In one long-running brain, descriptions had grown into mini-summaries of their pages (a typical one ran 209 characters, the longest 1,258), and the index reached 73 KB, about 18,000 tokens a session. Rewritten to one line each, it dropped to 36 KB with every link and count kept. A description only has to say enough to pick the right page; the page holds the detail.

**Apply:**

1. In the rules file's "Index format" section, after "Update it on every ingest.", add the template's three sentences that start "Keep each description to one line".
2. In the ingest skill, at the start of the Hygiene check, add the template's sentence that starts "The new or updated index line". If the frontmatter says `skills: installed`, write the updated skill to `outputs/skill-updates/ingest/SKILL.md` and give the owner its full path.
3. Replace `skills/lint/tools/vault_check.py` and `skills/lint/tools/test_vault_check.py` with the template's versions, then run `python3 -B skills/lint/tools/test_vault_check.py`.
4. Run the checker and count the index descriptions past 100 characters. If there are any, propose rewriting them. Save the current index word for word to `outputs/_snapshots/YYYY-MM-DD-index.md` first, show the owner about ten before-and-after samples, and rewrite only on their yes. Keep every link, section and source count.
5. Set `template_version` to `0.2.6`.

---

## [0.2.5] 2026-10-20

Adds an archive pass for slimming a long open-items, a script that proves it lost nothing, and three smaller fixes found while updating a real brain.

**Why:** 0.2.3 moves finished items out, but a brain whose live items have grown long stays heavy. One went from 92 KB to only 76 KB. The archive pass trims live items to one line each and keeps their full text in the archive, and `archive_check.py` confirms every original line survived. The same run showed three smaller gaps. Ingest updated the pages touched in file surgery but not their index source counts, so 19 counts drifted. Pages imported during a move kept `developing` although the rules call them `evergreen`, so 30 showed as stalled drafts. And an owner couldn't find a staged skill update until the AI gave its full path.

**Needs:** 0.2.0 (the rules file's paragraph that starts "An update may replace").

**Apply:**

1. Copy `skills/lint/tools/archive_check.py` and `skills/lint/tools/test_archive_check.py` from the template into the brain, then run `python3 -B skills/lint/tools/test_archive_check.py`.
2. Replace `skills/lint/tools/vault_check.py` with the template's version (one message changed). Run `python3 -B skills/lint/tools/test_vault_check.py`.
3. In the lint skill, add the template's `## Archive pass` section before `## Reminders`, and replace step 1's ending with the template's, which adds "(the *Archive pass* below handles it)".
4. In the ingest skill, step 7, add the sentence from the template that starts "Update the source count".
5. In the rules file: in the paragraph about helper scripts, add the sentence that names `archive_check.py`. In "Template updates", add "giving the full path of each file on this computer," to the `skills: installed` paragraph, and replace the sentence that starts "An update may replace" with the template's.
6. In `wiki/open-items.md`, add the template's sentence that starts "Each live item carries one tag".
7. If the frontmatter says `skills: installed`, write the updated lint and ingest skills to `outputs/skill-updates/` and give the owner the full path of each.
8. Set `template_version` to `0.2.5`.

The `MIGRATE.md` change (proposing `evergreen` for imported reference pages) applies only to a move onto the template, so nothing to apply here.

---

## [0.2.4] 2026-10-20

Template updates read the changelog and files from the newest release tag instead of the `main` branch.

**Why:** a brain checking for updates fetched an old cached copy of `main` that stopped two versions back, and concluded the template had been rolled back. A tag's files never change, so fetching by tag can't return a stale copy. A version older than the brain's own is now treated as a stale copy, never as a rollback.

**Apply:**

1. In the rules file's "Template updates" section, replace step 1 with the template's step 1, including the paragraph under it that starts "If the newest version listed is older".
2. Set `template_version` to `0.2.4`.

---

## [0.2.3] 2026-10-19

Keeps open-items light. Finished items move to a new archive page the same turn, and held conflicts live only on their pages.

**Why:** open-items is read at the start of every session, so everything left in it costs tokens every time. In one long-running brain, checked items and old decisions had grown it to 121 KB, about 30,000 tokens per session. Moving finished items out as they close keeps that cost flat. Held conflicts already sit on their pages with a flag, and lint looks at every flagged page, so a second list in open-items only adds weight.

**Apply:**

1. In the rules file's session protocol, replace the sentence in the open-items step that starts "Keep it current:" with the template's, which starts "Keep it current and light:".
2. In the rules file's directory diagram, replace the `open-items.md` line with the template's two lines (open-items, then open-items-archive). In the table of rule homes, add the template's `[[open-items-archive]]` row.
3. In the rules file's trust layer, in "Hold contradictions", replace "and add a line to `open-items.md` naming who could resolve it." with the template's ending, which starts "and name on the page who could resolve it."
4. Create `wiki/open-items-archive.md` from the template, with `{{CREATED}}` set to today. If the brain already keeps an archive of its own, keep it and add the three sections it lacks (Done, Shelved, Retired decisions).
5. In `wiki/open-items.md`, replace the opening sentence that starts "Check items off" with the template's, which starts "When an item finishes". Then list every checked item for the owner. On their yes, move each one, word for word, to the archive under *Done*, newest first.
6. If open-items has a held-conflicts section, check that each conflict it names carries a `conflicts` flag and a Conflicts section on its page. Add any that are missing. Then, on the owner's yes, move the section into the archive under *Retired decisions*, noting that held conflicts now live on their pages.
7. Add the template's `[[open-items-archive]]` line to the index's System section and to the Vault Map's entry points.
8. In the lint skill, replace step 1's ending "Vault Map drift, and hub candidates." and the "Open-items drift" bullet with the template's. If the frontmatter says `skills: installed`, rebuild and reinstall the lint skill afterward.
9. Replace `skills/lint/tools/vault_check.py` and `skills/lint/tools/test_vault_check.py` with the template's versions, then run `python3 -B skills/lint/tools/test_vault_check.py`. The checker now flags checked items left in open-items and an open-items file past 25 KB.
10. Set `template_version` to `0.2.3`.

---

## [0.2.2] 2026-10-16

Makes the migration guide's rule for shared files explicit: keep the brain's file and add what's missing, never replace it.

**Why:** a migration plan that said "keep the brain's map" read like an overwrite to one owner, and keeping a file as it was could also leave out a section the template depends on. Now every shared file keeps the owner's version as the base, and the plan lists each piece to add for approval.

**Apply:** nothing. The change is in `MIGRATE.md`, which is only used during a move onto the template.

---

## [0.2.1] 2026-10-16

Lets a brain keep its own index sections, and stops the checker flagging skill links in a brain whose skills are installed in an AI app.

**Why:** moving a real brain showed two false alarms that would come back on every lint. An index grouped by the owner's own sections, such as work in progress, reference, was always flagged as not following the domains. And with `skills: installed`, links like `[[ingest]]` were reported as broken, because there's no skill file in the folder.

**Needs:** 0.2.0 (`skills: installed` in the rules file's frontmatter).

**Apply:**

1. In the rules file's "Index format" section, replace the first sentence with the one from the template's `BRAIN.md` that starts "Organized by domain, one section per domain, unless". If this brain's index uses its own sections, add the `### Index sections` table it describes.
2. If the frontmatter says `skills: installed`, add the sentence from the template's `BRAIN.md` that ends "still count as skill links.", and make sure that table in `CLAUDE.md` names each installed skill in its first column.
3. Replace `skills/lint/tools/vault_check.py` and `skills/lint/tools/test_vault_check.py` with the template's versions, then run `python3 -B skills/lint/tools/test_vault_check.py`.
4. Set `template_version` to `0.2.1`.

---

## [0.2.0] 2026-10-16

Adds a guide for moving an existing brain onto the template, lets a brain keep its skills installed in an AI app, and gives a brain a place for checks of its own.

**Why:** people who built a wiki before this template existed can now bring it up to date without starting over. Some of those brains keep their skills installed in an AI app rather than in the folder, and template updates need to handle that. Many also have a health check of their own, built from lessons that brain learned, and those checks should keep running beside the template's. A rehearsal move of a real brain also showed the checker flagging pages it should have left alone.

**Apply:**

1. In the rules file's frontmatter, add `skills: folder` on the line after `template_version`. (Use `skills: installed` only if this brain's skills live in an AI app instead of the folder.)
2. In the rules file's "Skills live in this folder" section, after the **Rule** paragraph, add the paragraph from the template's `BRAIN.md` that starts "Where the skills live is recorded in the frontmatter".
3. In the rules file's "Template updates" section, after step 4, add the paragraph from the template's `BRAIN.md` that starts "If the frontmatter says `skills: installed`".
4. In the same section, before the paragraph that starts "Never apply a template change", add the paragraph from the template's `BRAIN.md` that starts "An update may replace". In the "Skills live in this folder" section, add the sentence from the template's `BRAIN.md` that starts "Checks that only make sense for this brain".
5. Replace `skills/lint/tools/vault_check.py` and `skills/lint/tools/test_vault_check.py` with the template's versions. Then run `python3 -B skills/lint/tools/test_vault_check.py`. The new checker treats pages tagged `system` as system pages, accepts unprefixed pages listed by exact name in the Vault Map, and scales the hub threshold with the brain's size.
6. In the lint skill, step 1, add the two sentences from the template's lint skill that start "If `skills/lint/tools/extra_checks.py` exists".
7. In the Vault Map's "Rules of the road", add the two sentences from the template's Vault Map that start "A page kept unprefixed on purpose".
8. Set `template_version` to `0.2.0`.

`MIGRATE.md` itself is not copied into existing brains. It is read from the template when needed.

---

## [0.1.0] 2026-10-16

First release.

**Why:** a starting point for a brain that goes past the original LLM Wiki idea, with the structure and checks worked out over months of daily use.

**Apply:** nothing. This is the version every brain starts from.
