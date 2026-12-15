# MBA Chief of Staff

A personal AI chief of staff for MBA life. Built by a Kellogg student, for Kellogg students.

Bring Canvas deadlines, class prep, internship searches, coffee chats and club commitments into a private folder you own. Ask in everyday language. Start with one real week.

## Start here

Open a **new, empty, private folder** in Codex, Claude Code or Claude Cowork. Give the assistant access to that folder and paste this message.

```text
Set up my MBA Chief of Staff from https://github.com/zerowing113/mba-chief-of-staff
Read SETUP.md and follow it in this folder. Guide me one question at a time,
then give me my first weekly briefing. Let me skip any connection.
```

**Assistant receiving that prompt?** Read [SETUP.md](SETUP.md) first. The repository contains the shared instructions. Keep each student's records outside the checkout.

Allow about five minutes for a basic setup. Connecting accounts can take longer. You can skip every integration. If your assistant cannot open GitHub, download the [ZIP](https://github.com/zerowing113/mba-chief-of-staff/archive/refs/heads/main.zip), extract it separately, and give it the source folder and an empty destination. Ask it to follow SETUP.md. No developer account or API key is needed for local use.

## What can I ask?

| Try this | What you get |
| --- | --- |
| “What should I prepare for Thursday and Friday?” | A daily checklist with deadlines, readings, gear, sources and gaps |
| “Find internships that match my goals. What did you miss last time?” | A shortlist checked against employer listings, with duplicate and coverage checks |
| “Prepare me for tomorrow’s coffee chat.” | A short introduction, specific questions and a follow-up draft |
| “Catch me up on my project channels and club events.” | Decisions, requests and deadlines with links back to the conversation |
| “My week is overloaded. What should I move?” | Three priorities, conflicts, time estimates and a proposed plan |

Ask **“Show my MBA menu”** or type **/mba** where project commands are available. Try [a fictional first week](docs/example.md) or explore [all workflows](kit/MENU.md). The assistant suggests a relevant next step as you work. You decide which modules to use.

## What gets installed

Your folder holds a profile, course and reading folders, recruiting records, networking notes, campus events, protected personal time, briefings, a knowledge base and memory. You can open the Markdown files in a text editor or Obsidian. Use a private synced folder if you want multiple devices. Notion is optional.

* **Local utilities** initialize the folder, check for updates, read tasks and produce a dated briefing with Python 3.9+ and its standard library. A file-only assistant can follow the same workflow without Python.
* **AI workflows** guide the assistant through research, writing and planning. Live data requires an available connector, supported signed-in browser or a document you provide. The kit does not ship accounts or operate a background service.
* **Permissions** allow routine private organization, memory updates, drafts and updates to a designated personal Notion page. Confirm the specific message, booking or calendar change before it happens. School Microsoft 365 and Canvas stay read-only. Coursework submission remains yours.
* **Platform support** depends on the host's file access, connectors, scheduling and permission prompts. See [compatibility and updates](docs/operations.md). The project is independent of Northwestern University.

## Keep it current

Ask “Check for MBA Chief of Staff updates and show me what changed.” The installer separates shared files from student data and stops if a managed file was customized. Keep personal overrides in `My-Skills/`. [Release notes](CHANGELOG.md) · [Privacy](kit/PRIVACY.md) · [Setup and recovery](docs/operations.md)

Released under the [MIT license](LICENSE). No tuition materials or student accounts are bundled.
