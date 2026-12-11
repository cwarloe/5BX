# Production registry

**People look at three things:** the images, the videos, and the prompts that worked (with which system). Those live in Drive, in the traveler, and in `python3 tools/attempts.py worked`, which prints only the working prompts and clips, by movement. Everything else here (defect tags, rejects, inputs, frame numbers) is machine-side, for the agent to read before the next attempt.

`attempts.jsonl` is the **attempt catalog**. It has one record for every generation or edit attempt, good or bad: the movement unit, provider, model, settings, exact inputs (Drive IDs and frame numbers), exact prompt, output Drive ID, verdict (`keep` / `partial` / `reject`), defect tags, what was harvested, and a one-line lesson. Media stays in Drive.

**Read before you generate:** `python3 tools/attempts.py lookup --unit C1_EX05 --provider grok`. **Write after:** `python3 tools/attempts.py add ...` (see `--help`). Defect vocabulary: `python3 tools/attempts.py tags`.

**First-try ladder for a movement unit** (owner, 2026-12-10):
1. Try one long take (10–15 s) that might loop as it is. Catalog it whatever the result.
2. If it doesn't loop cleanly, harvest it: reps, stretches and hub or endpoint frames.
3. Fill the gaps with the hub method or pinned bridges (see `../PROMPT_LIBRARY.md`).

The asset registry (accepted stills and clips keyed by Drive ID, with parents and QA status) will sit alongside this file. Until then, records reference Drive IDs directly.
