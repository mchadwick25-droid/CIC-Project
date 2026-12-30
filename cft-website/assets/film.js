// A brief's film in a large player over the page. Nothing loads from YouTube until openFilm is called, and closing the
// player takes YouTube's frame away. openFilm(id, title) is called by the Watch button on the map card and the tree pages.
(function () {
  var box = null, frame, title, wide;
  var style = document.createElement('style');
  style.textContent =
    '.film{width:min(96vw,calc((100dvh - 4.5rem)*16/9));max-width:none;max-height:none;margin:auto;padding:0;border:0;background:none;color:#F1E9DD;overflow:visible;font-family:"Alegreya Sans","Trebuchet MS",sans-serif}' +
    '.film::backdrop{background:rgba(0,0,0,.86)}' +
    '.film-head{display:flex;align-items:center;gap:.6rem;padding:0 0 .6rem}' +
    '.film-title{flex:1;min-width:0;margin:0;font:500 1.25rem/1.25 Alegreya,Georgia,serif}' +
    '.film-btn{flex:none;min-height:44px;padding:0 1rem;border:1px solid rgba(241,233,221,.4);border-radius:22px;background:#1E1913;color:#F1E9DD;font:600 1rem "Alegreya Sans",sans-serif;cursor:pointer}' +
    '.film-btn:hover{border-color:#CFA55C}' +
    '.film-btn:focus-visible{outline:2px solid #CFA55C;outline-offset:2px}' +
    '.film-btn[hidden]{display:none}' +
    '.film-frame{aspect-ratio:16/9;background:#000;border-radius:10px;overflow:hidden}' +
    '.film-frame:fullscreen{border-radius:0}' +
    '.film-frame iframe{display:block;width:100%;height:100%;border:0}';
  document.head.appendChild(style);

  function build() {
    box = document.createElement('dialog');
    box.className = 'film';
    box.setAttribute('aria-labelledby', 'film-title');
    box.innerHTML = '<div class="film-head"><p class="film-title" id="film-title"></p>' +
      '<button type="button" class="film-btn film-full">Full screen</button>' +
      '<button type="button" class="film-btn film-close">Close</button></div><div class="film-frame"></div>';
    document.body.appendChild(box);
    frame = box.querySelector('.film-frame');
    title = box.querySelector('.film-title');
    wide = box.querySelector('.film-full');
    wide.hidden = !frame.requestFullscreen;
    wide.addEventListener('click', function () { frame.requestFullscreen().catch(function () {}); });
    box.querySelector('.film-close').addEventListener('click', function () { box.close(); });
    box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
    box.addEventListener('keydown', function (e) { e.stopPropagation(); });
    box.addEventListener('close', function () { frame.textContent = ''; });
  }

  window.openFilm = function (id, name) {
    if (!box) build();
    document.querySelectorAll('audio').forEach(function (a) { a.pause(); });
    title.textContent = name;
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0';
    f.title = name;
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    frame.replaceChildren(f);
    box.showModal();
  };
})();
