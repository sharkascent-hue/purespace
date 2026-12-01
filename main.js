// PureSpace Clearance Co.
(function () {
  // Intro: click or any key skips it; removed once it has played
  var intro = document.querySelector('.intro');
  if (intro && document.documentElement.classList.contains('intro-on')) {
    var skip = function () { intro.classList.add('skip-now'); };
    intro.addEventListener('click', skip);
    addEventListener('keydown', skip, { once: true });
    intro.addEventListener('animationend', function (e) { if (e.target === intro) intro.remove(); });
  }

  // Mobile menu
  var header = document.querySelector('.site-header');
  var burger = document.querySelector('.burger');
  if (burger) burger.addEventListener('click', function () {
    var open = header.classList.toggle('open');
    burger.setAttribute('aria-expanded', open);
  });

  // Before / after sliders
  document.querySelectorAll('.ba input').forEach(function (input) {
    input.addEventListener('input', function () {
      input.parentElement.style.setProperty('--pos', input.value + '%');
    });
  });

  // Gallery lightbox
  var box = document.querySelector('dialog.lightbox');
  if (box) {
    var big = box.querySelector('img');
    document.querySelectorAll('.zoom').forEach(function (b) {
      b.addEventListener('click', function () {
        var img = b.querySelector('img');
        big.src = img.src; big.alt = img.alt;
        box.showModal();
      });
    });
    box.addEventListener('click', function () { box.close(); });
  }

  // Quote form: sent to Web3Forms, which emails it to the business inbox.
  // Without JS the form still posts normally to the same address.
  var form = document.querySelector('form.quote');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var note = form.querySelector('.form-note'), btn = form.querySelector('button[type=submit]');
    var data = new FormData(form);
    data.set('subject', 'Quote request: ' + (data.get('Service') || 'clearance') + ' (' + (data.get('name') || '') + ')');
    btn.disabled = true; note.textContent = 'Sending...';
    fetch(form.action, { method: 'POST', headers: { Accept: 'application/json' }, body: data })
      .then(function (r) { return r.json(); })
      .then(function (res) {
        if (!res.success) throw new Error(res.message);
        form.reset();
        note.textContent = 'Thanks, your request has been sent. We will be in touch shortly.';
        note.classList.add('ok');
      })
      .catch(function () {
        note.textContent = 'Sorry, that did not send. Please try again or call us.';
        note.classList.add('err');
      })
      .then(function () { btn.disabled = false; });
  });
})();
