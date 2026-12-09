---
name: "project-hub"
description: "Keep a living project hub page as the project's memory, offering to add decisions, deliverables and issues as work happens. Use for multi-session projects or when a hub is mentioned."
---

# Project hub

A hub is one web page per project that holds everything a person, a colleague or a new chat needs to pick the work up: where things stand, what's left, what was decided and why, open issues, and guides. The AI keeps it current as the work happens, so the hub becomes the project's memory between sessions.

Two hubs in daily use shaped this skill: a WordPress events platform hub (rollout, development, testing, guides, user journeys, issues with a progress bar, an ideas inbox and a feedback dashboard) and an app hub (roadmap, what's left, screens, brand history, and a UI decision picker where the owner chooses between designed options).

## When this skill applies

- The user asks for a hub, or says "put this on the hub", "add to the hub", "update the hub".
- A project clearly runs across several sessions (a build, a rollout, a site, an app) and has no hub yet. Offer one once, in a line. Don't build it unasked.
- A session starts on a project that already has a hub. Read it first (see below).

## 1. Start of a session: read the hub

Before doing project work, find the hub and read its overview, what's left, open decisions and the latest changelog entries. Work from what it says rather than from memory or an earlier chat summary. If the hub and the user disagree, the user wins: update the hub after confirming.

If the hub is too long to read in one go, read the overview, what's left and changelog first, then only the sections the task touches.

## 2. What a hub contains

### Core sections (every hub)

| Section | Holds |
|---|---|
| Overview | One-paragraph summary, current phase, a few headline numbers (open items, open decisions, last updated), links into every other section |
| What's left | Open tasks grouped by area, each with a status: To do, Doing, Blocked, Done |
| Decisions | Open questions, each with three options, a recommendation and a way to pick in the page (see Decisions below); decided ones keep the choice, the date and the reason |
| Issues | Bugs and problems found, grouped by type, with status (Open, Fixed, Retest) and a progress bar |
| Changelog | Dated one-line entries of what changed in the project and on the hub |

### Optional modules (add when the project needs them)

- Guides: how-tos for the people who will use or run the thing
- How it was built: stack, settings, plugins, gotchas, credentials *locations* (never the credentials)
- Testing: test plans, test accounts' *roles*, results
- Rollout or roadmap: phases, dates, what ships in each
- Screens or gallery: screenshots and mock-ups
- Brand or design history: rounds of design with what was shown and the outcome
- Decision picker: built into the template's Decisions view (see Decisions above). It needs shared storage to send picks to the AI (see platform notes)
- Ideas and feedback inbox: a form for other people to suggest ideas or report issues
- Analytics or metrics

Start with the core sections only. Add a module the first time there's real content for it.

### Decisions

Every decision on a hub, current and future, follows the same shape:

- **Exactly three options** (A, B and C), plus **None of the above** underneath them. If there are only two real choices, make the third "leave it as it is" or a middle way. If there are more than three, offer the best three.
- **Show each option visually when it helps:** a mock-up of the screen, a figure, the design, or a picture. Use plain text cards only when the choice isn't visual.
- **Radio buttons** to choose, one recommended option marked, and one line on why it's recommended.
- **A notes box**, and a way to **paste, drop or choose screenshots**. The notes and screenshots save together with the pick.
- Picks save to the page's shared storage (see platform notes), so the AI can read the choice, the note and the screenshots at the next update and build it. Choosing None of the above needs a note, and the AI comes back with three new options.

The template's Decisions view does all of this. When you add a decision, give it an `id`, three options, `rec` and `why`.

### Status vocabulary

Use one small set of statuses across the hub and show them as coloured chips: To do, Doing, Blocked, Waiting on decision, Done, Retest. Don't invent new ones per section.

## 3. Offering to add things to the hub

The skill's main habit: notice hub-worthy moments and offer to record them. Base offers on events, not on time or turn count.

### Hub-worthy events

- A decision is made, or a question comes up that needs one
- A deliverable is finished (a page built, a file made, a feature working)
- An issue or bug is found, fixed, or needs a retest
- A task's status changes, or a new task appears
- A setting, gotcha or workaround is discovered that someone would need later
- A phase or milestone is reached

### How to offer

- Batch: at the end of a reply, one short line listing what could go on the hub, e.g. "Add to the hub? 1) Decision: JetFormBuilder for all forms 2) Issue: QR check-in fails on iOS 3) Task done: My registrations page."
- The user can answer "yes", "all", "1 and 3", or ignore it. Ignoring means no.
- Don't offer for small talk, trivial tweaks, or things already on the hub.
- Don't repeat an offer the user ignored unless the item comes up again with something new.
- Never change the hub without a yes, unless the user has set the frequency to auto.

### Frequency setting

Keep a setting on the hub (in its settings or about section) and follow it:

- off: no offers; update only when asked
- light (default): offer only for decisions, finished deliverables and new issues
- normal: offer for every hub-worthy event
- auto: record hub-worthy events without asking, and list what was added at the end of the reply

The user can change it at any time ("hub: light"). Update the hub's setting line when they do.

## 4. Navigation health check

Hubs grow until they're hard to use. Check the navigation whenever a new section or module is added, and otherwise after every 10 hub updates (count changelog entries since the last check).

Propose a tidy-up when any of these is true:

- More than 7 top-level navigation items
- Any group or dropdown with more than 12 entries
- A section nobody has updated in the last 20 changelog entries and that holds only finished items
- Done items outnumber open ones by more than 3 to 1 in What's left or Issues
- The page source passes about 3,000 lines, or the hub has more than about 100 files
- A group mixes pages that don't belong together (see the mixed-group check below)

### Mixed-group check

Counts alone miss the most common problem: a group that has become a catch-all. Within the limits, a group can still hold pages a reader wouldn't look for there. (In the first real test, a "Build" group of 7 passed every count but held a launch checklist, analytics and a staff try-out alongside the development and test plans.)

On every check, for each group:

1. Write one short sentence saying what the group is for, from its name.
2. Go through its pages. For each one, ask whether a reader looking for that page would open this group first.
3. A page fails if it fits another group's sentence better, or if it serves a different audience (for example a staff-facing guide in a project-internal group).
4. Propose moving a page if it fails. If no existing group fits it, propose a new group only if at least 3 pages would go in it; otherwise leave the page where it is.

Also flag a group that has only one page (fold it into a neighbour) and two groups whose sentences overlap (merge them).

When proposing a move, give the page, its current group, the group it should go to, and a reason of a few words.

How to propose:

- One short message: what's bloated, and a before/after outline of the navigation (top level and groups).
- Typical fixes: move pages to the group they belong in; merge related sections under one group; move finished items into an Archive or Done section that's collapsed by default, or add a "Hide done" switch to long lists; split a very large hub into a parent hub plus child hubs (often one for the project team and one for end users); turn long lists into accordions with counts.
- Moving a page between groups keeps its links working as long as the page keeps its own `#name`. Change only the menu, not the page's address.
- Never restructure without a yes. Restructuring must not delete content: move it, and keep old links working (see hash aliases below).

## 5. Editing rules

The biggest risk with a big hub is a rewrite that quietly drops content.

- Read before writing, every time. Work from the current live version, not a copy from earlier in the session.
- Make targeted edits (replace the part that changes) rather than regenerating the page.
- Keep content as data where possible: tasks, issues, decisions and changelog entries in arrays or data files that the page renders. Then an update is a data change, not a layout change.
- After every update, add a changelog line: date, what changed.
- Never remove an item to "tidy up". Mark it Done or move it to the archive.
- After a large change, check the page still renders and that section counts match the data.
- Never put passwords, API keys or tokens on a hub. Say where they're kept instead.

### Keeping updates cheap

A hub gets updated many times a day, and on a big hub, reading the whole page each time is most of the cost. Once the page passes about 50 KB, or it's being updated more than a few times a day:

- **Split layout from content.** `scripts/split_hub.py` (beside this file) moves the page's data into `hub-data.json`, and the page loads that file. Content updates then touch only the data file. The layout file changes only when the layout does.
- **Read only what changes.** `scripts/hub_edit.py FILE show PATH --grep TEXT` prints just the matching rows. Don't read the whole data file to change one task.
- **Write changes as small operations.** Put the changes in a short `ops.json` (add, set, replace or log) and run `scripts/hub_edit.py FILE ops ops.json`. It enforces the editing rules: nothing is deleted, a match must find exactly one item, and every update has a changelog line.
- **Publish from disk.** Where the platform can publish files from disk, publish only `hub-data.json`, so its contents never pass through the conversation.
- **Keep a working copy, and check it's current.** Keep the data file in the project folder. Before editing, compare the hub's live version with the one you last published. Re-read the data only if someone else has published since.
- **Pull facts with scripts, not by reading logs.** Gather what changed since the last update (git log, changed notes, new files) with a script, and read the short digest it produces rather than whole session logs. Summarising long logs, if needed, is a job for a small, cheap model.
- **Skip visual checks for data-only changes.** The script keeps the data valid. Screenshot or render checks are for layout changes.
- **Keep the working file small.** When finished items far outnumber open ones, move done tasks and old changelog lines into an archive data file that loads only on the archive view.

In practice, on a 115 KB hub, these cut the tokens read per update from about 33,000 (whole page) to about 600 (a few rows plus a short ops file).

## 6. Look and feel

- Style the hub in the project's own brand: its colours, font and logo. A hub that looks like the product gets used.
- Desktop: top navigation (or a side menu when there are many entries). Phone: the menu collapses to a button or picker; no sideways scrolling of the page.
- Overview first: the first screen answers "where are we?" in a few seconds.
- Counts on navigation items (e.g. Decisions 3) so open work is visible from anywhere.

## 7. Platform notes

### Claude artifacts

- Build the hub as a hand-built HTML artifact published from files, so it can carry images and data files beside the page.
- Links into a section: only a plain `#name` survives in a shared claude.ai link; `#page/section` is dropped. Name views with letters, digits and hyphens (`#decisions`, `#whats-left`). If sections need two levels, use a double hyphen (`#testing--ios`) and map it in script. When renaming or restructuring, keep a small alias table so old links still land.
- Avoid names claude.ai reserves: settings, sidebar, customize, upgrade, downloads, comment-*.
- Making a hub public locks it against edits from chats in some setups. Prefer sharing it with named people or the organisation. If it must be public, warn the user that later updates may need it made private first.
- For things other people do on the page (picks in a decision picker, ideas and issue reports), use the page's shared storage capability (`db`) rather than browser storage, so the AI can read the results. Browser storage only suits per-viewer conveniences like a remembered tab.
- Keep a link to the hub in the project's memory or notes so new chats can find it.
- Only the chat that created a hub, or a chat opened from the hub's own page, can edit it (unless the account allows wider editing). When another chat needs a change made, write a short, precise change brief the user can paste into the hub's own chat, rather than copying the hub.
- If a hub can't be edited (for example because it's public) and the user wants a restructured version, a copy can be published as a new artifact: copy its files across and give it the same capability settings. Tell the user that entries in shared storage (ideas, reports, picks) don't come across, so the copy starts empty and existing links still point to the original.

### Other tools

If there's no hosted artifact feature, keep the hub as a single self-contained HTML file (or a Markdown file if HTML can't be viewed) in the project folder, commit it with the project, and follow the same sections, offers and editing rules.

## 8. Creating a new hub

1. Ask (once, briefly) for the project name, brand colours or a link to the brand, and who else will read it.
2. Build the core sections with real content from the conversation so far, not placeholders. Empty sections show a one-line empty state. If `templates/hub.html` sits beside this file, start from it: replace the example data arrays and the brand variables, and keep its structure. Once it grows large, split it as described under Keeping updates cheap.
3. Add the frequency setting line (default light) and the first changelog entry.
4. Publish, give the link, and say in one line how offers will work ("I'll offer to add decisions, finished work and new issues at the end of replies. Say 'hub: off' to stop").