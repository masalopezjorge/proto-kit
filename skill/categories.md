# Question catalog

Status: idea and main flow levels closed on 2026-11-30. Features and variants closed on 2026-12-02. Edge cases closed on 2026-12-21. Connections closed on 2026-12-22. All five levels are closed. Main flow amended on 2026-12-23: the competitor's key screen. Edge cases and connections amended on 2026-12-30, after the first idea through all five levels: the kit proposes the answers, and late features get a version.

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

### Before the screens: the closest competitor's key screen

The key screen is the one where the person gets what they came for. In a tutor that marks exams, it is the marked answer. Before building, the kit looks at how the closest competitor from the market check solves that screen, and says it in three lines, with a link:

1. What it shows.
2. What it lets you do there.
3. What our flow does not have yet.

Then it asks one question: what do you want to keep, and what do you want to do differently?

It uses only what is public: product pages, help pages, store screenshots, videos. It does not sign up or log in. If the screen cannot be seen, it says so and asks the user if they know it. It never guesses. It is a reference, not a design to copy. With no competitor, it is skipped.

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

A feature can also come up later, in levels 4 and 5. It gets the same three things before that level closes, and the user says whether to build it now or leave it as "MVP, not in the prototype". If it is built, its edge cases and connections are asked too.

The effort is a rough estimate, made with no architecture in sight. It is marked as an estimate, and it is the first thing the team corrects.

### E. Each feature that goes in repeats the level 2 cycle

The user gives the steps, the feature gets its own diagram, the screens are generated and walked through with the same questions. Two more, once per feature:

1. Where do you enter from, and where do you return when you finish?
2. Does it change anything on a screen of the main flow?

### F. When to stop

No limit on the number. Two brakes, both warnings:

- If the user cannot give the steps of a feature precisely, the kit says so and offers two ways out: leave it on the list, or add a generic version marked as such.
- At three features on top of the main flow, the kit says so once and asks whether to go on.

API connections, server responses and long waits belong to level 5 (connections) and to the "for the team" list.

### G. If a feature is an agent

Before its steps, the kit asks three questions to define it:

1. What is it for, in one line?
2. Is it a chat on the side, or does it act inside the product (clicks, fills in, draws)?
3. What can it take in: text, screenshots, files?

Where it gets its information, which tools it uses and which backend algorithms it calls belong to level 5.

In the prototype the agent is simulated, with answers written in advance. It shows the flow and how the agent fails. It does not measure the agent.

## Level 4: edge cases

Edge cases are here to sharpen the definition, not to test the product. The prototype has no backend: nothing real can break. One filter for the whole level: a case goes in only if its answer changes a screen or the definition.

Robustness checks go to `for-the-team.md` as QA work for the built product: many clicks, real latency, file size, very long inputs.

### A. The kit proposes, the user accepts

For each flow, the kit proposes up to five cases, each with one line of why and a proposed answer: what the user of the product would see. They are ordered by how much they would change the definition. They go in one message, and the user answers them together: OK, what they want instead, or out. They can add their own.

Reacting to a proposal is faster than answering from nothing. Nothing is written until the user says OK.

### B. Four fixed lenses

- No data. The screen the first time, or when there is nothing to show.
- Bad input. Wrong format, missing field, a value that makes no sense.
- Limits with a threshold. A number above which the product behaves differently. Shown as a range, not as an error. Example: green below 500 items, amber from 10,000, red from 15,000.
- Leaving the path. The user goes back, skips a step or stops halfway.

If a feature is an agent, four more:

- It gets it wrong.
- It is asked about something else.
- It does not know, or cannot do it.
- It takes long.

### C. A screen state or a line in the spec

- The case falls on the main flow and can be seen: it becomes a state of that screen. Each screen with states has a switcher (normal, empty, loading, error, limit), instead of new screens.
- Anything else: one line in `spec.md`, as "if X happens, the system does Y" (the EARS form for unwanted behaviour).

### D. Testing the agent

The agent is tested against what is already written: the spec and, if there is one, the list of frequent questions. Those answers are the test set. For each agent case accepted, the prototype shows what the product does when the agent fails: it says it does not know, it points to the source, it hands back to the user.

### E. When to stop

When the user says enough, or when the five proposals of each flow have been accepted or rejected. It is a prototype: the aim is a middle point, not full coverage.

## Level 5: connections

A connection is anything that would need a backend: an outside service, the customer's data, an export, an agent's sources and tools. In the prototype all of them are simulated. The aim of this level is to make visible the work that a working-looking screen hides, not to make it work.

### A. Inventory

The kit lists the connections the flows need, with five fixed lenses:

- Outside services. Payments, email, sign-in, maps.
- The customer's data. Spreadsheets, an ERP, files they already have.
- What goes out. Exports, and what is handed to another product or another person.
- The agent, if there is one. Where it gets its information, which tools it uses, which backend algorithms it calls.
- Generic. Accounts, roles, notifications, settings.

They are drawn as boxes beside the flow diagrams, linked to the step that needs them. One that serves several flows appears in each. The user says OK or adds and removes.

### B. Four questions per connection

The kit asks only what the product owner decides, each question with a proposed answer to accept or change:

1. What data or service is needed, and what for?
2. How up to date does it have to be?
3. Who can see it or use it? Roles and permissions.
4. What does the user see while waiting, and if it fails?

What the team decides is not asked. It goes to `for-the-team.md` as open questions: which system the data comes from, how it is sent, how long it really takes, its limits, and the accounts and keys it needs.

### C. In the prototype

- On the main flow, the connection is simulated inside the screen, with believable data. Where the data comes from is shown when it matters to the user.
- A simulated wait is the loading state of the level 4 switcher.
- A failed connection is one line in `spec.md`, unless it was accepted as an edge case in level 4. The line says a connector is needed there.
- Generic connections get no screen. They appear only in the diagram and in `for-the-team.md`.

### D. What it writes

A table in `for-the-team.md`, one row per connection: what it is, what the product needs from it, how up to date it has to be, who sees it or uses it, who owns it, what happens when it is not available, and how it was simulated.

### E. When to stop

When every connection in the inventory has its row, and every feature that came up on the way has its version. There is no cap on the number: an inventory is either complete or not useful. The four questions per connection are the brake.
