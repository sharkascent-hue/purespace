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

  // Quote form: opens the visitor's email app with the details filled in.
  // ponytail: no backend yet. Swap for a form service when the site gets its own hosting.
  var form = document.querySelector('form.quote');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = new FormData(form), lines = [];
    d.forEach(function (v, k) { if (v) lines.push(k + ': ' + v); });
    location.href = 'mailto:' + form.dataset.to +
      '?subject=' + encodeURIComponent('Quote request: ' + (d.get('Service') || 'clearance')) +
      '&body=' + encodeURIComponent(lines.join('\n') + '\n\n(Attach photos of what needs to go if you have them.)');
    form.querySelector('.form-note').textContent =
      'Your email app should now be open with your details filled in. Add photos if you have them and press send.';
  });
})();
