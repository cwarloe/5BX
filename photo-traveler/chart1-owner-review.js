(function () {
  "use strict";
  var root = document.getElementById("c1or-app");
  if (!root) return;
  var liveTimers = new Map(), model = null;
  function e(x) { return String(x == null ? "" : x).replace(/[&<>"']/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]; }); }
  function fileUrl(id) { return "https://drive.google.com/file/d/" + encodeURIComponent(id) + "/view"; }
  function thumb(id, width) { return "https://drive.google.com/thumbnail?id=" + encodeURIComponent(id) + "&sz=w" + width; }
  function key(code) { return "5bx-chart1-eyeballs-v1-" + code; }
  function card(ex) {
    var first = ex.slots[0], hasVideo = Boolean(ex.video);
    var stills = ex.slots.map(function (s, i) {
      var returnFrame = ex.slots.findIndex(function (t) { return t.id === s.id; }) < i;
      return '<button type="button" class="c1or-thumb" data-step="' + i + '" aria-label="View ' + e(ex.code + " " + s.phase + " " + s.label) + '">'
        + '<img loading="lazy" src="' + thumb(s.id, 220) + '" alt="' + e(s.label) + '">'
        + '<span>' + e(s.phase + " · " + s.label) + (returnFrame ? " ↺" : "") + '</span></button>';
    }).join("");
    var video = hasVideo
      ? '<div class="c1or-filmhead"><strong>Best available motion TEST</strong><span class="c1or-filmstate">' + e(ex.video.status) + '</span></div>'
        + '<p>' + e(ex.video.note) + '</p>'
        + '<div class="c1or-buttons"><button type="button" data-act="loadvideo">Play video on this page</button><a target="_blank" rel="noopener" href="' + fileUrl(ex.video.id) + '">Open MP4 in Drive</a></div>'
        + '<div class="c1or-video-embed" data-video-embed></div>'
        + (ex.alternative ? '<p class="c1or-secondary">Alternative: <a target="_blank" rel="noopener" href="' + fileUrl(ex.alternative.id) + '">' + e(ex.alternative.name) + '</a></p>' : "")
      : '<div class="c1or-filmhead"><strong>No qualifying video</strong><span class="c1or-hold">HOLD</span></div>'
        + '<p>The currently available clip does not demonstrate correct near/far leg alternation. It is <strong>not</strong> recommended as the best video.</p>'
        + (ex.diagnostic ? '<a target="_blank" rel="noopener" href="' + fileUrl(ex.diagnostic.id) + '">Open flawed diagnostic MP4 (not selected)</a>' : "");
    return '<article class="c1or-card" id="c1or-' + e(ex.code.toLowerCase()) + '" data-ex="' + e(ex.code) + '" data-position="0">'
      + '<header class="c1or-cardheader"><h3>' + e(ex.code + " · " + ex.title) + '</h3><span class="' + (ex.verdict === "HOLD" ? "c1or-hold" : "c1or-test") + '">' + e(ex.verdict) + '</span></header>'
      + '<p class="c1or-substatus">' + e(ex.status) + '</p>'
      + '<div class="c1or-twocol">'
      + '<div class="c1or-frames"><div class="c1or-stage"><a data-full href="' + fileUrl(first.id) + '" target="_blank" rel="noopener" title="Open actual full-resolution source PNG">'
      + '<img data-stage-image src="' + thumb(first.id, 1200) + '" alt="' + e(first.label) + '"><span data-stage-fallback class="c1or-fallback" hidden>Image preview blocked; open the original PNG</span></a></div>'
      + '<div class="c1or-player"><button type="button" data-act="prev" aria-label="Previous pose">◀</button><button type="button" data-act="play">Play flipbook</button><button type="button" data-act="pause" disabled>Pause</button><button type="button" data-act="next" aria-label="Next pose">▶</button><span data-phase>' + e(first.phase + " · " + first.label + " · 1/" + ex.slots.length) + '</span></div>'
      + '<div class="c1or-thumbstrip" aria-label="Selected chronological poses">' + stills + '</div>'
      + '<p class="c1or-small">These are actual high-resolution pose files shown as a frame-by-frame storyboard. The browser flipbook is a hard-cut pose preview, <strong>not AI-generated moving footage</strong>. Click any frame to inspect the source.</p></div>'
      + '<div class="c1or-film"><div class="c1or-motion">' + video + '</div><h4>What to inspect</h4><p>' + e(ex.review) + '</p>'
      + '<div class="c1or-review"><label>Reviewer verdict <select data-decision><option value="">Not reviewed</option><option value="Agree">Agree — use these poses</option><option value="Change">Needs changes</option><option value="Hold">Hold / undecided</option></select></label>'
      + '<label>Notes <textarea data-notes rows="3" placeholder="What looks right or wrong?"></textarea></label><p class="c1or-small">Your choices are saved in this browser only; use Copy review to send them back.</p></div>'
      + '</div></div></article>';
  }
  function getCardEx(cardNode) { return model.exercises.find(function (x) { return x.code === cardNode.dataset.ex; }); }
  function show(cardNode, index) {
    var ex = getCardEx(cardNode), i = (index + ex.slots.length) % ex.slots.length, s = ex.slots[i];
    cardNode.dataset.position = String(i);
    var img = cardNode.querySelector("[data-stage-image]"), link = cardNode.querySelector("[data-full]");
    img.hidden = false;
    cardNode.querySelector("[data-stage-fallback]").hidden = true;
    img.src = thumb(s.id, 1200);
    img.alt = ex.title + ": " + s.label;
    link.href = fileUrl(s.id);
    cardNode.querySelector("[data-phase]").textContent = s.phase + " · " + s.label + " · " + (i + 1) + "/" + ex.slots.length;
    cardNode.querySelectorAll("[data-step]").forEach(function (b, j) { b.classList.toggle("c1or-active", i === j); b.setAttribute("aria-pressed", i === j ? "true" : "false"); });
  }
  function pause(cardNode) {
    var code = cardNode.dataset.ex;
    if (liveTimers.has(code)) { clearInterval(liveTimers.get(code)); liveTimers.delete(code); }
    cardNode.querySelector('[data-act="play"]').disabled = false;
    cardNode.querySelector('[data-act="pause"]').disabled = true;
  }
  function play(cardNode) {
    pause(cardNode);
    var code = cardNode.dataset.ex;
    cardNode.querySelector('[data-act="play"]').disabled = true;
    cardNode.querySelector('[data-act="pause"]').disabled = false;
    liveTimers.set(code, window.setInterval(function () { show(cardNode, Number(cardNode.dataset.position) + 1); }, model.flipbook.hold_ms));
  }
  function remember(cardNode) {
    var x = {decision:cardNode.querySelector("[data-decision]").value, notes:cardNode.querySelector("[data-notes]").value};
    try { localStorage.setItem(key(cardNode.dataset.ex), JSON.stringify(x)); } catch (_err) {}
  }
  function restore(cardNode) {
    try {
      var data = JSON.parse(localStorage.getItem(key(cardNode.dataset.ex)) || "null");
      if (!data) return;
      cardNode.querySelector("[data-decision]").value = data.decision || "";
      cardNode.querySelector("[data-notes]").value = data.notes || "";
    } catch (_err) {}
  }
  function report() {
    var lines = ["5BX Chart 1 · Mark v1.6 · selected-source visual review", "Review set: photo-traveler/chart1_owner_review_selected_TEST.json"];
    root.querySelectorAll(".c1or-card").forEach(function (node) {
      var ex = getCardEx(node), decision = node.querySelector("[data-decision]").value || "Not reviewed";
      var note = node.querySelector("[data-notes]").value.trim();
      lines.push("", ex.code + " — " + ex.title + ": " + decision, "Pose sequence: " + ex.slots.map(function(s){return s.phase + "=" + s.id;}).join(" → "),
        "Best video: " + (ex.video ? fileUrl(ex.video.id) : "None qualified / HOLD"),
        "Reviewer notes: " + (note || "(none)"));
    });
    return lines.join("\n");
  }
  function copyReport(button) {
    var output = report();
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(output).then(function () { button.textContent = "Review copied"; }, function () { fallbackCopy(output, button); });
    } else fallbackCopy(output, button);
  }
  function fallbackCopy(value, button) {
    var t = document.createElement("textarea"); t.value=value; t.style.position="fixed"; t.style.opacity="0"; document.body.appendChild(t);t.select();
    try { document.execCommand("copy"); button.textContent="Review copied"; } catch(_err) { button.textContent="Select and copy the review text manually"; }
    t.remove();
  }
  function init(data) {
    if (!data || !Array.isArray(data.exercises) || data.exercises.length !== 6) throw Error("Invalid six-track review manifest");
    model = data;
    var legend = '<div class="c1or-intro"><div><strong>Selected source set · 18 unique high-resolution PNGs / 30 chronological pose slots</strong><p>Mark 1.6 TEST · video source lineage is tracked separately. Nothing on this page claims finished owner approval. All return poses reuse the exact same PNG.</p></div>'
      + '<div class="c1or-masters"><a href="' + fileUrl(data.master.id) + '" target="_blank" rel="noopener"><img src="' + thumb(data.master.id, 180) + '" alt="Mark 1.6 full-body master"><span>Identity master</span></a><a href="' + fileUrl(data.detail.id) + '" target="_blank" rel="noopener"><img src="' + thumb(data.detail.id, 180) + '" alt="Mark 1.6 reference face, profile and three-quarter views"><span>Face / side reference</span></a></div></div>'
      + '<div class="c1or-global"><button type="button" id="c1or-copy-all">Copy all review decisions</button><a target="_blank" rel="noopener" href="./chart1_owner_review_selected_TEST.json">Exact PNG / video source manifest</a><a href="https://github.com/cwarloe/5BX/blob/main/tools/render_chart1_owner_review.py" target="_blank" rel="noopener">Rebuild QA MP4 flipbooks (Python)</a></div>';
    root.innerHTML = legend + data.exercises.map(card).join("") + '<p class="c1or-footer">This shortlist is the human-eyeballs review candidate, separate from the older 29-slot reference reel further down. The source selections must be accepted before the older production manifest is replaced. Default format is horizontal 16:9. Angle is chosen by what works, not a mandatory camera specification.</p>';
    root.querySelectorAll(".c1or-card").forEach(function(node) { show(node,0);restore(node);});
  }
  root.addEventListener("click", function (ev) {
    var b = ev.target.closest("button"); if (!b) return;
    if (b.id === "c1or-copy-all") { copyReport(b); return; }
    var node = b.closest(".c1or-card"); if (!node) return;
    if (b.hasAttribute("data-step")) { pause(node);show(node,Number(b.dataset.step));return; }
    switch (b.dataset.act) {
      case "play": play(node);break;
      case "pause": pause(node);break;
      case "prev": pause(node);show(node,Number(node.dataset.position)-1);break;
      case "next": pause(node);show(node,Number(node.dataset.position)+1);break;
      case "loadvideo":
        var ex = getCardEx(node), target = node.querySelector("[data-video-embed]");
        if (!ex.video) return;
        target.innerHTML = '<iframe loading="lazy" title="' + e(ex.title + " selected test video") + '" allow="autoplay; fullscreen" allowfullscreen src="https://drive.google.com/file/d/' + encodeURIComponent(ex.video.id) + '/preview"></iframe><p>If Google Drive blocks the embedded player, use the MP4 link above.</p>';
        b.disabled=true;
        break;
    }
  });
  root.addEventListener("change", function(ev) { var n=ev.target.closest(".c1or-card");if(n)remember(n); });
  root.addEventListener("input", function(ev) { var n=ev.target.closest(".c1or-card");if(n)remember(n); });
  root.addEventListener("error", function(ev) {
    var img=ev.target;if(img.matches && img.matches("[data-stage-image]")){img.hidden=true;var card=img.closest(".c1or-card");if(card)card.querySelector("[data-stage-fallback]").hidden=false;}
  }, true);
  fetch("./chart1_owner_review_selected_TEST.json", {cache:"no-cache"}).then(function(r){if(!r.ok)throw Error("HTTP "+r.status);return r.json();})
    .then(init).catch(function(err){root.innerHTML='<p class="c1or-error">The review data could not load (' + e(err.message) + '). <a href="./chart1_owner_review_selected_TEST.json">Open the selected-source manifest</a> or try refreshing this page.</p>';});
})();
