// A brief's film in a large player over the page. Nothing loads from YouTube until openFilm is called, and closing the
// player takes YouTube's frame away. openFilm(id, title) is called by the Watch buttons on the map cards and the tree pages.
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
    '.film-frame iframe{display:block;width:100%;height:100%;border:0}' +
    '.story-film{display:flex;align-items:center;gap:.9rem;width:100%;max-width:28rem;margin:.6rem 0;padding:0;border:2px solid rgba(241,233,221,.3);border-radius:14px;overflow:hidden;background:#241D16;color:#F1E9DD;font:inherit;text-align:left;cursor:pointer}' +
    '.story-film:hover{border-color:#E3C27F}' +
    '.story-film:focus-visible{outline:2px solid #CFA55C;outline-offset:3px}' +
    '.story-film-pic{position:relative;flex:0 0 45%;aspect-ratio:16/9}' +
    '.story-film-pic img{display:block;width:100%;height:100%;object-fit:cover}' +
    '.story-film-ico{position:absolute;inset:0;margin:auto;display:flex;align-items:center;justify-content:center;width:2.6rem;height:2.6rem;border-radius:50%;background:#CFA55C}' +
    '.story-film-ico svg{width:1.3rem;height:1.3rem;fill:#17130F}' +
    '.story-film-t{font-family:"Alegreya Sans",sans-serif;font-weight:700;font-size:1.1rem;line-height:1.25}' +
    '.story-film-t small{display:block;font-weight:400;font-size:.88rem;opacity:.8}' +
    '.story-film-note{margin:-.2rem 0 .8rem;font-family:"Alegreya Sans",sans-serif;font-size:.85rem;opacity:.75}';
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

  // A story's film, inside its tradition's page or card.
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.story-film');
    if (b) window.openFilm(b.getAttribute('data-youtube'), b.getAttribute('data-title'));
  });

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
