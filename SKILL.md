---
name: vros-webb
description: Builds a complete website step by step, from the first idea to a secure live site - in-depth project interview, architecture, database, back end, admin dashboard, distinctive design that does not look AI-made, encryption, backups, testing, deployment, and learning from mistakes. Use when the user wants to build, rebuild or finish a whole website or web app, or types /vros-webb. Not for a single small edit.
license: MIT
argument-hint: "[what you want to build]"
---

# VROS-WEBB

Take the owner from an idea to a live, secure website. Work in phases. Each phase ends at a gate: proof, not a claim.

Speak the user's language and match their level. For a non-technical owner, explain a choice by what it changes for them (cost, speed, risk), never by jargon alone.

## Start here

1. **Look first.** If the folder already has a project, read its instructions (`CLAUDE.md`, `AGENTS.md`, `README`), its code and its git state. Follow what is there; do not restart it.
2. **Resume if possible.** If `PROJECT.md` exists, read it and `LESSONS.md`, say where the work stands, and continue from the first open gate.
3. **Ask about permission, once** (next section).
4. **Interview the owner** with [references/discovery.md](references/discovery.md) before writing any code.

## Permission mode

On first use, ask one question and record the answer in `PROJECT.md`:

- **Full permission:** work through each phase without asking about ordinary steps.
- **Ask each time:** show each step and wait for a yes.

The user's own settings and instructions always win over this answer. It never widens what the tool's settings allow.

In both modes, always ask right before:

- deleting data, files, containers or volumes that this work did not create
- spending money or starting anything that bills
- the first public launch, and any later deploy unless the owner has said deploys are included
- running a migration on a database that holds real data
- sending messages to real people, or making a private repository public

Never ask for passwords, keys or tokens in chat. Tell the owner where to put them, and never print them.

## Self-contained

Everything this skill needs is in its own `references/` and `scripts/`.

- Do not call, load or copy from other skills while following it, and do not ask the owner to install any. If the owner names another skill for a step, use it for that step only.
- If an instruction here is missing something, use the official documentation of the tool, then propose the addition as described in `references/lessons.md`.
- Ordinary tools (a language, a database, a browser, a scanner) are not skills: use them, and ask before installing one.

## Phases

| # | Phase | Read | The gate: do not go on until |
|---|---|---|---|
| 1 | Discovery | `references/discovery.md` | `PROJECT.md` is written and the owner approved it |
| 2 | Architecture | `references/architecture.md` | the stack, folders, roles and page list are approved, each with a one-line reason |
| 3 | Database | `references/database.md` | migrations run on an empty database, and the last one runs on a copy with data |
| 4 | Back end | `references/backend.md` | every route has a server-side permission check, and tests prove a wrong role is refused |
| 5 | Design and front end | `references/design.md` | every page type was viewed at phone and desktop width and passed the design checks |
| 6 | Dashboard, if wanted | `references/discovery.md`, `references/design.md` | each role does its main task with real-sized data, and cannot reach another role's data |
| 7 | Security and infrastructure | `references/infrastructure.md` | no open critical or high finding, and a backup was really restored |
| 8 | Full testing | `references/testing.md` | every form, error page and main journey was tried on a disposable copy |
| 9 | Launch | `references/launch.md` | the owner said yes, the live site was checked from outside, and rollback is known |
| 10 | Learning | `references/lessons.md` | every fault found has a rule or a test that stops it coming back |

Skip a phase only when it does not apply (a one-page site needs no database), and say that you skipped it.

## Rules for every phase

- **Smallest complete version first.** Build what the owner chose. List extra ideas; do not build them.
- **Proof before "done".** Run it, look at it, and report the result. Say plainly what was not tested.
- **Test first** for money, permissions and anything that writes data. For a bug: reproduce it, write the failing test, then fix the cause once, in the shared code.
- **Real content.** Never invent customer reviews, numbers, partners, certificates or photos presented as real. Mark missing content for the owner to supply.
- **Dependencies.** Before adding a package, confirm that it exists, is maintained and is the one you mean: models invent package names. Pin versions in a lock file.
- **Current facts.** Check the official documentation for versions, prices and limits. Do not rely on memory.
- **One branch per change**, small commits, and no secret in the repository, not even in its history.
- **Never test on the live site** beyond reading pages. Attacks, load and form posts belong on a disposable copy.

## The project's memory

Keep two files in the project root, and update them at every gate:

- `PROJECT.md`: the owner's answers, decisions with reasons, the design system, phase status with proof, open questions.
- `LESSONS.md`: one entry per mistake: what happened, why, and the rule or test that now prevents it.

Neither file holds secrets, private addresses or customers' data.

## At the end of each phase

Tell the owner, briefly: what works now, the proof, what was not checked, and the one decision needed next.
