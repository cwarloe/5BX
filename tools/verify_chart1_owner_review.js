#!/usr/bin/env node
"use strict";
/* Verify the independent, provisional owner-facing Chart 1 review selection.
 * Does not rewrite the older 29-slot production manifest or native-source reel.
 */
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const root = path.resolve(__dirname, "..");
const file = p => fs.readFileSync(path.join(root, p), "utf8");
const record = JSON.parse(file("photo-traveler/chart1_owner_review_selected_TEST.json"));
const codes = ["EX01", "EX02", "EX03", "EX04", "EX05A", "EX05B"];
assert.deepEqual(record.exercises.map(e => e.code), codes);
assert.equal(record.schema, "5bx-chart1-owner-review/v1");
assert.match(record.status, /PROVISIONAL/);
assert.equal(record.default_aspect.includes("horizontal 16:9"), true);
const ids = new Map(), hashes = new Set();
for (const e of record.exercises) {
  assert.equal(e.slots.length, 5, e.code + " must have five chronological positions");
  for (const s of e.slots) {
    assert.match(s.phase, /^[A-Z]\d\d$/);
    assert.match(s.id, /^[A-Za-z0-9_-]+$/);
    assert.match(s.sha256, /^[a-f0-9]{64}$/);
    assert.equal(typeof s.label, "string");
    hashes.add(s.sha256);
    if (ids.has(s.id)) assert.equal(ids.get(s.id), s.sha256, "same Drive ID must have same SHA");
    ids.set(s.id, s.sha256);
  }
  assert.equal(e.slots[0].id, e.slots[4].id, e.code + " must show exact same return image");
  if (["EX02", "EX04", "EX05A", "EX05B"].includes(e.code)) {
    assert.equal(e.slots[1].id, e.slots[3].id, e.code + " must reuse the exact same return/changeover still");
  }
  if (e.code === "EX03") {
    assert.equal(e.verdict, "HOLD");
    assert.equal(e.video, null, "leg raise has no qualifying best video");
    assert.ok(e.diagnostic, "leg raise rejected motion should remain traceable");
    assert.notEqual(e.slots[1].id, e.slots[3].id, "leg-raise should show two physical legs");
  } else {
    assert.ok(e.video && e.video.id && e.video.status, e.code + " must have a best video candidate");
  }
}
assert.equal(ids.size, 18, "18 distinct source PNG Drive IDs");
assert.equal(hashes.size, 18, "18 distinct source PNG SHA-256s");
for (const p of ["photo-traveler/chart1.html", "photo-traveler/chart1-storyboard.html"]) {
  const html = file(p);
  assert.match(html, /id="owner-review"/, p + " missing owner review");
  assert.match(html, /id="c1or-app"/, p + " missing JS mount");
  assert.match(html, /chart1-owner-review\.css/);
  assert.match(html, /chart1-owner-review\.js/);
}
const js = file("photo-traveler/chart1-owner-review.js");
assert.match(js, /chart1_owner_review_selected_TEST\.json/);
assert.match(js, /data-act="loadvideo"/);
assert.match(js, /data-decision/);
const py = file("tools/render_chart1_owner_review.py");
assert.match(py, /sha256/);
assert.match(py, /preview_chart1_flipbook.py/);
console.log("PASS: 6 tracks, 30 ordered slots, 18 immutable PNGs, 5 candidate motion MP4s, 1 HOLD, 2 review pages, interactive and Python flipbooks");
