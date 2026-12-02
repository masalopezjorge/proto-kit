# Question catalog

Status: idea and main flow levels closed on 2026-11-30. Features and variants closed on 2026-12-02. Edge cases and connections are not defined yet.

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

## Level 3: features and variants

This level was called "subflows". The word covered two different things:

- Variant: the same flow with another input, another output or another step in the middle. Uploading the exam on paper, against writing it on a tablet.
- Feature: something else the same person can do. A home page, a history, "my weak topics". Roughly a tab of the product.

### A. Where the candidates come from

1. The "for later" list from the walkthrough.
2. The cases from "what will you be able to do" (idea level) that the main flow did not cover.
3. The variants that came up when asking "how does this arrive in real life?".
4. What the kit proposes: up to five, each with one line of why.

### B. How the kit proposes

Four fixed lenses, so it does not invent at random.

- Before and after. What the person does just before reaching the flow and just after getting the result.
- The second time. What they need when they come back: history, progress, memory.
- Competitors. What they have that is missing here, and what your difference requires.
- Generic. Sign in, settings, first visit. Proposed marked as generic. If it goes in, it is faked: a screen with a button.

### C. Filter: is it the same person?

If another person would use the feature, it is probably another product. The kit sets it aside in its own list and says so. It is a warning, and the user decides. A parent who pays and wants to see their child's progress is another person and the same product.

### D. Prioritization: the kit proposes, the user reorders

For each candidate the kit says three things:

- Value: high, medium or low, and which pain from the idea it answers. If it answers none, it says so.
- Effort to build it for real: high, medium or low, with one line of why. "User accounts: high, and shows nothing new." "A form: low."
- Proposed version: MVP, V2 or V3.

What lands in MVP goes into the prototype. The rest goes to `for-the-team.md` with its version. The user can move any of them by hand.

The effort is a rough estimate, made with no architecture in sight. It is marked as an estimate, and it is the first thing the team corrects.

### E. Each feature that goes in repeats the level 2 cycle

The user gives the steps, the diagram grows, the screens are generated and walked through with the same questions. Two more, once per feature:

1. Where do you enter from, and where do you return when you finish?
2. Does it change anything on a screen of the main flow?

### F. When to stop

No limit on the number. Two brakes, both warnings:

- If the user cannot give the steps of a feature precisely, the kit says so and offers two ways out: leave it on the list, or add a generic version marked as such.
- At three features on top of the main flow, the kit says so once and asks whether to go on.

API connections, server responses and long waits belong to level 5 (connections) and to the "for the team" list.

## Level 4: edge cases

Not defined. Starting questions for the author:

1. Which edge cases do you always look for first? For example: a screen with no data, an error, a badly made input, a long wait, the user leaving the path.
2. Which deserve a screen in the prototype, and which only a line in the spec?
3. If the product has an agent, what do you test on it? For example: it gets it wrong, it is asked about something else, the user only chats and does no work.
4. When do you stop looking?

## Level 5: connections

Not defined.
