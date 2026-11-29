// Start/stop recording for the Speak and Talk pages: one click (or the space bar) starts, the
// next stops; the elapsed time shows while recording and while the local transcriber works.
// After the transcript arrives, `onText(text, data)` gets it. Errors land in the status line
// and in `onError(message)`.
window.coachRecorder = function (opts) {
  var button = opts.button, status = opts.status;
  var recorder = null, chunks = [], stream = null, timer = null, started = 0, busy = false;
  var label = button.innerHTML;
  function say(t) { status.textContent = t; }
  function tick(prefix) {
    var s = Math.round((Date.now() - started) / 1000);
    say(prefix + " " + Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2));
  }
  async function start() {
    if (busy) { return; }
    try {
      stream = stream || await navigator.mediaDevices.getUserMedia({ audio: true });
    } catch (e) { say("microphone blocked: " + e.message); if (opts.onError) { opts.onError("microphone blocked: " + e.message); } return; }
    chunks = [];
    recorder = new MediaRecorder(stream);
    recorder.ondataavailable = function (e) { if (e.data.size) { chunks.push(e.data); } };
    recorder.onstop = send;
    recorder.start(1000);
    started = Date.now();
    button.classList.add("recording");
    button.innerHTML = opts.stopLabel || "Stop";
    timer = setInterval(function () { tick("recording"); }, 500);
    tick("recording");
  }
  function stop() {
    if (!recorder || recorder.state !== "recording") { return; }
    recorder.stop();
    clearInterval(timer);
    button.classList.remove("recording");
    button.innerHTML = label;
    busy = true;
    button.disabled = true;
    started = Date.now();
    timer = setInterval(function () { tick("transcribing on this PC…"); }, 500);
    tick("transcribing on this PC…");
  }
  async function send() {
    var form = new FormData();
    form.append("audio", new Blob(chunks, { type: (recorder && recorder.mimeType) || "audio/webm" }), "clip.webm");
    form.append("keep", opts.keep && opts.keep.checked ? "1" : "");
    try {
      var reply = await fetch("/api/voice", { method: "POST", body: form });
      var data = await reply.json();
      clearInterval(timer);
      if (!reply.ok) {
        var msg = data.detail || "transcription failed";
        say(msg);
        if (opts.onError) { opts.onError(msg); }
        return;
      }
      say(data.words + " words, " + data.duration_seconds + " s" + (data.audio_path ? ", audio kept" : ""));
      if (opts.onText) { opts.onText(data.text, data); }
    } catch (e) {
      clearInterval(timer);
      say("could not reach the app: " + e.message);
      if (opts.onError) { opts.onError("could not reach the app: " + e.message); }
    } finally {
      busy = false;
      button.disabled = false;
    }
  }
  function toggle() { if (recorder && recorder.state === "recording") { stop(); } else { start(); } }
  button.addEventListener("click", toggle);
  if (opts.spaceBar) {
    document.addEventListener("keydown", function (e) {
      if (e.code === "Space" && e.target === document.body) { e.preventDefault(); toggle(); }
    });
  }
  return { start: start, stop: stop, toggle: toggle };
};
