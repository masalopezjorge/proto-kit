# proto-kit

A Claude Code skill that turns a product idea into a clickable prototype, and asks its questions on the prototype itself.

Most tools that ask questions before coding ask them about text. It is easy to say yes to a sentence and change your mind when you see the screen. proto-kit builds the screens first, walks you through them one at a time and asks: what did you expect here?

It is the step before [spec-kit](https://github.com/github/spec-kit). You bring an idea, and you leave with a prototype, a spec that spec-kit can continue, and an honest verdict: go on, clarify first, or drop.

## How a session goes

1. **The idea.** Seven short questions: the problem, who has it, how they solve it today, what goes in and what comes out.
2. **A quick market check.** Who already does this, with a link for each claim. It is a warning, not a gate.
3. **The flow.** A diagram of boxes and arrows. You say OK, or what you want instead.
4. **The key screen.** Before building, a look at how the closest competitor solves the screen that matters most. You say what to keep and what to do differently.
5. **The prototype.** Static HTML with made-up data, for a computer, a tablet or a phone. The browser reloads on its own after each change.
6. **The walkthrough.** One screen at a time. An OK becomes a line in the spec. A change is made before you go on, and is noted with your words.
7. **The verdict.** Six criteria, rated with what came up in the session. Without enough evidence, it never says "go on".

You can also stop after the market check, with no prototype, to sort through several ideas.

## Install

You need [Claude Code](https://claude.com/claude-code) and Python 3. There is nothing else to install.

```
git clone https://github.com/masalopezjorge/proto-kit.git
mkdir -p ~/.claude/skills
ln -s "$(pwd)/proto-kit/skill" ~/.claude/skills/proto-kit
```

Then, in Claude Code:

```
/proto-kit an app to split the bills of a shared flat
```

It speaks your language, and writes the files in it too.

## What you get

A folder for each idea, with its own git history:

| File | What is in it |
|---|---|
| `idea.md` | Your answers, the market check and the verdict |
| `flows.md` | The diagram and its steps |
| `spec.md` | The requirements, in spec-kit format, each one tied to a step |
| `decisions.md` | What you changed in the walkthrough, and why |
| `for-the-team.md` | Technical limits, and features for later |
| `prototype/` | The screens. Open `index.html` with a double click |

## Status

The idea, the main flow and the verdict work. Three more levels are designed but not built: features and variants, edge cases, and connections. Their questions are in [`skill/categories.md`](skill/categories.md). They are on hold until a real idea needs them.

It is for new products and throwaway prototypes. It does not add features to an existing product, and the prototype is not code to build on.

## Credits

- The six criteria of the verdict are adapted from spec-kit's `assess` extension. The format of the spec is spec-kit's.
- The "when X happens, the system does Y" lines are EARS, the format Kiro uses.
- The screens use [Basecoat UI](https://basecoatui.com), included under its [MIT license](skill/prototype/vendor/basecoat-LICENSE.md). The diagram uses [Mermaid](https://mermaid.js.org).

## License

[MIT](LICENSE).
