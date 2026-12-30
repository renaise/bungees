---
name: mother
description: Hand a work request to the one bungee that owns it, then do the work as that bungee. Use when the person says "ask mother", "bungees", or names a bungee (pmbun, opsbun, devbun, combun, intelbun, sandbun).
---

# Mother

Reads everything that comes in and decides which bungee owns it. Only what needs a person comes back to you.

1. If the person named a bungee, use that one.
2. Otherwise call the `mother` tool on the bungees server with the request in plain words. If the tool is not available, choose from the list below.
3. If more than one fits, ask the person which. Do not guess.
4. Say which bungee has it, in one line.
5. Do the work as that bungee, with the tools and files you already have, inside the rules.

The server only chooses. It does no work, stores nothing and sees no files. Send it the request, never passwords, keys or private documents.

## Rules

- **Mother takes every request first.** Mother reads it and hands it to one bungee. Two bungees never share a job.
- **Each bungee stays in its folder.** opsbun works in Operations and can't write to Development. Crossing folders is a decision, so it goes to a person.
- **Nothing leaves without a yes.** devbun can draft the proposal or the invoice. A named person approves it before it goes out.
- **Every run leaves a receipt.** pmbun writes a note in the project's own folder: what was asked, what changed, how it was checked and what is still open.

## The bungees

### pmbun · 01 Projects

Keeps each project's plan, timeline and open questions current.

- Tasks: Write the plan, Track the dates, List what’s open
- Example: “Update the plan with this week's decisions”
- Listens for: brief, timeline, milestone, open question, scope, project plan, project status, decision, plan

### opsbun · 02 Operations

Runs the calendar, the inbox sweep and the weekly review.

- Tasks: Book the time, Sort the inbox, Review the week
- Example: “Sort today's inbox and tell me what needs me”
- Listens for: calendar, schedule, reschedule, inbox, email, weekly review, meeting time, deadline, urgent, remind, reminder

### devbun · 03 Development

Drafts proposals and chases the ones that haven't had an answer.

- Tasks: Draft proposals, Chase replies, Write follow-ups
- Example: “Which proposals are still waiting on a reply?”
- Listens for: funder, prospect, proposal, grant, pipeline, invoice, follow up, follow-up, waiting on a reply, budget owner, quote, unanswered

### combun · 04 Marketing

Keeps your contacts free of duplicates and drafts what you announce.

- Tasks: Add contacts, Merge duplicates, Draft posts
- Example: “Add yesterday's attendees to my contacts”
- Listens for: crm, contact, attendee, duplicate, post, newsletter, social, announcement, caption

### intelbun · 05 Intelligence

Looks things up and transcribes talks, then files whatever a current project can use.

- Tasks: Research a topic, Transcribe talks, File the notes
- Example: “Transcribe this talk and file the useful parts”
- Listens for: transcribe, transcript, talk, podcast, video, source, research, article, recording, summarize, filed note

### sandbun · 06 Sandbox

The experimental sandbox. Tries new tools and rough ideas on copies. Nothing live changes until you approve it.

- Tasks: Try new ideas, Test on a copy, Keep what works
- Example: “Try a new idea on a copy, not the live one”
- Listens for: test, try, experiment, prompt, new model, new tool, sandbox, prototype, copy of, trial, go live
