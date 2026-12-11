---
name: brag
description: Write about the owner's own work from the {{BRAIN_NAME}} brain's brag doc. Applies only when working inside the {{BRAIN_NAME}} folder, an LLM Wiki brain. Use on "prep my review", "draft my self-review", "write my promotion case", "update my résumé", "write my 1:1 update", "start a brag doc", "where do I stand against the next level", "what's missing for promotion", or any request to show what the owner did and what came of it. Adding a win goes through ingest, catching up the brag doc through lint, and a question about it is answered in the reply. Drafts from the brag doc, traces every claim to its source, lists wins that never reached it, reports gaps, and checks the brain against another level. Writes to outputs/brag/ and never changes raw/.
---

# Brag

Turn the brag doc into something the owner can hand in: a self-review, a promotion case, résumé lines, a 1:1 update. The brag doc is the record, and this skill writes from it. What a brag doc holds and what counts as a win are in the rules file, *Brag doc*. What may go out, and to whom, is in *Sharing outside the brain*.

## Guard, first, always

Confirm you are inside the {{BRAIN_NAME}} brain: the folder's root holds the rules file (the file `CLAUDE.md` and `AGENTS.md` tell you to read first), its frontmatter carries `llm-wiki: rules` and `brain: "{{BRAIN_NAME}}"`, and `wiki/index.md` exists. If not, say this skill belongs to the {{BRAIN_NAME}} brain and stop. Brag reads `wiki/` and `raw/`, writes drafts only to `outputs/brag/`, and changes the brag doc only on the owner's yes.

## Start a brag doc

When the owner says "start a brag doc", or asks for a draft and the brain keeps none:

1. **Explain it in a sentence,** then ask which period it follows: the calendar year, a fiscal year (and the month it starts), or a review cycle (and its dates). Ask when reviews happen, if they know. Ask whether they have a career ladder, rubric, or job descriptions for their level and the next one. If so, ingest them as sources (rules file, *Brag doc*).
2. **Personal domain.** If the rules file's Domains table has no `personal` row, say a brag doc is a page about them, so it needs a `personal` domain, which will hold only brag doc pages until they want more. On a yes, add the row (definition: "Pages about the owner: who they are, how they work, their history."), a `## Personal` index section, and the Personal rows of both Vault Map tables, as setup does.
3. **Record it.** Add `Brag doc: follows <period>.` to the decisions log in `wiki/open-items.md` with today's date, before any entry goes in.
4. **The page.** Create `wiki/<owner first name> — Brag Doc (<period>).md` from `templates/Template — Brag Doc.md`. If the template is missing, look in `outputs/_setup/unused-templates/`, move it back to `templates/`, and add its row to the Vault Map's page-type table. Add the page to the index under the personal section.
5. **Goals.** Copy the period's goals into *Goals* from wherever they live now (a self-review, a goals page, a career page), each linking back to its source.
6. **Starting fill.** Search the brain for wins in the period: pages about work the owner did, approvals from others, launches, feedback about them, a career or wins page from before. Judge each by the rules file's strong signals and what is not a win. List the candidates, each with its date, the claim, and its source, and add the ones the owner says yes to. These carry no mark, since the owner approved each one. Log it all as `brag`.

From here on, ingest and lint add to it as the rules file says.

## Draft

1. **The ask.** Which period, what it's for (self-review, promotion case, résumé, 1:1 update, something else), and who reads it. A question ("what did I do this quarter?") is not a draft: answer it in the reply from the brag doc, with links to its entries, and write no file. Take the tier from the rules file's Audiences table: a manager or review committee inside the owner's organization is usually `team`, and a résumé or public profile is `public`. Ask once if it's unclear. If the owner has added the review form or a career ladder to `raw/`, ask whether to follow its structure.
2. **Read** the brag doc for the period: entries, feedback received, goals, lessons and misses. For a period that spans two pages, read both.
3. **Sweep for missing wins.** Scan pages changed during the period for wins that never reached the brag doc, judged by the rules file's strong signals and what is not a win. List each one: "Found, not in your brag doc: <claim>, from <page>. Add it?" Leave them out of the draft until the owner says yes. On a yes, add the entry to the brag doc first, then use it.
4. **Check each entry** against what it points to. Does the source still support the claim and its number? Is the status still right? Ask the owner to confirm any entry still marked `*Added by the AI, not yet checked.*` before using it. Propose fixes to the brag doc and make them on a yes.
5. **Write the draft** to `outputs/brag/<slug>-WIP.md`, following the rules file's output lifecycle. Follow the form or ladder if the owner chose one. Otherwise: a short summary, key results, feedback received, goals and progress, growth, and what's next.
   - Every claim comes from an entry. Add nothing the brag doc doesn't hold.
   - Word shared work as its credit note says. A Likely stays hedged.
   - Apply *Sharing outside the brain* for the tier.
   - Write in the owner's voice. If the owner has a working-style page, follow it. Be specific: name the thing, the result, the number. Never inflate.
6. **Gaps.** In the report, not the draft, list what's thin: goals or ladder areas with no evidence this period, entries still at `outcome pending`, claims whose source is missing or weak.
7. **Report and log.** One short summary: where the draft is, the tier, what was left out under the sharing rules, entries added or fixed on the owner's yes, and the gaps. Log it as `brag`. If the brain uses git, end the log entry with `Not committed, awaiting the owner's trigger.`

## Level check

When the owner asks how they measure up against another level ("where do I stand against senior", "what's missing for promotion"):

1. **The levels.** Find the career ladder, rubric, or job descriptions in the brain for their current level and the one they name, the next one up by default. If there are none, say a level check needs them and offer to ingest them. Stop there.
2. **The bar.** List each area the target level expects, in the source's own terms, citing the page.
3. **The evidence.** For each area, search the whole brain: every brag doc, feedback received, a career or history page, and pages where the owner's part is shown. Sort each area as *shown*, *partly shown*, or *no evidence yet*, naming the pages behind it. Whether evidence meets the bar is a judgment: label it Likely and give the reasoning.
4. **Next moves.** For each gap, one or two kinds of work that would show it, taken from the ladder's own wording and marked as suggestions.
5. **Write it** to `outputs/brag/level-check-<level>-YYYY-MM-DD.md`. It's for the owner. It goes out only if they ask, and then under *Sharing outside the brain*.
6. **Offer goals.** Offer to add the gaps the owner picks to the brag doc's *Goals*, so each health check tracks them. Add them only on a yes.
7. **Report and log** it as `brag`.

Give no verdict on readiness. Show the evidence area by area. The owner and their manager decide.

## Reminders

- The brag doc is the record. A draft never claims more than its entries do.
- The detail stays on the pages the entries point to. The brag doc never copies it.
- Nothing changes in the brag doc without the owner's yes, except what ingest adds under the rules.
- The full rules are in the rules file.
