// The Listen and Watch buttons of a tree page whose brief has a film. The page starts with the two buttons alone. Listen
// starts the voice and shows its player; Watch puts YouTube's privacy-enhanced player on the page and plays. Only one is on.
(function () {
  var group = document.querySelector('.lw'), film = document.querySelector('.lw-film'), brief = document.querySelector('.bp');
  if (!group || !film || !brief) return;
  var watch = group.querySelector('[data-lw="watch"]'), listen = group.querySelector('[data-lw="listen"]'), frame = film.querySelector('.lw-frame');
  var voice = brief.querySelector('audio'), mode = '';
  brief.hidden = true;
  function show(next) {
    if (next === mode) return;
    mode = next;
    listen.setAttribute('aria-pressed', String(mode === 'listen'));
    watch.setAttribute('aria-pressed', String(mode === 'watch'));
    brief.hidden = mode !== 'listen';
    film.hidden = mode !== 'watch';
    frame.textContent = '';
    if (mode !== 'watch') return;
    document.querySelectorAll('audio').forEach(function (a) { a.pause(); });
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + watch.getAttribute('data-youtube') + '?autoplay=1&rel=0';
    f.title = watch.getAttribute('data-title');
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    frame.appendChild(f);
  }
  watch.addEventListener('click', function () { show('watch'); });
  listen.addEventListener('click', function () {
    show('listen');
    if (voice.paused) brief.querySelector('.bp-play').click();
  });
  document.addEventListener('play', function (e) { show(e.target === voice ? 'listen' : mode === 'watch' ? '' : mode); }, true);
})();
