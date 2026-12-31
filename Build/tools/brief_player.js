// The audio brief player on a tree page, inlined by generate_tree_pages.mjs. It takes over the page's plain
// <audio> inside .bp: one play button, a track in parts, speed and skip controls, the list of parts, a bar
// that stays at the foot of the screen once listening has begun, play-from-here in the read-along, and the
// Keep listening list when the brief ends. Where a visitor stopped is kept per brief (POS_KEY, shared with the
// map card) and Play goes on from there, while the recording's text hash and file still match. Part and paragraph times come from paragraph-times.json and are
// used only while their text hash matches the recording.
(function () {
  'use strict';
  var box = document.querySelector('.bp');
  if (!box) return;
  var audio = box.querySelector('audio');
  var RATE_KEY = 'cic.narration.rate';
  var RATES = [1, 1.25, 1.5, 2, 0.75];
  var POS_KEY = 'cft.brief.pos';
  var PLAY = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M6 3l11 7-11 7z"/></svg>';
  var PAUSE = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 3h4v14H4zM12 3h4v14h-4z"/></svg>';
  var NEXT = '<svg viewBox="0 0 20 20" aria-hidden="true" class="bp-line"><path d="M5 4l8 6-8 6z"/><path d="M16 4v12"/></svg>';
  var UP = '<svg viewBox="0 0 20 20" aria-hidden="true" class="bp-line"><path d="M5 12l5-5 5 5"/></svg>';

  var name = box.getAttribute('data-name');
  var guess = +box.getAttribute('data-duration') || 0;
  var links = [].slice.call(box.querySelectorAll('.bp-part'));
  var firsts = links.map(function (a) { return +a.getAttribute('data-para'); });
  var titles = links.map(function (a) { return a.querySelector('.bp-t').textContent; });
  var heads = [].slice.call(document.querySelectorAll('.brief-part-title'));
  var paras = [].slice.call(document.querySelectorAll('.read-along > .reading > p'));
  var after = box.querySelector('.bp-next');
  var starts = null, stopOn = false, stopAt = Infinity, lastPart = -2, lastPara = -2;
  var briefId = box.getAttribute('data-brief-id'), briefSha = box.getAttribute('data-text-sha256');
  var briefFile = (audio.getAttribute('src') || '').split('/').pop();
  function positions() { try { return JSON.parse(localStorage.getItem(POS_KEY)) || {}; } catch (e) { return {}; } }
  function savedAt() { var p = positions()[briefId]; return p && p.sha === briefSha && p.file === briefFile && p.t > 0 ? p.t : 0; }
  function keep(t) {
    var all = positions();
    if (t > 5 && !(audio.duration > 0 && audio.duration - t < 10)) all[briefId] = { sha: briefSha, file: briefFile, t: Math.floor(t) };
    else delete all[briefId];
    try { localStorage.setItem(POS_KEY, JSON.stringify(all)); } catch (e) {}
  }
  var resumeAt = savedAt(), keptAt = -1;
  function begun() { return !audio.paused || audio.currentTime > 0; }
  function now() { return begun() ? audio.currentTime : resumeAt; }

  function clock(s) { s = Math.max(0, Math.floor(s || 0)); return Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); }
  function span(s) { return clock(Math.round(s)); }
  function length() { return isFinite(audio.duration) && audio.duration > 0 ? audio.duration : guess; }
  function partStart(i) { return starts[firsts[i]]; }
  function partEnd(i) { return i + 1 < firsts.length ? partStart(i + 1) : length(); }
  function partAt(t) { var at = 0; for (var i = 0; i < firsts.length; i++) if (t >= partStart(i)) at = i; return at; }
  function paraAt(t) { var at = 0; for (var i = 0; i < starts.length; i++) if (t >= starts[i]) at = i; return at; }
  function timed() { return !!starts && firsts.length > 1; }
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html) e.innerHTML = html; return e; }

  function rate() {
    try { var r = parseFloat(localStorage.getItem(RATE_KEY)); return RATES.indexOf(r) >= 0 ? r : 1; } catch (e) { return 1; }
  }
  function applyRate() {
    var r = rate();
    audio.defaultPlaybackRate = r; audio.playbackRate = r;
    audio.preservesPitch = true; audio.webkitPreservesPitch = true;
    speed.textContent = r + '×';
    speed.setAttribute('aria-label', 'Speed ' + r + ' times. Change speed');
  }

  function playFrom(at) {
    if (audio.readyState >= 1) audio.currentTime = at;
    else audio.addEventListener('loadedmetadata', function () { audio.currentTime = at; aim(); }, { once: true });
    aim();
    var p = audio.play(); if (p && p.catch) p.catch(function () {});
  }
  function toggle() {
    if (audio.paused) {
      if (!begun() && resumeAt > 0) { playFrom(resumeAt); return; }
      if (audio.ended) audio.currentTime = 0;
      var p = audio.play(); if (p && p.catch) p.catch(function () {});
    }
    else audio.pause();
  }
  function skip(by) {
    if (!begun()) { playFrom(Math.max(0, resumeAt + by)); return; }
    if (audio.readyState >= 1) audio.currentTime = Math.min(length(), Math.max(0, audio.currentTime + by));
  }
  function nextPart() { if (!timed()) return; var i = partAt(audio.currentTime); if (i + 1 < firsts.length) playFrom(partStart(i + 1)); }
  function prevPart() {
    if (!timed()) return;
    var i = partAt(audio.currentTime);
    playFrom(audio.currentTime - partStart(i) > 3 || i === 0 ? partStart(i) : partStart(i - 1));
  }
  function aim() { if (!timed()) return; stopAt = partEnd(partAt(audio.currentTime)); }

  var card = el('div', 'bp-card');
  card.innerHTML =
    '<div class="bp-head"><button type="button" class="bp-play"></button>' +
    '<div class="bp-now"><p class="bp-sub"></p><p class="bp-title"></p><p class="bp-pnow" hidden></p></div></div>' +
    '<div class="bp-track" role="slider" tabindex="0" aria-label="Position in the audio brief" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"></div>' +
    '<div class="bp-times" aria-hidden="true"><span></span><span></span></div>' +
    '<div class="bp-row"><button type="button" class="bp-btn" aria-label="Back 15 seconds">−15s</button>' +
    '<button type="button" class="bp-btn bp-speed"></button>' +
    '<button type="button" class="bp-btn" aria-label="Forward 15 seconds">+15s</button>' +
    '<button type="button" class="bp-btn bp-stop" aria-pressed="false" hidden>Stop after part</button>' +
    '<button type="button" class="bp-btn bp-over" hidden>Start over</button></div>';
  audio.insertAdjacentElement('afterend', card);
  audio.controls = false;
  audio.hidden = true;
  var play = card.querySelector('.bp-play'), sub = card.querySelector('.bp-sub'), title = card.querySelector('.bp-title'), pnow = card.querySelector('.bp-pnow');
  var track = card.querySelector('.bp-track'), times = card.querySelectorAll('.bp-times span');
  var row = card.querySelectorAll('.bp-row button'), speed = row[1], stop = row[3], over = row[4];
  var fills = [];

  function buildTrack() {
    track.innerHTML = '';
    fills = [];
    var spans = timed() ? firsts.map(function (f, i) { return [partStart(i), partEnd(i)]; }) : [[0, length() || 1]];
    spans.forEach(function (s) {
      var seg = el('span', 'bp-seg'), fill = el('span', 'bp-fill');
      seg.style.flex = String(Math.max(1, s[1] - s[0]));
      seg.appendChild(fill); track.appendChild(seg);
      fills.push([fill, s[0], s[1]]);
    });
  }

  var dock = el('div', 'bp-dock');
  dock.hidden = true;
  dock.setAttribute('role', 'region');
  dock.setAttribute('aria-label', 'Audio brief player');
  dock.innerHTML =
    '<div class="bp-dline"><span></span></div><div class="bp-drow">' +
    '<button type="button" class="bp-dplay"></button>' +
    '<div class="bp-dnow"><p class="bp-dsub"></p><p class="bp-dtitle"></p></div>' +
    '<button type="button" class="bp-icon" aria-label="Next part" hidden>' + NEXT + '</button>' +
    '<button type="button" class="bp-icon" aria-label="Back to the full player">' + UP + '</button></div>';
  document.body.appendChild(dock);
  var dplay = dock.querySelector('.bp-dplay'), dline = dock.querySelector('.bp-dline span');
  var dsub = dock.querySelector('.bp-dsub'), dtitle = dock.querySelector('.bp-dtitle');
  var dicons = dock.querySelectorAll('.bp-icon'), dnext = dicons[0], dup = dicons[1];
  var cardSeen = true, finished = false;

  function draw() {
    var t = now(), d = length(), playing = !audio.paused && !audio.ended;
    var word = playing ? 'Pause' : t > 0 && !audio.ended ? 'Resume' : 'Play';
    [play, dplay].forEach(function (b) { b.innerHTML = playing ? PAUSE : PLAY; b.setAttribute('aria-label', word + ' the audio brief'); });
    var i = timed() ? partAt(t) : -1;
    sub.textContent = 'Audio brief' + (d ? ' · ' + span(d) : '');
    title.textContent = name;
    pnow.hidden = i < 0;
    pnow.textContent = i >= 0 ? 'Part ' + (i + 1) + ' of ' + firsts.length + ': ' + titles[i] : '';
    fills.forEach(function (f) { f[0].style.width = Math.min(100, Math.max(0, (t - f[1]) / (f[2] - f[1]) * 100)) + '%'; });
    var pct = d > 0 ? Math.min(100, t / d * 100) : 0;
    track.setAttribute('aria-valuenow', String(Math.round(pct)));
    track.setAttribute('aria-valuetext', clock(t) + (d ? ' of ' + span(d) : ''));
    times[0].textContent = clock(t);
    over.hidden = !(t > 5) || audio.ended;
    times[1].textContent = d ? span(d) : '';
    dline.style.width = pct + '%';
    if (finished) { dsub.textContent = 'Finished · ' + name; dtitle.textContent = after ? 'Keep listening' : name; }
    else { dsub.textContent = i >= 0 ? name + ' · Part ' + (i + 1) + ' of ' + firsts.length : name; dtitle.textContent = i >= 0 ? titles[i] : 'Audio brief'; }
    dnext.hidden = !(i >= 0 && i + 1 < firsts.length) || finished;
    if (i !== lastPart) {
      lastPart = i;
      links.forEach(function (a, k) { if (k === i) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
      media();
    }
    if (starts && paras.length === starts.length) {
      var p = t > 0 || playing ? paraAt(t) : -1;
      if (p !== lastPara) {
        if (paras[lastPara]) paras[lastPara].classList.remove('bp-on');
        if (paras[p]) paras[p].classList.add('bp-on');
        lastPara = p;
      }
    }
    docking();
  }

  function docking() {
    var started = !audio.paused || audio.currentTime > 0 || finished;
    var show = started && !cardSeen;
    if (dock.hidden === show) { dock.hidden = !show; document.body.classList.toggle('bp-docked', show); }
  }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { cardSeen = es[0].isIntersecting; docking(); }).observe(card);
  }

  function media() {
    if (!('mediaSession' in navigator) || !window.MediaMetadata) return;
    navigator.mediaSession.metadata = new MediaMetadata({ title: lastPart >= 0 ? titles[lastPart] : name, artist: name, album: 'Church Family Tree' });
  }
  if ('mediaSession' in navigator) {
    var on = function (a, f) { try { navigator.mediaSession.setActionHandler(a, f); } catch (e) {} };
    on('play', toggle); on('pause', toggle);
    on('seekbackward', function () { skip(-15); }); on('seekforward', function () { skip(15); });
  }

  play.addEventListener('click', toggle);
  dplay.addEventListener('click', toggle);
  row[0].addEventListener('click', function () { skip(-15); });
  row[2].addEventListener('click', function () { skip(15); });
  speed.addEventListener('click', function () {
    try { localStorage.setItem(RATE_KEY, String(RATES[(RATES.indexOf(rate()) + 1) % RATES.length])); } catch (e) {}
    applyRate();
  });
  over.addEventListener('click', function () { resumeAt = 0; keep(0); playFrom(0); });
  stop.addEventListener('click', function () { stopOn = !stopOn; stop.setAttribute('aria-pressed', String(stopOn)); aim(); });
  dnext.addEventListener('click', nextPart);
  dup.addEventListener('click', function () {
    var to = finished && after ? after : box;
    to.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });

  function seek(x) {
    var d = length(); if (!(d > 0)) return;
    var r = track.getBoundingClientRect();
    playFrom(Math.min(1, Math.max(0, (x - r.left) / r.width)) * d);
  }
  track.addEventListener('pointerdown', function (e) {
    track.setPointerCapture(e.pointerId); seek(e.clientX);
    track.onpointermove = function (m) { seek(m.clientX); };
  });
  track.addEventListener('pointerup', function () { track.onpointermove = null; });
  track.addEventListener('keydown', function (e) {
    var k = e.key;
    if (k === 'ArrowRight' || k === 'ArrowUp') skip(5);
    else if (k === 'ArrowLeft' || k === 'ArrowDown') skip(-5);
    else if (k === 'Home') skip(-length());
    else if (k === 'End') skip(length());
    else if (k === ' ' || k === 'Enter') toggle();
    else return;
    e.preventDefault();
  });

  function showText(i) {
    var h = heads[i]; if (!h) return;
    var d = h.closest('details'); if (d) d.open = true;
    h.scrollIntoView({ block: 'start' }); h.focus({ preventScroll: true });
  }
  links.forEach(function (a, i) {
    a.addEventListener('click', function (e) { e.preventDefault(); if (timed()) playFrom(partStart(i)); else showText(i); });
  });

  ['play', 'seeked'].forEach(function (t) { audio.addEventListener(t, function () { finished = false; if (after) after.hidden = true; aim(); }); });
  ['play', 'pause', 'timeupdate', 'loadedmetadata', 'durationchange', 'seeked'].forEach(function (t) { audio.addEventListener(t, draw); });
  audio.addEventListener('loadedmetadata', function () { applyRate(); buildTrack(); draw(); });
  audio.addEventListener('timeupdate', function () {
    if (stopOn && !audio.paused && audio.currentTime >= stopAt) { var end = stopAt; audio.pause(); audio.currentTime = end; }
  });
  audio.addEventListener('timeupdate', function () {
    var k = Math.floor(audio.currentTime / 5);
    if (begun() && k !== keptAt) { keptAt = k; keep(audio.currentTime); }
  });
  audio.addEventListener('pause', function () { if (!audio.ended) keep(audio.currentTime); });
  audio.addEventListener('ended', function () {
    resumeAt = 0; keep(0);
    finished = true;
    if (after) after.hidden = false;
    draw();
  });

  function timesReady() {
    stop.hidden = !timed();
    if (timed() && 'mediaSession' in navigator) {
      try { navigator.mediaSession.setActionHandler('nexttrack', nextPart); navigator.mediaSession.setActionHandler('previoustrack', prevPart); } catch (e) {}
    }
    links.forEach(function (a, i) { if (timed()) a.querySelector('.bp-len').textContent = span(partEnd(i) - partStart(i)); });
    if (timed()) heads.forEach(function (h, i) {
      var b = el('button', 'bp-hplay', PLAY);
      b.type = 'button';
      b.setAttribute('aria-label', 'Play part ' + (i + 1) + ': ' + titles[i]);
      b.addEventListener('click', function () { playFrom(partStart(i)); });
      h.insertBefore(b, h.firstChild);
      h.appendChild(el('span', 'bp-hlen', span(partEnd(i) - partStart(i))));
    });
    if (paras.length === starts.length) paras.forEach(function (p, k) {
      var b = el('button', 'bp-from', clock(starts[k]));
      b.type = 'button';
      b.setAttribute('aria-label', 'Play from here, at ' + clock(starts[k]));
      b.addEventListener('click', function (e) { e.stopPropagation(); playFrom(starts[k]); });
      p.insertBefore(b, p.firstChild);
      p.classList.add('bp-p');
      p.addEventListener('click', function (e) {
        var s = window.getSelection && window.getSelection();
        if (s && !s.isCollapsed) return;
        if (e.target.closest('a')) return;
        playFrom(starts[k]);
      });
    });
    lastPart = -2;
    buildTrack();
    draw();
  }

  applyRate();
  buildTrack();
  draw();
  media();
  fetch('../audio/tree/paragraph-times.json').then(function (r) { return r.ok ? r.json() : {}; }).then(function (all) {
    var rec = all[box.getAttribute('data-brief-id')];
    if (!rec || rec.text_sha256 !== box.getAttribute('data-text-sha256') || !rec.starts || rec.starts.length !== +box.getAttribute('data-paragraphs')) return;
    starts = rec.starts;
    timesReady();
  }).catch(function () {});
})();
