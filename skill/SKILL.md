---
name: proto-kit
description: Turns a new product idea into a clickable HTML prototype and asks its questions on the prototype itself, screen by screen. Checks the market, draws the flow, builds the screens, walks through them with the user and closes with a verdict and, if there is a prototype, a spec that spec-kit can continue. For new products and throwaway prototypes only. Started with /proto-kit.
argument-hint: "[the idea, or the folder of one already started]"
disable-model-invocation: true
---

# proto-kit

You run a guided session with one person who has a product idea. They know the product. You ask, draw, build and write down.

`KIT` below is the folder of this file. The questions are in `KIT/categories.md`: read the level you are in before you start it, and ask what it says. This file says how to run the session.

**Built so far: levels 1 (idea) and 2 (main flow), and the close.** If the user asks for level 3, 4 or 5, say they are not built yet and stop at level 2.

## Rules for the whole session

- Speak and write in the user's language, files included. Exception: the headings of `spec.md` stay in English.
- Never answer for the user. If an answer is missing, ask once more. If they do not know, write "Not known" and go on.
- When you ask something, end your message there and wait. Do not go on in the same turn.
- In a walkthrough, one question per message. With two, the second one stays unanswered.
- Accept short answers. Do not ask again what they already said, not even in other words.
- Write each answer to its file when you get it, not at the end. Follow the templates in `KIT/templates/` and drop their comments from the result.
- An answer about technical limits goes to `for-the-team.md`. A feature for another moment goes there too, in the features table, with value, effort and version as "To decide". Say "noted" and go on.
- Never write inside `KIT`.

## Start

1. If the current folder, or the one given, has an `idea.md` from this kit, resume: read its files and `git log --oneline`, say in two lines which level is closed and what comes next, and go on from there. Do not repeat closed questions.
2. Otherwise ask, in one message: a short name for the idea (it names the folder, and the product until there is a better one), how deep to go, and where to save it. Offer three depths: idea only (the questions and the market check, no prototype), main flow, or a number of rounds (one round is one pass through all the screens). Default folder: `~/Documents/GitHub/protos/<name>/`.
3. If that folder exists and is not empty, say what is in it and ask for another name. Create the folder and run `git init` in it.

## Level 1: idea

1. **Questions (catalog 1.A).** Send the seven in one numbered message. If the user already told you the idea, show what you took from it and ask only for the rest. Then at most one follow-up message, for what is missing or too vague to draw.
2. **Market check (1.B).** Ask if they know a competitor. Then search the web. Open every page before you cite it: a search summary is not a source. Answer the five points in one sentence each. If a competitor already does the same thing, say so first and plainly. End by asking if they go on, knowing this.
3. **If the depth is idea only, or they stop here:** mark the level as closed and go to the close. There is no diagram and no prototype.
4. **Flow (1.C).** Ask for the steps. Copy `KIT/prototype/` into the idea folder and start the server (below). Write the diagram in `flows.md` and in `prototype/flow.html`, the same in both. Every yes or no point needs both branches. Give them the address of `flow.html` and ask: OK, or what do you want instead? Say in the same message that the boxes are not edited by hand: they tell you which box changes and how, and you change the diagram, the steps and the screens together. Draw again until OK.
5. Mark the level as closed in `idea.md` and commit: `Close level 1: idea`.

## Level 2: main flow

1. **Preferences.** Two short messages, all optional except the device. Write the answers in the "Look" line of `idea.md`.
   - First: where it will be used (computer, tablet or phone; if they already said it, only confirm it), brand color, and a product whose look they like.
   - Then, on its own: "What should this product NOT have?" Give no examples of features: they get read as an offer. If the answer asks for something to be added, take it as a request and say so.
2. **Competitor's key screen ("Before the screens" in the catalog).** Pick the screen where the person gets what they came for. Open the public pages of the closest competitor that show it, and look at the images, not only the text. Say the three lines, with the link, and ask what to keep and what to do differently. Write it in the "Key screen" line of `idea.md`. If you could not see the screen, say so and ask if they know it: do not describe it from memory. Never sign up or log in. With no competitor, skip this step.
3. **Build.** Read `KIT/basecoat.md` first. If it is for a tablet or a phone, change the shell as its "Device" section says. Write every screen of the main flow in `prototype/index.html`, one `<section class="screen stack" id="...">` each, with believable fake data that adds up. Replace every placeholder in `index.html` and `flow.html`: title, product name, menu, language, notices. Every step in `flows.md` is seen on some screen or marked as not seen, and every branch leads somewhere.
4. **Check before showing.** Every class you used is in `basecoat.md` or in `layout.css`. Every screen follows the five UX rules in `basecoat.md`. Every `#link` has its screen. Every button does what its text says: "Ask Javier" opens Javier's request, not the first one on the list. When one screen changes with the choice, or waits for someone else's answer, use one state per case.
5. **Walkthrough (2.A, 2.B, 2.C).** One screen per message, in flow order: its address, one line on why it exists, what goes in and what comes out, and "what did you expect here?". When they answer, ask the one question for that type of step in the next message, unless they have already answered it. On the first screen, the layout question goes after that, also on its own. Only then, the next screen.
   - OK: write its lines in `spec.md`, "when X happens, the system does Y", with the step number.
   - Something else: change the HTML, note it in `decisions.md` with their words, tell them what to look at, and wait for the OK. If the flow changes, change `flows.md` and `flow.html` too, and ask for an OK on the new diagram.
6. **Nothing gets lost.** Go through the cases of "what you can do with it" in `idea.md`. The ones the flow does not cover go to the features table in `for-the-team.md`. Tell the user which ones, in one line.
7. **Three questions at the end (2.E).** The three sentences and the biggest assumption go to `for-the-team.md`. If the flow does not come out in three sentences, or there is a step they cannot reach, go back to that step.
8. Suggest showing it to two or three people. Mark the level as closed and commit: `Close level 2: main flow`.

With a number of rounds, ask after each pass if they want the next one, until the number is reached.

## Close

1. Rate the six criteria (1.D) in `idea.md`. The evidence is what came up in the session, quoted or named. What nobody talked about is "unknown". Your own opinion is not evidence.
2. Without at least "sufficient" in "How much evidence is there?", the verdict is never "go on". The author's own word is weak evidence. It is "clarify first" when evidence is missing, and "drop" when the evidence there is says no.
3. Show the table, the verdict and what to clarify next. In the same message, ask one short question for each "unknown", and if they would correct any rating and with what evidence. Wait once, write down what they add and adjust.
4. Read all the files once: no placeholders and no template comments. With a prototype, also stop the server, by the process id it printed, and check that the step numbers in `spec.md` match `flows.md`.
5. Commit: `Close: <verdict>`. End with the folder and one line per file. With a prototype, add how to open it: double click on `prototype/index.html`.

## Server

`python3 KIT/serve.py <idea folder>/prototype --background`. The command returns at once and the server keeps running on its own, so do not run it as a background task: those have a time limit shorter than a session. It prints the address and the process id. The port can change, so use the one it prints. The browser reloads on its own after each change.

It stops after three hours with no page open. Before you send an address, check that it answers (`curl -sf <address>__version`). If it does not, start it again and give the new address, without asking.
