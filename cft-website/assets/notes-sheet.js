// A brief's sources and notes open in a sheet over the page, so a brief that is playing keeps playing.
// The notes page keeps its own address: a link opened in a new tab, or any failure to load it here, goes there.
(function () {
  var NOTES = /\/tree\/notes\/[^\/?#]+\.html$/;
  var cache = {}, wrap = null, body, title, toggle, lastLink = null;
  var PLAY = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M6 3l11 7-11 7z"/></svg>';
  var PAUSE = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 3h4v14H4zM12 3h4v14h-4z"/></svg>';

  var style = document.createElement('style');
  style.textContent =
    '.ns-wrap{position:fixed;inset:0;z-index:45}' +
    '.ns-wrap[hidden]{display:none}' +
    '.ns-shade{position:absolute;inset:0;background:rgba(0,0,0,.45)}' +
    '.ns-sheet{position:absolute;left:0;right:0;bottom:0;height:88vh;display:flex;flex-direction:column;background:#1E1913;color:#F1E9DD;border:1px solid rgba(241,233,221,.16);border-radius:18px 18px 0 0;box-shadow:0 -10px 30px rgba(0,0,0,.5);font-family:"Alegreya Sans","Trebuchet MS",sans-serif}' +
    '@media (min-width:760px){.ns-sheet{left:auto;top:0;height:auto;width:min(40rem,92vw);border-radius:0;border-width:0 0 0 1px}}' +
    '@media (prefers-reduced-motion:no-preference){.ns-sheet{animation:ns-up .22s ease-out}}' +
    '@media (prefers-reduced-motion:no-preference) and (min-width:760px){.ns-sheet{animation-name:ns-in}}' +
    '@keyframes ns-up{from{transform:translateY(2rem);opacity:0}}' +
    '@keyframes ns-in{from{transform:translateX(2rem);opacity:0}}' +
    '.ns-head{display:flex;align-items:center;gap:.6rem;padding:.75rem 1rem;border-bottom:1px solid rgba(241,233,221,.16)}' +
    '.ns-name{flex:1;min-width:0;margin:0}' +
    '.ns-kicker{display:block;font-size:.78rem;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#B8AEA1}' +
    '.ns-title{display:block;font:500 1.2rem/1.25 Alegreya,Georgia,serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
    '.ns-btn{flex:none;width:44px;height:44px;padding:0;border:1px solid rgba(241,233,221,.22);border-radius:50%;background:none;color:#F1E9DD;display:flex;align-items:center;justify-content:center;cursor:pointer;font:1.4rem/1 "Alegreya Sans",sans-serif}' +
    '.ns-btn svg{width:16px;height:16px;fill:currentColor}' +
    '.ns-btn[hidden]{display:none}' +
    '.ns-play{border:0;background:#CFA55C;color:#17130F}' +
    '.ns-play:hover{background:#E3C27F}' +
    '.ns-btn:focus-visible{outline:2px solid #CFA55C;outline-offset:2px}' +
    '.ns-body{flex:1;overflow-y:auto;padding:.5rem 1rem 2rem;overscroll-behavior:contain;font-size:1rem;line-height:1.55}' +
    '.ns-body h2{font:500 1.25rem/1.3 Alegreya,Georgia,serif;margin:1.8rem 0 .6rem}' +
    '.ns-body a{color:#CFA55C}' +
    '.ns-body .notes-scroll{overflow-x:auto;margin:0 0 1rem}' +
    '.ns-body table{border-collapse:collapse;font-size:.92rem;line-height:1.45;min-width:36rem}' +
    '.ns-body th,.ns-body td{border-bottom:1px solid rgba(241,233,221,.16);padding:.55rem .7rem .55rem 0;vertical-align:top;text-align:left}' +
    '.ns-body th{font-size:.8rem;font-weight:600;letter-spacing:.03em;color:#B8AEA1}' +
    '.ns-wait{color:#B8AEA1}';
  document.head.appendChild(style);

  // The audio that has been started on this page, if any: the sheet's play button controls it.
  function started() {
    var all = document.querySelectorAll('audio');
    for (var i = 0; i < all.length; i++) if (all[i].currentSrc && all[i].currentTime > 0 && !all[i].ended) return all[i];
    return null;
  }
  function drawToggle() {
    var a = started();
    toggle.hidden = !a;
    if (!a) return;
    var playing = !a.paused;
    toggle.innerHTML = playing ? PAUSE : PLAY;
    toggle.setAttribute('aria-label', playing ? 'Pause the audio brief' : 'Play the audio brief');
  }

  function build() {
    wrap = document.createElement('div');
    wrap.className = 'ns-wrap';
    wrap.hidden = true;
    wrap.innerHTML =
      '<div class="ns-shade"></div>' +
      '<section class="ns-sheet" role="dialog" aria-labelledby="ns-name">' +
      '<div class="ns-head"><p class="ns-name" id="ns-name"><span class="ns-kicker">Sources and notes</span><span class="ns-title"></span></p>' +
      '<button type="button" class="ns-btn ns-play" hidden></button>' +
      '<button type="button" class="ns-btn ns-close" aria-label="Close the sources and notes">×</button></div>' +
      '<div class="ns-body" tabindex="-1"></div></section>';
    document.body.appendChild(wrap);
    body = wrap.querySelector('.ns-body');
    title = wrap.querySelector('.ns-title');
    toggle = wrap.querySelector('.ns-play');
    wrap.querySelector('.ns-shade').addEventListener('click', close);
    wrap.querySelector('.ns-close').addEventListener('click', close);
    toggle.addEventListener('click', function () {
      var a = started();
      if (!a) return;
      if (a.paused) { var p = a.play(); if (p && p.catch) p.catch(function () {}); } else a.pause();
    });
    ['play', 'pause', 'ended', 'emptied'].forEach(function (t) {
      document.addEventListener(t, function () { if (!wrap.hidden) drawToggle(); }, true);
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !wrap.hidden) { e.stopPropagation(); close(); } }, true);
  }

  function close() {
    wrap.hidden = true;
    document.documentElement.style.overflow = '';
    if (lastLink && lastLink.isConnected) lastLink.focus({ preventScroll: true });
  }

  // The notes page's own content, its links made to point where they pointed on that page.
  function load(url) {
    if (!cache[url]) cache[url] = fetch(url).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.text();
    }).then(function (html) {
      var doc = new DOMParser().parseFromString(html, 'text/html');
      var main = doc.querySelector('main.notes');
      if (!main) throw new Error('no notes');
      var back = main.querySelector('.notes-back'), ident = main.querySelector('.ident'), h1 = main.querySelector('h1');
      [back, ident, h1].forEach(function (n) { if (n) n.remove(); });
      main.querySelectorAll('a[href]').forEach(function (a) { a.href = new URL(a.getAttribute('href'), url).href; });
      return { name: h1 ? h1.textContent : '', html: main.innerHTML };
    });
    return cache[url];
  }

  function open(link) {
    var url = link.href;
    if (!wrap) build();
    lastLink = link;
    title.textContent = '';
    body.innerHTML = '<p class="ns-wait">Opening the sources and notes…</p>';
    wrap.hidden = false;
    document.documentElement.style.overflow = 'hidden';
    drawToggle();
    wrap.querySelector('.ns-close').focus({ preventScroll: true });
    load(url).then(function (notes) {
      if (wrap.hidden || lastLink !== link) return;
      title.textContent = notes.name;
      body.innerHTML = notes.html;
      body.scrollTop = 0;
    }).catch(function () { delete cache[url]; location.href = url; });
  }

  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || a.target === '_blank' || a.origin !== location.origin || !NOTES.test(a.pathname)) return;
    if (wrap && wrap.contains(a)) return;
    e.preventDefault();
    open(a);
  });
})();
