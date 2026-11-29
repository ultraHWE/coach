// Keeps the server alive while this page is open (see src/coachkit/app/lifetime.py).
// - A heartbeat every few seconds is the main signal while the page is open.
// - "pagehide" fires when the tab or window closes (and on reload); the
//   server waits a few seconds for a reconnect before stopping.
// - Quit stops the server at once.
(function () {
  var HEARTBEAT_MS = 5000;
  var status = document.getElementById("status");
  var quit = document.getElementById("quit");
  var stopped = false;
  var misses = 0;

  function setStatus(text, cls) {
    status.textContent = text;
    status.className = "status " + cls;
  }

  function beat() {
    if (stopped) { return; }
    fetch("/api/heartbeat", { method: "POST", keepalive: true })
      .then(function (r) { if (!r.ok) { throw new Error(r.status); } misses = 0; setStatus("Connected", "ok"); })
      .catch(function () {
        misses += 1;
        if (misses >= 3) { setStatus("The app has stopped. Start it again, then reload this tab.", "off"); }
        else { setTimeout(beat, 800); }
      });
  }

  beat();
  var timer = setInterval(beat, HEARTBEAT_MS);
  document.addEventListener("visibilitychange", function () { if (!document.hidden) { beat(); } });

  window.addEventListener("pagehide", function () {
    if (!stopped) { navigator.sendBeacon("/api/goodbye"); }
  });

  quit.addEventListener("click", function () {
    stopped = true;
    clearInterval(timer);
    quit.disabled = true;
    fetch("/api/quit", { method: "POST" }).catch(function () {}).then(function () {
      setStatus("The Coach app has stopped. You can close this tab.", "off");
    });
  });
})();

// Progress tiles can be hidden; the choice is a per-browser convenience kept in localStorage.
(function () {
  var KEY = "coach.hidden-tiles";
  function read() { try { return JSON.parse(localStorage.getItem(KEY) || "[]"); } catch (e) { return []; } }
  function write(list) { try { localStorage.setItem(KEY, JSON.stringify(list)); } catch (e) {} }
  var hidden = read();
  document.querySelectorAll(".tile[data-tile]").forEach(function (tile) {
    var name = tile.getAttribute("data-tile");
    if (hidden.indexOf(name) !== -1) { tile.classList.add("hidden"); }
    var button = tile.querySelector(".hide-tile");
    if (button) {
      button.addEventListener("click", function () {
        tile.classList.add("hidden");
        var list = read(); if (list.indexOf(name) === -1) { list.push(name); } write(list);
      });
    }
  });
  var showAll = document.getElementById("show-tiles");
  if (showAll) {
    showAll.addEventListener("click", function (event) {
      event.preventDefault();
      write([]);
      document.querySelectorAll(".tile.hidden").forEach(function (t) { t.classList.remove("hidden"); });
    });
  }
})();

// Read aloud with the browser's own voice: a .speak button reads the .speakable text before it.
(function () {
  window.coachSpeak = function (text, keepQueue) {
    if (!("speechSynthesis" in window) || !text) { return; }
    if (!keepQueue) { window.speechSynthesis.cancel(); }
    var utterance = new SpeechSynthesisUtterance(text.replace(/\s+/g, " ").trim());
    utterance.rate = 1.0;
    window.speechSynthesis.speak(utterance);
  };
  if (!("speechSynthesis" in window)) { return; }
  document.addEventListener("click", function (event) {
    var button = event.target.closest ? event.target.closest("button.speak") : null;
    if (!button) { return; }
    var holder = button.previousElementSibling;
    while (holder && !holder.classList.contains("speakable")) { holder = holder.previousElementSibling; }
    window.coachSpeak(holder ? holder.textContent : "");
  });
})();

// Hover previews for [[wikilinks]]: a small card with the concept's definition.
(function () {
  var box = document.getElementById("preview");
  if (!box) { return; }
  var cache = {}, timer = null;
  function show(link, data) {
    box.innerHTML = "<strong>" + data.name + "</strong> <span class=\"pill state-" + data.state + "\">" + data.state + "</span><div class=\"muted\">" + data.kind.replace(/_/g, " ") + " · " + data.subjects.join(", ") + "</div><p>" + data.definition + "</p>";
    var r = link.getBoundingClientRect();
    box.style.left = Math.min(window.innerWidth - 340, r.left + window.scrollX) + "px";
    box.style.top = (r.bottom + window.scrollY + 6) + "px";
    box.hidden = false;
  }
  document.querySelectorAll("a.wl").forEach(function (link) {
    var slug = link.getAttribute("data-slug");
    link.addEventListener("mouseenter", function () {
      timer = setTimeout(function () {
        if (cache[slug]) { show(link, cache[slug]); return; }
        fetch("/api/concepts/" + slug + "/preview").then(function (r) { return r.ok ? r.json() : null; }).then(function (data) {
          if (data) { cache[slug] = data; show(link, data); }
        }).catch(function () {});
      }, 250);
    });
    link.addEventListener("mouseleave", function () { clearTimeout(timer); box.hidden = true; });
  });
})();


// Inbox badge: proposals waiting plus jobs running, refreshed every 20 s.
(function () {
  var badge = document.getElementById("inbox-badge");
  if (!badge) { return; }
  async function refresh() {
    try {
      var s = await fetch("/api/jobs").then(function (r) { return r.ok ? r.json() : null; });
      if (!s) { return; }
      var n = (s.pending || 0) + (s.running || 0);
      badge.hidden = n === 0;
      badge.textContent = s.running ? n + "…" : String(n);
      badge.title = (s.pending || 0) + " proposals waiting, " + (s.running || 0) + " jobs running";
    } catch (e) {}
  }
  refresh();
  setInterval(refresh, 20000);
})();
