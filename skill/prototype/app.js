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

    const states = [...screen.querySelectorAll('[data-state]')];
    const active = states.find(s => s.dataset.state === wanted) || states[0];
    states.forEach(s => { s.hidden = s !== active; });
    switcher.hidden = states.length < 2;
    switcher.style.display = switcher.hidden ? 'none' : '';
    switcher.replaceChildren(...states.map(s => {
      const b = document.createElement('button');
      b.type = 'button';
      b.textContent = s.dataset.label || s.dataset.state;
      b.setAttribute('aria-pressed', String(s === active));
      b.onclick = () => { location.hash = `${screen.id}/${s.dataset.state}`; };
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
