# Question catalog

Status: idea and main flow levels closed on 2026-11-30. Subflows, edge cases and connections are not defined yet.

## Level 1: idea

### A. Asked to the user

Answered from memory, with no research. Short answers.

1. What problem does it solve?
2. Who has that problem? One specific person, not a segment.
3. How does that person solve it today?
4. What goes in and what comes out? (Example: a filled-in exam paper goes in, a question-by-question correction comes out.)
5. What will you be able to do with the product? A numbered list of cases.
6. What will it not do?
7. What would you need to see in the prototype to say it works?

### B. Quick market check, done by the kit

The kit first asks: do you know a competitor? If not, it proposes some. Then it answers each point in one sentence, with a link to the source. Anything it cannot source is marked as an assumption.

1. Competitors, and how close they are.
2. How you differ.
3. Why this has not been done before, or why now.
4. The person: can they pay for it, are they comfortable with technology, how much is there to learn. And who pays, if it is someone else.
5. What it costs them to switch from what they use today.

Left out on purpose: market share and how easy the person is to reach with marketing. One unsourced sentence on either is not evidence.

The check is a warning, not a gate. It ends with: do you go on, knowing this?

### C. Flow diagram, before the first screen

The user gives the steps of the main flow ("step 1, step 2, if yes, if no"). The kit draws them as boxes and arrows. The user says OK or says what they want instead. The prototype is generated only after that.

### D. Close, after the walkthrough

Six criteria adapted from spec-kit's `assess` extension, each rated strong, sufficient, weak or unknown, with what came up in the walkthrough as evidence:

1. Is the problem real?
2. How much evidence is there?
3. What is it worth, against the cost of not doing it?
4. Is it feasible in the time available?
5. Does it fit the strategy?
6. Are the risks understood?

The result is go on, clarify first, or drop. One hard rule, taken from `assess`: without at least sufficient evidence, the result is never "go on".

## Level 2: main flow

The main flow is one happy path, with no improvising. Everything else is set aside. It is closed when it can be told at the first try.

### A. On every screen, the kit speaks first

It says in one line why the screen exists, what goes in and what comes out. Then it asks: what did you expect here? The user says OK or says what they want instead.

### B. One more question per screen, by type of step

Only one, chosen by what the step is.

- Input step: how does this arrive in real life? Which device, which format, by hand or uploaded.
- Output step: is this what you need to get, and what do you do with it next?
- Yes or no point: is this the moment to ask, and what happens on "no"?
- Any other step: is the next click obvious, with nothing to choose between?

### C. One layout question, on the first screen only

Does the split of the screen fit? Where the inputs go, where what is happening goes, where the outputs go. It repeats on every screen, so it is asked once.

Looks are not a question. The user corrects them with "what I want instead" whenever something is off.

### D. Two parking lists, open during the whole walkthrough

- For the team: technical limits. File size and formats, where the data lives, agent latency, accounts, security. They do not slow the prototype down. They go to `for-the-team.md`.
- For later: other features and other pains of the same person. They are the input of the next level.

When an answer belongs to one of the lists, the kit notes it and moves on.

### E. Three questions after the walkthrough

1. Tell me the flow in three sentences, the way you would present it.
2. Which step rests on the biggest assumption?
3. Is there a step you cannot reach from the previous one unless something else happens first?

The level closes when the user and the kit agree and the answer to the first question comes easily. That answer opens `for-the-team.md`. The kit recommends showing the flow to two or three people, and cannot check that itself.

### What it writes

Each step with an OK goes to `spec.md` as "when X happens, the system does Y" (the EARS format used by Kiro). The happy path is the top priority user story, in spec-kit terms.
