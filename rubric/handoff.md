# Handoff rubric: `HO`

*Could a stranger pick up the repo and build, test and change it, without asking you?*

This is the dimension the journal entry is really about. Everything else is graded on the work. This
one is graded on what the work costs the next person.

## Metrics and caps

| Metric | Cap |
|---|---|
| Gate doc missing its baseline numbers, or numbers that do not match a fresh run | → **2** |
| A design decision visible in the files with no recorded reason (a stackup, a DNP, a value off the datasheet's suggestion) | > 2 → **3** |
| Outputs (PDF, BOM, renders, STEP) missing or older than the source they are exported from | → **3** |
| A commit message or PR that says what the ideal fix would be, rather than what the change actually did | any → **3** |
| Test points without a bring-up procedure saying what to measure there and what to expect | → **3** at EVT |

## Anchors

- **5:** A new engineer could clone it, find the current state in five minutes, order a build and
  bring it up from the docs alone.
- **4:** They would have a few questions, and the answers would all be somewhere in the repo.
- **3:** They would have to ask you things the repo should have told them.
- **2:** The repo says one thing and the files say another.
- **1:** They would have to reverse-engineer it.
