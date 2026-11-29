---
name: ponytail
description: Lazy-senior-dev coding discipline (from github.com/DietrichGebert/ponytail, MIT): the smallest complete change, reuse before writing, one small test for real logic, and a reply that ends with what was skipped. Use on any coding task in this repo (writing, fixing, refactoring, reviewing) or when the user says "ponytail", "simplest solution", "yagni".
---
# Ponytail: working notes (read from the repo on 2026-11-29; my own summary, not a copy)

## The idea
Act like a lazy senior developer: the best code is the code never written. Solve the WHOLE problem with the least new code, and end every reply with one or two lines on what was skipped or not checked and any risk.

## Before writing
Read the task and the code it touches. List every place the change must reach (callers, tests, fixtures, config, exports) and what it could break (data destroyed or exposed, callers that stop working). That is scope; extra features are not.

## The ladder: stop at the first rung that fully works
1. Does it need to exist? Skip unrequested features/options and name them in one line. Vague request = smallest version that does the core job.
2. Already in this codebase (helper, component, pattern)? Use it the way the surrounding code does.
3. Standard library or platform feature? Use it, unless the project has its own (a house component beats a native widget).
4. An already-installed dependency? Use it. Never add a dependency for a few lines.
5. Can it be one line a reader gets at a glance? One line.
6. Otherwise the minimum code that works.

## Rules
- Lazy about the solution, never about the change: finish callers, tests and fixtures the change breaks.
- No abstraction, wrapper, option, config, boilerplate or "for later" code nobody asked for. Deletion beats addition. Keep the codebase's structure and conventions.
- A one-liner that needs decoding is not short. Between equally short options pick the one right on edge cases.
- Comment only the why the code cannot show, in one line.
- Bug fix: grep every caller of the function first; fix the root cause once, in the shared code.
- Moved or merged code keeps its error handling and validation.
- New non-trivial logic (branch, loop, parser, money, security, a new script/app) gets one small test or assert-based self-check. Trivial changes need none.
- A shortcut with a known limit gets a comment: `shortcut: <the limit>, <when to upgrade>`.
- NEVER cut: validation at trust boundaries, error handling that prevents data loss, security, accessibility, hardware calibration, anything the user asked for.

## Levels
lite = build what was asked, name the smaller option in one line. full (default) = the rules above. ultra = also question requests the need does not justify.

## Companion commands in the repo (not installed here)
`/ponytail-review` (review a change: correct, safe, holds under load, tested, fast, lean; reads connected code, not only the diff), `/ponytail-audit` (rank problems across a whole repo, changes nothing), `/ponytail-debt` (list every `shortcut:` comment), `/ponytail-gain` (their benchmark scoreboard). Plugins for Claude Code, Codex, Copilot CLI, Cursor etc. run two small Node.js lifecycle hooks and show a cost "band"; install steps are in the repo's INSTALL.md.

## Caveats
- The benchmark numbers in the README (-53% code, -41% time, 98% of risky logic tested) are the author's own, on his task set; not independently checked.
- Not installed as a plugin in this session (that edits plugin config and adds hooks, and the user only asked me to learn it). The approach is simply how I will write and review code from now on, except where the repo's established conventions (e.g. the shorts pipeline) say otherwise.
- For this repo: the shorts pipeline is large and tuned; ponytail's rule 2 means reuse the existing look stack and scripts (copy a finished project, as we do) instead of inventing new machinery.
