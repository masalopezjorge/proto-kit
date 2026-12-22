# Basecoat 1.3.0 cheat sheet

Read this before writing any screen. Two mistakes come out by default when writing from memory:

1. **Variants are attributes, not classes.** `btn-outline`, `badge-secondary` and `alert-destructive` are the pre-1.0 names and have no style here.
2. **There are no Tailwind utilities.** `flex`, `grid`, `gap-4`, `p-6`, `w-full`, `text-sm` do nothing. Use `layout.css`: `stack`, `stack-sm`, `row`, `between`, `end`, `cols-2`, `cols-3`, `title`, `figure`, `muted`, `num`. For anything else, write a rule in `layout.css` or an inline style with the theme variables (`--primary`, `--muted-foreground`, `--border`).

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

The menu (`sidebar`, `scrollbar`, `topbar`, `menu-button`) is already in the shell: only change its links. For rounder corners, set `--radius` next to `--primary` in `index.html`.

Open a dialog with `document.getElementById('dlg').showModal()`. Dark mode is `<html class="dark">`.

## States

One `<div data-state="normal" data-label="Normal">` per state inside the screen. `app.js` draws the switcher when there are two or more. `#result/empty` opens a screen in a state.
