// Tema düğmesi: seçimi hatırlar; seçim yoksa sistem ayarını izler (bkz. <head> içindeki satır).
(function () {
  var btn = document.getElementById('theme');
  if (!btn) return;
  btn.addEventListener('click', function () {
    var next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = next;
    try { localStorage.setItem('theme', next); } catch (e) {}
  });
  var mq = window.matchMedia('(prefers-color-scheme: dark)');
  mq.addEventListener && mq.addEventListener('change', function (e) {
    var saved = null;
    try { saved = localStorage.getItem('theme'); } catch (err) {}
    if (!saved) document.documentElement.dataset.theme = e.matches ? 'dark' : 'light';
  });
})();

// E-posta adresini kopyala.
document.querySelectorAll('.copy').forEach(function (b) {
  var label = b.textContent;
  b.addEventListener('click', function () {
    var text = b.getAttribute('data-copy');
    var done = function () { b.textContent = b.getAttribute('data-done'); setTimeout(function () { b.textContent = label; }, 2000); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () {});
    } else {
      var t = document.createElement('textarea'); t.value = text; document.body.appendChild(t); t.select();
      try { document.execCommand('copy'); done(); } catch (e) {} document.body.removeChild(t);
    }
  });
});

// İletişim formu: sayfadan ayrılmadan gönderir.
(function () {
  var form = document.getElementById('form');
  if (!form) return;
  var status = form.querySelector('.status');
  var btn = form.querySelector('.send');
  var say = function (msg, cls) { status.textContent = msg; status.className = 'status ' + (cls || ''); };
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var fd = new FormData(form);
    var email = (fd.get('email') || '').toString().trim();
    if (!(fd.get('name') || '').toString().trim() || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || (fd.get('message') || '').toString().trim().length < 10) {
      say(form.dataset.fields, 'bad'); return;
    }
    if (!fd.get('cf-turnstile-response')) { say(form.dataset.captcha, 'bad'); return; }
    var label = btn.textContent;
    btn.disabled = true; btn.textContent = form.dataset.sending; say('');
    fetch(form.action, { method: 'POST', body: fd })
      .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
      .then(function (d) {
        if (d.ok) { form.reset(); say(form.dataset.ok, 'ok'); }
        else say(d.error === 'captcha' ? form.dataset.captcha : d.error === 'fields' ? form.dataset.fields : form.dataset.err, 'bad');
      })
      .catch(function () { say(form.dataset.err, 'bad'); })
      .then(function () {
        btn.disabled = false; btn.textContent = label;
        if (window.turnstile) try { window.turnstile.reset(); } catch (err) {}
      });
  });
})();
