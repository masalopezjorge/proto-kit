# Basecoat 1.3.0 cheat sheet

Read this before writing any screen. Three mistakes come out by default when writing from memory:

1. **Variants are attributes, not classes.** `btn-outline`, `badge-secondary` and `alert-destructive` are the pre-1.0 names and have no style here.
2. **There are no Tailwind utilities.** `flex`, `grid`, `gap-4`, `p-6`, `w-full`, `text-sm` do nothing. Use `layout.css`: `stack`, `stack-sm`, `row`, `between`, `end`, `cols-2`, `cols-3`, `title`, `figure`, `muted`, `num`, `main-action`, `actions`. For anything else, write a rule in `layout.css` or an inline style with the theme variables (`--primary`, `--muted-foreground`, `--border`).
3. **A class of your own can be a Basecoat component.** A sheet of paper called `sheet` is invisible: Basecoat's `sheet` is a panel that starts hidden. The same goes for `drawer`, `dialog`, `alert-dialog` and `command-dialog`. Other names do not hide the content but restyle it: `item`, `message`, `marker`, `label`, `command`, `chart`, `trace`, `popover`, `toast`, `attachment`. Before naming a class, check that `grep -c '\.name\b' vendor/basecoat.min.css` gives 0, or name it after the product: `exam-page`.

## Variants

| Class | `data-variant` | `data-size` |
|---|---|---|
| `btn` | primary (default), secondary, outline, ghost, link, destructive | xs, sm, lg, icon, icon-xs, icon-sm, icon-lg |
| `badge` | primary (default), secondary, outline, ghost, link, destructive | |
| `alert` | destructive | |
| `card` | | sm |
| `item` | default, outline, muted | xs, sm |
| `bubble` | default, secondary, muted, tinted, outline, ghost, destructive | |

## Markup

```html
<div class="card">
  <header><h2>Title</h2><p>Description</p></header>
  <section>Content</section>
  <footer>Buttons</footer>
</div>

<div class="field"><label for="a">Label</label><input class="input" id="a" type="text"><p>Hint</p></div>
<div class="field"><label for="b">Label</label><select class="select" id="b"><option>One</option></select></div>
<div class="field" data-orientation="horizontal"><input class="input" id="c" type="checkbox" role="switch"><label for="c">Switch</label></div>
<div class="field" data-invalid="true"><label for="d">Label</label><input class="input" id="d" type="text" aria-invalid="true"><p role="alert">What is wrong</p></div>

<div class="alert" data-variant="destructive"><h2>Title</h2><section>Text</section></div>

<div class="table-container"><table class="table">thead and tbody</table></div>

<div class="tabs">
  <nav role="tablist"><button role="tab" id="t1" aria-controls="p1" aria-selected="true">One</button></nav>
  <div role="tabpanel" id="p1" aria-labelledby="t1">Content</div>
</div>

<div class="empty"><header><h3>Nothing yet</h3><p>Text</p></header><section>Button</section></div>
<div class="progress"><span style="width: 60%"></span></div>
<div class="skeleton" style="height: 1rem; width: 60%"></div>

<dialog class="dialog" id="dlg" aria-labelledby="dlg-t"><div>
  <header><h2 id="dlg-t">Title</h2><p>Text</p></header>
  <section>Content</section>
  <footer><button class="btn" type="button" onclick="this.closest('dialog').close()">Close</button></footer>
</div></dialog>

<article class="item" data-variant="outline">
  <figure><span class="avatar"><span>MR</span></span></figure>
  <section><h3>Title</h3><p>Text</p></section>
  <aside><button class="btn" data-size="sm" type="button">Action</button></aside>
</article>

<!-- chat, for a simulated agent -->
<div class="message"><div><div class="bubble" data-variant="muted"><div>Agent</div></div></div></div>
<div class="message" data-align="end"><div><div class="bubble"><div>User</div></div></div></div>
```

The menu (`sidebar`, `scrollbar`, `topbar`, `menu-button`) is already in the shell: only change its links. That shell is for a computer. For a tablet or a phone, see "Device". For rounder corners, set `--radius` next to `--primary` in `index.html`.

Open a dialog with `document.getElementById('dlg').showModal()`. Dark mode is `<html class="dark">`: change `--primary` and `--primary-foreground` in `index.html` too, or the main button is black on black.

## Device

The shell is a web page with a side menu. If the product is used on a tablet or a phone, change it before writing the first screen:

1. `<body data-device="tablet">` or `<body data-device="phone">`. Buttons and fields grow to finger size, and the phone shows as a narrow column on a computer.
2. Delete the whole `<aside class="sidebar">` and the `<div class="topbar menu-button">`. Put this before `<main>`:

```html
<header class="appbar"><strong>Product name</strong><span class="muted">What matters during the task: time left, step 2 of 5</span></header>
```

A chat or any other panel that stays open goes next to `<main>`, on any device. The state switcher moves to the left on its own:

```html
<div class="with-panel">
  <main>screens</main>
  <aside class="side-panel stack-sm" aria-label="Tutor">chat</aside>
</div>
```

## Five UX rules

They apply to every screen. If the user asks for something else, the user wins.

1. **One main action per screen.** Only one `btn` with the default variant, the rest `outline` or `ghost`. It carries the class `main-action` (taller, and full width on a phone) and sits right after what the user has just read or filled in, not in a far corner. It is always in view: if the page can be longer than the window, put it in a bar at the bottom, as the last thing in its screen or state, with at most one other button:

```html
<div class="actions"><button class="btn main-action" type="button">Next question</button></div>
```

2. **Few choices at once.** Around three visible options per decision. If there are more, show the usual ones and put the rest behind "More". Never drop an option the user asked for.
3. **Every action answers.** If the click stays on the screen, `<button class="btn" type="button" data-done="Saved">Save</button>` changes its text for a moment. If it goes to another screen, that screen says what has just happened.
4. **No silent waits.** The prototype answers at once. Where the real product will take more than about half a second (an agent, a file, an outside service), add a loading state that says what it is doing.
5. **One thing in focus.** A short decision that interrupts goes in a `dialog`, which dims the rest. Never a dialog on top of another, and no dialog for something that fits on the screen.

No decorative animation: the prototype is there to test the flow.

## States

One `<div data-state="normal" data-label="Normal">` per state inside the screen, all of them with a label and the normal one first. Everything else in the screen shows in every state. The name is short, with no spaces or accents (`empty`); the label goes in the user's language. `app.js` draws the switcher when there are two or more. `#result/empty` opens a screen in a state.

When the layout stays and only some data changes, do not write empty blocks. List the states on the screen, `name: Label` separated by `|`, and say in which ones each piece shows. What has no `data-in` shows in all of them:

```html
<section class="screen stack" id="summary" data-states="normal: Normal | over: Over 2 hours | blank: Mostly blank">
  <p class="figure"><span data-in="normal over">61 of 80</span><span data-in="blank">9 of 80</span></p>
  <p data-in="over">You went 12 minutes over.</p>
</section>
```

Do not wrap that content in a `normal` block: it would disappear in the other states. If a screen already has blocks and a new state only changes data, add `data-states` with every state, the ones with a block included, and `data-in` on the data outside the blocks.
