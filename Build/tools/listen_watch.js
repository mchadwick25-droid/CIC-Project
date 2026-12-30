// The Listen and Watch buttons of a tree page whose brief has a film. Watch puts YouTube's privacy-enhanced player on the
// page and plays; Listen, or any audio started on the page, takes it away again.
(function () {
  var group = document.querySelector('.lw'), film = document.querySelector('.lw-film'), brief = document.querySelector('.bp');
  if (!group || !film || !brief) return;
  var watch = group.querySelector('[data-lw="watch"]'), listen = group.querySelector('[data-lw="listen"]'), frame = film.querySelector('.lw-frame');
  function show(watching) {
    if (watching === (watch.getAttribute('aria-pressed') === 'true')) return;
    watch.setAttribute('aria-pressed', String(watching));
    listen.setAttribute('aria-pressed', String(!watching));
    film.hidden = !watching;
    brief.hidden = watching;
    frame.textContent = '';
    if (!watching) return;
    document.querySelectorAll('audio').forEach(function (a) { a.pause(); });
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + watch.getAttribute('data-youtube') + '?autoplay=1&rel=0';
    f.title = watch.getAttribute('data-title');
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    frame.appendChild(f);
  }
  watch.addEventListener('click', function () { show(true); });
  listen.addEventListener('click', function () { show(false); });
  document.addEventListener('play', function () { show(false); }, true);
})();
