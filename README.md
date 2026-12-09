# Project hub

[![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/rwalkerarn-project-hub/badge)](https://www.skillsdirectory.com/skills/rwalkerarn-project-hub)

A skill that gives an AI assistant one habit: keeping a **living hub page** for each project. The hub holds where things stand, what's left, what was decided and why, and open issues. The AI keeps it up to date as the work happens, so the hub becomes the project's memory between sessions and the place collaborators go to see what's going on.

It grew out of two real hubs: one for a WordPress events platform (rollout, testing, guides, an issues tracker with a progress bar, an ideas inbox) and one for a fitness app (roadmap, what's left, screens, brand history and a UI decision picker).

![A project hub: overview with a line map of its sections, tiles for open tasks, decisions waiting and last update](docs/hub-overview.png)

**Website:** [Project Hub](https://claude.ai/artifact/ETjPgxeFqQSKF9keFz9s79), with three hubs in use and how they're used for feedback, decisions and tracking progress.

## What the skill does

- **Reads the hub first.** At the start of a session, the AI reads the hub's overview, what's left, open decisions and recent changes before doing anything else.
- **Offers to record things as they happen.** When a decision is made, a piece of work is finished or a bug turns up, it offers to add it to the hub in one line at the end of a reply. You say "yes", "1 and 3", or ignore it. You control how often:
  - `hub: off`: never offers
  - `hub: light` (default): decisions, finished work and new issues only
  - `hub: normal`: every change worth recording
  - `hub: auto`: records without asking, then tells you what it added
- **Keeps the menu from getting bloated.** It checks the hub's navigation and suggests a tidy-up when it gets too big. That means more than 7 top-level items, more than 12 pages in a group, lots of finished items crowding out open ones, a very large page, or a group whose pages don't belong together. It never restructures without asking, and it never deletes content.
- **Edits safely.** It makes small, targeted changes to the live page, keeps the content as data, and adds a changelog line for every update.
- **Asks for decisions the same way every time.** Three options, pictured where it helps, plus None of the above, picked with radio buttons. Each has a notes box and pasted screenshots that save with the pick, so the AI can build your choice.
- **Keeps updates cheap.** On a big hub it splits content into a data file and edits it with small scripted changes, so each update reads a few rows, not the whole page. On a 115 KB hub that cut the tokens read per update from about 33,000 to about 600.

## What's in this repo

```
project-hub/
  SKILL.md            the skill
  templates/hub.html  a starter hub: overview, what's left, decisions,
                      issues and changelog, all drawn from one data object
  scripts/
    split_hub.py      splits a large hub into index.html + hub-data.json
    hub_edit.py       shows only the rows you need and applies small,
                      rule-checked updates (no deletes, always a changelog line)
```

The template is a single HTML file with no build step. Change the brand colours at the top and the `HUB` data object near the bottom, and every section updates.

## Install

**Quickest:** with Node.js installed, run

```
npx skills add rwalkerarn/project-hub
```

and pick the assistants to install it for. It's also listed on [Skills Directory](https://www.skillsdirectory.com/skills/rwalkerarn-project-hub).

**By hand:**


**Claude (claude.ai, Claude Desktop, Claude Code):** add the `project-hub` folder as a skill. In claude.ai, you can upload it under your skills settings. In Claude Code, copy the folder into `~/.claude/skills/` or into your project's `.claude/skills/`.

**Other assistants that read `SKILL.md` files:** put the `project-hub` folder wherever that tool loads skills from. If your tool can't host web pages, the skill falls back to a single HTML file kept in the project folder and committed with the code.

## Using it

- **Start a hub:** "Make a project hub for this." The AI asks for the project name, brand colours and who will read it, then builds the core sections from what it knows so far.
- **Add to it:** answer its offers, or say "put this on the hub".
- **Change how often it offers:** "hub: light", "hub: off" and so on.
- **Tidy it up:** "check the hub's navigation".

## Tips from real use

- On claude.ai, only the chat that created a hub (or a chat opened from the hub's own page) can edit it. Keep working on a project in that chat, or give other chats a short change brief to paste into it.
- A hub shared publicly may be locked against edits. Share it with named people or your organisation where you can.
- Links into a section only survive sharing as a plain `#name` (for example `#decisions`), not `#page/section`.

## Licence

MIT. See `LICENSE`.
