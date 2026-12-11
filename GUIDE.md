# Using your brain well

A guide to thinking about your brain, feeding it, and working with it day to day. Read it once after setup, then come back to the prompt cheat sheet at the end. Ask your AI about anything in here: "How should I feed you this week?" works.

For the phrases to start each job, see [Everyday use](https://github.com/uxjamie/LLM-Wiki#everyday-use) in the template's README. For the words the brain uses, see [Words you'll see](https://github.com/uxjamie/LLM-Wiki#words-youll-see).

## Start here

Your brain is a folder of pages your AI writes from what you give it. Each source becomes linked pages that say where every fact came from. When you come back next week, the AI starts from those pages, so nothing you taught it is lost.

**How it works.** The brain has three parts and one loop. Your sources go in the `raw` folder, and the AI never changes them. The AI writes pages in the `wiki` folder from those sources. The rules file tells the AI how to do both. Then the loop: you ask questions and correct mistakes, the answers and fixes go back into the pages, and the next question starts from a better brain.

Five rules of thumb:

1. **Brief it as you would a new colleague.** Say what each source is and why it matters to you.
2. **Start with the big picture.** The field or the organization first, then its parts, then the details.
3. **Add a few files at a time.** One to three on one topic, with a sentence about them.
4. **Ask before it builds.** Have it tell you what it understood before it makes anything.
5. **Correct it when it's wrong.** Say what's wrong. It fixes the page, and the fix stays for every later question.

## How to think about it

Your brain improves the way a new colleague does: from good briefings, from corrections, and over time. Most good habits come down to a few swaps.

| Instead of | Try this |
|---|---|
| Starting from scratch in every chat | Ask what the brain knows first: "What do we know about the pricing decision?" |
| Adding every file you own | Choose what matters. A few good sources give better answers than a big pile. |
| Expecting the chat to be remembered | The brain keeps what it writes down. When an answer or a decision is worth keeping, say "save this to the brain." |
| Trusting every sentence the same | Check the label beside a claim: Confirmed, Likely, or Hypothesis. |
| Asking it to make something straight away | Ask what it understood and what it's unsure about first. |
| A new brain for every topic | Keep related topics in one brain. It finds links between them only when they sit together. |

Ask it for different kinds of help: filing and sorting, arguing with an idea, reviewing a draft or a design, preparing for a meeting or a performance review. The same pages sit underneath all of it.

## Brain vs a chat project

Many AI tools let you upload files to a project and chat about them. Your brain runs inside an AI tool too. The difference lies in what happens to the files, and to what you tell the AI about them.

Say you upload a report to a project and ask about it next month. The AI reads the report again from the start. Ingest the same report into your brain, and next month the AI reads the pages it wrote, along with every correction and decision since.

| | A chat project | Your brain |
|---|---|---|
| What you give it | Files you upload | Sources you ingest |
| What the AI does with them | Reads them when a chat needs them | Writes linked pages from them and keeps the pages current |
| Corrections and decisions | Stay in that chat, unless you edit the files yourself | Go back into the pages, so the next chat starts with them |
| Where answers come from | The uploaded files | Pages that name their source and carry a trust label. Sources that disagree get flagged |
| How it's organized | Your files as you added them | One page per topic, person, and project, linked together, with an index, a log of every change, and a list of open items |
| Upkeep | You swap files by hand | Ingest updates the pages. A health check finds what's broken or out of date |

If you only want to study some material once, with summaries or quizzes, a study tool fits better. Use the brain when what you learn should feed later work.

## Your first two weeks

Give it the big picture first, then work down to the details. A brain that knows the field, the main parts, and the people makes sense of a detailed document. A brain that only has the detailed document has to guess.

| Step | What to add | For a new job | For a research topic | Example prompt |
|---|---|---|---|---|
| 1. The big picture | What the brain is about, who is involved, and the rules everyone works under | The org chart, your team's page, your role description | A survey article on the field, a list of the main groups working on it | "This is my team's page and the org chart. It shows who does what. Ingest this." |
| 2. The main parts | Each area the brain covers, and where each one ends | An overview of each product or service your team owns | One overview source for each sub-topic | "Here's the overview of the product I spend most of my time on. Ingest this." |
| 3. People and how things get done | Who does what, what they're trying to achieve, and the steps they take | Customer profiles, process documents, how a request moves through the team | The main methods and who uses them | "Here are two customer profiles and the support process. Ingest this, then tell me which steps each customer touches." |
| 4. Recent detail | The current work you'll act on | The last few months of plans, specs, and decisions | Recent papers and talks | "Here's last month's plan and the notes from the review. Ingest this and note where they disagree." |

Skip the full history. The last few months give it enough to work with, and older material adds noise. Add older sources later, when a question needs them.

## Feeding it

A small batch of related files with a line of context gives you better pages than ten unrelated files at once.

1. **Group.** Pick one to three files on one topic.
2. **Explain.** Attach them, or drop them in the `raw` folder, and add a sentence or two: what they are and why they matter to you.
3. **Say "ingest this."** Those words tell the AI to follow its ingest instructions.
4. **Let it work.** Ingest writes and updates pages without stopping to ask, then reports. If your AI tool asks for approval before each file it writes, look in its settings for a way to let it work in this folder without asking each time.
5. **Read the report.** It lists the pages it wrote or updated, anything it flagged, and questions it couldn't settle. Answer the questions.

Your original file is kept in the `raw` folder and never changes. Every page the AI writes from it points back to it.

**A full example**

> **You:** *[attach two articles]* These are two studies on sleep and memory. I'm giving a talk on this next month. Ingest this.
>
> **AI:** Lists the pages it created or updated, the links it made to what the brain already knew, and one open question: the two studies give different numbers for the same effect. It keeps both numbers, each with its source, and flags the difference.
>
> **You:** Answer the question, or say who could. Your answer goes onto the page too.

**What counts as a source**

| Kind | Examples |
|---|---|
| Documents and slides | Overviews, plans, reports, specs |
| Articles and papers | Anything you'd cite. Paste a link and the AI saves the useful part with its address |
| Notes | Your own notes, or a thought you type into the chat |
| Pictures | Screenshots, diagrams, photos of a whiteboard |
| Transcripts | Interviews and meetings. The AI notes names the transcript got wrong before it quotes anyone |
| Recordings | Fed as the transcript plus a few key screenshots |
| About you | If you said yes to pages about you during setup: your CV, a role description, a record of your work |

## Working with it

You talk to the brain in plain words. A few habits make the most difference.

**Plan first.** Before it makes anything, have it say back what it understood. A misunderstanding costs a minute to fix here and much more later.

> "I've attached the notes and recordings from this week. Let's talk first. Tell me what you understood and what you're unsure about before you make anything."

**Ask questions.** No special words needed. It reads its pages and answers with sources. When an answer is worth keeping, ask it to save it.

> "What do we know about why the launch moved? Name the pages." Then: "Good. Save that answer to the brain."

**Expect it to say when it doesn't know.** When the brain has no answer, it tells you what's missing instead of guessing, and notes the question. The next health check lists those questions, and those show you which source to add next.

**Correct it.** When something is wrong, say so. It updates the page, and the next answer reflects the fix.

> "That's wrong. The support team owns that process. Fix the page."

**Keep track of open items.** Decisions, follow-ups, and unanswered questions go in a page called open-items. Ask about them any time.

> "What's open? Which of these can I close?"

**Keep a brag doc.** A brag doc is a running record of your own work and what came of it. Say yes in setup, or "start a brag doc" any time. Then keep adding things as usual. When something you add shows a win, the AI adds it to your brag doc and asks you to confirm. When it isn't sure, it asks. For a win that isn't in anything you've added, tell it: "Add this to my brag doc". Each health check lists wins it missed. At review time, it drafts your self-review from the record, with a source for every claim, and tells you what's thin. If you add a career ladder or job descriptions for your level and the next, it can also show where you stand against the next level, using everything in the brain.

> "Add this to my brag doc: I ran the planning workshop and we cut the backlog by a third." Later: "Prep my review for this year. It's for my manager."

**Share safely.** Ask it to make a page shareable. It writes a standalone copy for the reader you name, with private detail removed, and leaves the original alone. Read the copy before you send it.

> "Make the launch timeline page shareable for the marketing team."

**Back it up.** Your brain lives in one folder on your computer. Every week, or after a big change, say "back up". The AI copies the brain to the place you chose during setup and checks the copy holds every file. Earlier copies stay there too, so you can go back to an older one. If you haven't chosen a place, say "set up backups".

> "Back up the brain."

**Run a health check.** Every couple of weeks, or after about 20 new sources, ask for a lint. It reports broken links, outdated facts, gaps, and pages worth connecting, suggests fixes, and waits for your yes. Setup can schedule it to run on its own.

> "Run a lint."

## What stays out

Whoever owns the material decides what goes in. If your employer's or a client's rules say a file can't go into your AI tool, it can't go into your brain either. Your AI tool's own privacy terms cover everything it reads, the same as anything else you share with it.

Common examples that stay out: other people's private details (health, pay, performance reviews), customer data, passwords and access keys, and anything you've agreed to keep confidential.

- **If the brain holds work material,** tell your AI during setup. Pages then carry a confidential mark, and nothing leaves the folder without your say.
- **People pages are for you.** They hold your honest read on the people you work with, and they never get quoted into anything you share.
- **Share through "share this".** It strips private and confidential detail before a copy leaves the brain. Read the copy before you send it.

## Prompt cheat sheet

Copy these and fill in your own details.

| To | Say |
|---|---|
| Add a source | "I've attached [file]. It's [what it is], and it matters because [why]. Ingest this." |
| Check its understanding | "Before you make anything, tell me what you understood and what you're unsure about." |
| Ask a question | "What do we know about [topic]? Name the pages." |
| Keep an answer | "Save that answer to the brain." |
| Fix a mistake | "That's wrong. [The right fact]. Fix the page." |
| See what's open | "What's open? What can I close?" |
| Find connections | "What links [one topic] and [another topic]?" |
| Get a review | "Review this draft against what you know about [topic or person]." |
| Log your work | "Add this to my brag doc: [what you did and what came of it]." |
| Start a brag doc | "Start a brag doc." |
| Prepare a review | "Prep my review for [period]. It's for [who reads it]." |
| See where you stand | "How do I measure up against [level]? What's missing?" |
| Share a page | "Make [page] shareable for [who will read it]." |
| Keep a copy safe | "Back up the brain." |
| Check its health | "Run a lint." |
| Get help using it | "How should I feed you this week?" |
| Get improvements | "Check for template updates." |
