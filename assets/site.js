/* Jeragate site.js — progressive enhancement only, no dependencies. Without it
   the forms still work: native POST to Web3Forms with a `redirect` field.
   Nothing is logged or stored. */
document.querySelectorAll('form[data-form]').forEach(f => {
  const t0 = Date.now();
  f.setAttribute('novalidate', '');
  const btn = f.querySelector('[data-submit]'),
    sum = f.querySelector('[data-summary]'),
    fail = f.querySelector('[data-fail]'),
    live = f.querySelector('[data-live]'),
    sent = document.getElementById(f.dataset.sent || 'sent'),
    mail = fail && fail.querySelector('[data-mailto]'),
    base = mail ? mail.getAttribute('href') : '',
    label = btn ? btn.textContent : 'Send',
    fields = [...f.querySelectorAll('[data-err]')];

  const mark = (el, bad) => {
    const id = el.dataset.err, box = document.getElementById(id), d = el.dataset.desc || '';
    if (box) box.hidden = !bad;
    if (bad) {
      el.setAttribute('aria-invalid', 'true');
      el.setAttribute('aria-describedby', (d ? d + ' ' : '') + id);
    } else {
      el.removeAttribute('aria-invalid');
      d ? el.setAttribute('aria-describedby', d) : el.removeAttribute('aria-describedby');
    }
  };

  fields.forEach(el => el.addEventListener('blur', () => {
    if (el.value || el.type === 'radio') mark(el, !el.validity.valid);
  }));

  const check = () => {
    const bad = fields.filter(el => {
      const ok = el.validity.valid;
      mark(el, !ok);
      return !ok;
    });
    const ul = sum && sum.querySelector('ul');
    if (ul) {
      ul.textContent = '';
      bad.forEach(el => {
        const li = document.createElement('li'), a = document.createElement('a'),
          lb = f.querySelector(`label[for="${el.id}"]`);
        a.href = '#' + el.id;
        a.textContent = el.dataset.label || (lb ? lb.textContent.trim() : el.name);
        a.addEventListener('click', e => { e.preventDefault(); el.focus(); });
        li.append(a);
        ul.append(li);
      });
    }
    if (sum) { sum.hidden = !bad.length; if (bad.length) sum.focus(); }
    return !bad.length;
  };

  const busy = on => {
    if (btn) {
      btn.textContent = on ? 'Sending…' : label;
      on ? btn.setAttribute('aria-busy', 'true') : btn.removeAttribute('aria-busy');
    }
    fields.forEach(el => { if (el.type !== 'radio') el.readOnly = on; });
    if (live) live.textContent = on ? 'Sending your message' : '';
  };

  f.addEventListener('submit', e => {
    if (!check()) return e.preventDefault();
    // Under 3s: do not intercept — the native POST and its spam check proceed.
    if (Date.now() - t0 < 3000) return;
    e.preventDefault();
    if (fail) fail.hidden = true;

    const data = {};
    new FormData(f).forEach((v, k) => { if (k !== 'botcheck') data[k] = v; });
    data.t = Math.round((Date.now() - t0) / 1000);
    busy(true);
    const ac = new AbortController(), tm = setTimeout(() => ac.abort(), 8000);

    fetch(f.action, {
      method: 'POST', signal: ac.signal,
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(data)
    }).then(r => {
      if (!r.ok) throw 0;
      if (live) live.textContent = '';
      if (!sent) return;
      sent.querySelectorAll('[data-field]').forEach(s => {
        s.textContent = data[s.dataset.field] || '';
      });
      f.hidden = true;
      sent.classList.add('is-open');
      sent.focus();
    }).catch(() => {
      busy(false);
      if (mail) {
        const skip = 'access_key redirect subject from_name page t';
        let body = '';
        for (const k in data) if (skip.indexOf(k) < 0) body += `${k}: ${data[k]}\n`;
        mail.href = `${base}?subject=${encodeURIComponent(f.dataset.subject || 'Jeragate enquiry')}&body=${encodeURIComponent(body)}`;
      }
      if (fail) { fail.hidden = false; fail.focus(); }
    }).then(() => clearTimeout(tm));
  });
});

// <details> cannot be forced open by CSS alone (critique N20).
addEventListener('beforeprint', () =>
  document.querySelectorAll('details').forEach(d => { d.open = true; }));
