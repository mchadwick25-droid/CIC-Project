// The Watch and Listen buttons of a tree page whose brief has a film. The page starts with the two buttons alone. Watch opens
// the film in the large player (assets/film.js); Listen starts the voice and shows its player.
(function () {
  var group = document.querySelector('.lw'), brief = document.querySelector('.bp');
  if (!group || !brief) return;
  var watch = group.querySelector('[data-lw="watch"]'), listen = group.querySelector('[data-lw="listen"]'), voice = brief.querySelector('audio');
  brief.hidden = true;
  function showVoice() { brief.hidden = false; listen.setAttribute('aria-pressed', 'true'); }
  watch.addEventListener('click', function () { openFilm(watch.getAttribute('data-youtube'), watch.getAttribute('data-title')); });
  listen.addEventListener('click', function () {
    showVoice();
    if (voice.paused) brief.querySelector('.bp-play').click();
  });
  voice.addEventListener('play', showVoice);

  // While the voice plays and the text is open, the text keeps up: each paragraph scrolls into place as it is reached, as
  // long as the last one was still in view. A visitor who scrolls away is left there, with a button back to the voice.
  var text = document.querySelector('.read-along'), dock = document.querySelector('.bp-dock'), last = null;
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function inView(p) { var r = p.getBoundingClientRect(); return r.bottom > 60 && r.top < innerHeight - 120; }
  function go(p) { p.scrollIntoView({ block: 'start', behavior: calm ? 'auto' : 'smooth' }); }
  function spoken() { return text ? text.querySelector('p.bp-on') : null; }
  if (dock) {
    var row = document.createElement('div');
    row.className = 'lw-row';
    [['Back 15 seconds', '−15s'], ['speed', ''], ['Forward 15 seconds', '+15s']].forEach(function (d) {
      var real = brief.querySelector(d[0] === 'speed' ? '.bp-speed' : '[aria-label="' + d[0] + '"]'), b = document.createElement('button');
      b.type = 'button';
      b.className = 'bp-btn';
      function label() { b.textContent = d[1] || real.textContent; b.setAttribute('aria-label', real.getAttribute('aria-label')); }
      label();
      b.addEventListener('click', function () { real.click(); label(); });
      if (!d[1]) new MutationObserver(label).observe(real, { childList: true });
      row.appendChild(b);
    });
    var back = document.createElement('button');
    back.type = 'button'; back.className = 'bp-btn'; back.textContent = 'Back to the voice'; back.hidden = true;
    back.addEventListener('click', function () { var p = spoken(); if (p) go(p); });
    row.appendChild(back);
    dock.appendChild(row);
  }
  function follow() {
    var p = spoken();
    if (back) back.hidden = !(p && text.open && !inView(p));
    if (p === last) return;
    if (p && text.open && !voice.paused && last && inView(last)) go(p);
    last = p;
  }
  voice.addEventListener('timeupdate', follow);
  if (text) text.addEventListener('toggle', function () { var p = spoken(); if (text.open && p && !voice.paused) go(p); });
})();
