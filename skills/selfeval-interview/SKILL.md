---
name: selfeval-interview
description: Interviews the user about their job, day-to-day work, goals, wins, growth and next year so a self-evaluation can be drafted. Reads the materials and document folders first, asks only about gaps, and offers a recommended answer plus alternatives and a free-text option for every question. Use when a self-evaluation or performance review lacks context, when starting a review workspace, or when the user says "interview me", "ask me questions" or "help me remember what I did this year".
---

# Interview for the self-evaluation

Progressive: what the user already gave decides the next question. Short rounds, concrete options, notes saved
after every round.

## Loop

1. **Read first.** `review.toml`, everything in `materials/`, `notes/*.md`, and the folders and repositories in
   `[sources]`. Skim document folders by file name and headings; open only files that look like this period's work.
2. **Map the gaps.** For each topic in [TOPICS.md](TOPICS.md), mark known, partial or missing. Show the map in
   one short table so the user sees what you already know.
3. **Ask one round.** 3 to 5 questions on one topic, the most valuable gap first. Read only that topic's section
   of TOPICS.md. Every question follows the format below.
4. **Save.** Write the answers into `notes/profile.md`, `notes/goals.md`, `notes/evidence.md` (label: Reported)
   and `review.toml` (`[review]`, `[limits]`, `[sources]`, `[privacy]`, `[[questions]]`). Quote the user's words.
5. **Follow the lead.** New folders or links: read them before the next round and turn what you found into
   options. A vague story: one follow-up round for that story only (part, result, number, stage, who confirms).
6. **Stop** when the exit check passes, or the user says draft now. Hand off to `selfeval-evidence`.

## Question format

Use the harness's structured question tool when there is one (Claude Code `AskUserQuestion`, omp `ask`);
otherwise numbered options in chat.

```text
Q2. Which result should lead your first outcome?
  1. Cut support-ticket triage time with the RAG assistant (recommended: largest measured change, in your design doc)
  2. Shipped the evaluation harness the team now runs on every release
  3. Onboarded two new engineers to the model-serving stack
  4. Something else (type it)
```

- First option is your recommendation, built from what you read; say why in a few words.
- 2 to 4 grounded options, then a free-text option. Multi-select when several apply (stories, values, sources).
- Never offer an option you cannot ground. With no material yet, keep the format and ground the options in
  common answers or in how to answer: "1. Paste it now (recommended) 2. Point me to a file 3. Use typical examples
  for your role 4. Skip for now 5. Type your own".
- Accept "skip", "not sure" and rough notes. Mark unsure facts `(confirm)`; never guess.

## Round 1 (always)

Ask only what unlocks everything else:

1. What is this for? Options: annual self-evaluation (recommended unless materials say otherwise), mid-year
   check-in, promotion case, other.
2. The form: paste the questions and limits, pick a preset (`default`, `simple`), or "not sure yet".
3. Where does your work live? Multi-select with a path field: architecture or design-doc folders, other document
   folders (specs, slides, notes), repositories and git usernames, ticket trackers, a brag doc. Record in `[sources]`.
4. Drop or point to anything else: goal plan, values, level guide, last review, feedback (save under `materials/`).

Read everything named in round 1 before round 2. Then pick the next topic by gap value: role and goals, then
stories, then numbers, people and influence, growth, values, setbacks, next year, boundaries.

## Exit check

- [ ] Review type, form questions, limits and deadline in `review.toml`
- [ ] Role, level, team and what the team is measured on
- [ ] Goal plan with a status per goal
- [ ] At least 5 candidate stories, each with your part, a result, a stage and an evidence pointer or `(confirm)`
- [ ] Values or expected behaviors, with definitions, if the form asks about them
- [ ] Next-year direction and support needed
- [ ] Privacy list: names and terms to keep out
