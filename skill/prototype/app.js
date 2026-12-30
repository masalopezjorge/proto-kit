// Shows one screen at a time from the URL hash: #screen or #screen/state.
(() => {
  const screens = [...document.querySelectorAll('.screen')];
  const switcher = document.createElement('div');
  switcher.className = 'switcher';
  switcher.setAttribute('role', 'group');
  switcher.setAttribute('aria-label', 'Prototype states');
  document.body.append(switcher);

  function show() {
    const [id, wanted] = decodeURIComponent(location.hash.slice(1)).split('/');
    const screen = screens.find(s => s.id === id) || screens[0];
    if (!screen) return;
    screens.forEach(s => { s.hidden = s !== screen; });

    // States come from data-states="normal: Normal | over: Over time" on the screen or, without it, from its data-state blocks.
    const blocks = [...screen.querySelectorAll(screen.dataset.states ? ':scope > [data-state], [data-state][data-label]' : '[data-state][data-label]')];
    const states = screen.dataset.states
      ? screen.dataset.states.split('|').map(part => {
          const [name, ...label] = part.split(':');
          return { name: name.trim(), label: label.join(':').trim() };
        }).filter(s => s.name)
      : blocks.map(b => ({ name: b.dataset.state, label: b.dataset.label }));
    const active = states.find(s => s.name === wanted) || states[0];
    blocks.forEach(b => { b.hidden = b.dataset.state !== active?.name; });
    // <b data-in="over late">61</b>: shows only in those states.
    screen.querySelectorAll('[data-in]').forEach(el => {
      const names = el.dataset.in.trim().split(/\s+/);
      const unknown = names.filter(name => !states.some(s => s.name === name));
      if (unknown.length) console.warn(`#${screen.id}: data-in names a state that is not on the list:`, unknown.join(', '));
      el.hidden = states.length > 0 && !names.includes(active.name);
    });
    switcher.hidden = states.length < 2;
    switcher.style.display = switcher.hidden ? 'none' : '';
    switcher.replaceChildren(...states.map(s => {
      const b = document.createElement('button');
      b.type = 'button';
      b.textContent = s.label || s.name;
      b.setAttribute('aria-pressed', String(s === active));
      b.onclick = () => { location.hash = `${screen.id}/${s.name}`; };
      return b;
    }));

    document.querySelectorAll('.sidebar a[href^="#"]').forEach(a => {
      if (a.getAttribute('href') === `#${screen.id}`) a.setAttribute('aria-current', 'page');
      else a.removeAttribute('aria-current');
    });
  }

  // <button data-done="Saved">Save</button>: shows the answer for a moment, then goes back.
  document.addEventListener('click', e => {
    const b = e.target.closest('button[data-done]');
    if (!b || b.hasAttribute('data-confirmed')) return;
    const before = [...b.childNodes];
    b.setAttribute('data-confirmed', '');
    b.replaceChildren(b.dataset.done);
    setTimeout(() => { b.replaceChildren(...before); b.removeAttribute('data-confirmed'); }, 1500);
  });

  addEventListener('hashchange', () => { show(); scrollTo(0, 0); });
  show();
})();
