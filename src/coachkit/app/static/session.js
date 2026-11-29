// The Session page: turns run in the background on the server.
// - Every form with class "turn-form" is sent with fetch, with a turn id, and retried if the
//   connection drops; the server ignores a turn id it has already accepted, so a retry never
//   sends an answer twice.
// - While a turn runs, the page shows what the coach is doing and for how long, swaps in new
//   lines of the conversation as they appear, and reloads when the turn ends.
// - Questions, probes and feedback are read aloud when the Voice settings say so.
window.coachSession = function (opts) {
  var chat = document.getElementById("chat");
  var working = document.getElementById("working");
  var what = document.getElementById("working-what");
  var clock = document.getElementById("working-time");
  var busy = !!opts.busy, timer = null, poller = null, since = null;

  function sleep(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  // Show the page as the server has it now, scrolled to the end. On /session#end already,
  // location.replace("/session#end") changes nothing and loads nothing, so reload instead.
  function showLatest() {
    if (location.pathname === "/session" && !location.search) {
      if (location.hash !== "#end") { location.hash = "#end"; }
      location.reload();
    } else {
      location.replace("/session#end");
    }
  }
  function turnId() {
    return (window.crypto && crypto.randomUUID) ? crypto.randomUUID() : String(Date.now()) + Math.random();
  }

  // --- reading aloud ---------------------------------------------------------------------------
  var spokenKey = "coach.spoken." + (opts.started || "");
  function spoken() { try { return parseInt(sessionStorage.getItem(spokenKey) || "-1", 10); } catch (e) { return -1; } }
  function setSpoken(n) { try { sessionStorage.setItem(spokenKey, String(n)); } catch (e) {} }
  function readNew() {
    if (!chat) { return; }
    var turns = chat.querySelectorAll(".turn");
    var from = spoken();
    if (from < 0) { setSpoken(turns.length); return; }  // first view: do not read the backlog
    for (var i = from; i < turns.length; i++) {
      var kind = turns[i].dataset.kind, who = turns[i].dataset.who;
      var wanted = who !== "you" && ((opts.readQuestions && (kind === "question" || kind === "probe")) ||
                                     (opts.readFeedback && (kind === "feedback" || kind === "grade")));
      var text = turns[i].querySelector(".speakable");
      if (wanted && text && window.coachSpeak) { window.coachSpeak(text.textContent, true); }
    }
    setSpoken(turns.length);
  }

  // --- progress ---------------------------------------------------------------------------------
  function tick() {
    if (!since || !clock) { return; }
    var s = Math.max(0, Math.round((Date.now() - since) / 1000));
    clock.textContent = Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2);
  }
  function showWorking(text, sinceIso) {
    if (!working) { return; }
    working.hidden = false;
    if (text && what) { what.textContent = text; }
    var t = sinceIso ? Date.parse(sinceIso) : NaN;
    since = isNaN(t) ? (since || Date.now()) : t;
    if (!timer) { timer = setInterval(tick, 1000); }
    tick();
  }
  async function refreshChat() {
    if (!chat) { return; }
    try {
      var html = await fetch("/session/chat").then(function (r) { return r.ok ? r.text() : null; });
      if (html === null) { return; }
      chat.innerHTML = html;
      readNew();
      var end = document.getElementById("end");
      if (end) { end.scrollIntoView({ block: "end" }); }
    } catch (e) {}
  }
  async function poll() {
    try {
      var s = await fetch("/api/session/status").then(function (r) { return r.ok ? r.json() : null; });
      if (s) {
        if (!s.busy) { showLatest(); return; }
        showWorking(s.what, s.since);
        if (chat && String(s.lines) !== chat.dataset.lines) { chat.dataset.lines = String(s.lines); await refreshChat(); }
        if (!chat && s.lines > 0) { showLatest(); return; }
      }
    } catch (e) {}  // a dropped poll is retried on the next tick
    poller = setTimeout(poll, 1500);
  }
  function startPolling() { if (!poller) { poller = setTimeout(poll, 600); } }

  // --- sending a turn ---------------------------------------------------------------------------
  function lock(form, on) {
    form.querySelectorAll("button, textarea, input, select").forEach(function (el) {
      if (on) { el.dataset.wasDisabled = el.disabled ? "1" : ""; el.setAttribute("aria-busy", "true"); }
      if (el.tagName === "BUTTON") { el.disabled = on ? true : el.dataset.wasDisabled === "1"; }
    });
  }
  document.querySelectorAll("form.turn-form").forEach(function (form) {
    form.addEventListener("submit", async function (event) {
      if (!window.fetch || !window.FormData) { return; }  // plain post still works
      event.preventDefault();
      var data;
      try { data = new FormData(form, event.submitter); } catch (e) { data = new FormData(form); }
      if (event.submitter && event.submitter.name && !data.has(event.submitter.name)) {
        data.append(event.submitter.name, event.submitter.value);
      }
      data.append("turn_id", turnId());
      lock(form, true);
      showWorking("Sending", null);
      var reply = null;
      // not form.action: the answer form has buttons named "action", which shadow that property
      for (var i = 0; i < 5 && !reply; i++) {
        try {
          var r = await fetch(form.getAttribute("action"), { method: "POST", body: data, headers: { "X-Coach": "fetch" } });
          if (r.ok) { reply = await r.json(); } else { await sleep(500 * (i + 1)); }
        } catch (e) { await sleep(500 * (i + 1)); }
      }
      if (!reply) {
        lock(form, false);
        if (working) { working.hidden = true; }
        alert("The app did not answer. Check that it is still running, then send again; your text is still in the box.");
        return;
      }
      if (reply.status === "refused") {
        location.replace("/session?ok=0&msg=" + encodeURIComponent(reply.detail || "That could not be started."));
        return;
      }
      if (window.speechSynthesis) { window.speechSynthesis.cancel(); }
      showLatest();
    });
  });

  // --- the answer box ---------------------------------------------------------------------------
  var intake = document.getElementById("intake");
  document.querySelectorAll("input[name=flavor]").forEach(function (r) {
    r.addEventListener("change", function () { if (intake) { intake.textContent = r.dataset.intake; } });
  });
  var box = document.getElementById("text"), send = document.getElementById("send");
  if (box && send) {
    box.addEventListener("keydown", function (e) {
      if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); send.click(); }
    });
  }
  var button = document.getElementById("ptt"), status = document.getElementById("ptt-status");
  if (button && window.coachRecorder) {
    window.coachRecorder({
      button: button,
      status: status,
      keep: document.getElementById("keep"),
      stopLabel: "Stop and transcribe",
      spaceBar: true,
      onText: function (text, data) {
        box.value = (box.value ? box.value + " " : "") + text;
        document.getElementById("words").value = data && data.timings ? JSON.stringify(data.timings) : "";
        document.getElementById("audio").value = data && data.audio_path ? data.audio_path : "";
        status.textContent = status.textContent + "; check the text, then send";
        box.focus();
      }
    });
  }

  readNew();
  var end = document.getElementById("end");
  if (end && chat && chat.children.length) { end.scrollIntoView({ block: "end" }); }
  if (busy) {
    showWorking(what ? what.textContent : "", working ? working.dataset.since : null);
    startPolling();
  }
};
