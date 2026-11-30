#!/usr/bin/env node
"use strict";
// Last-step gate for Chart 1: the film storyboard, traveler, and native
// flipbook provenance must all name the same exact 29 source PNG slots.
// With --csv-dir, also validate the locally rendered per-frame SHA CSVs.

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const root = path.resolve(__dirname, "..");
const traveler = fs.readFileSync(path.join(root, "photo-traveler/chart1.html"), "utf8");
const storyboard = fs.readFileSync(path.join(root, "photo-traveler/chart1-storyboard.html"), "utf8");
const provenance = JSON.parse(fs.readFileSync(
  path.join(root, "photo-traveler/chart1_native_flipbooks_current_TEST.json"), "utf8"));
const match = storyboard.match(/const v16CurrentSequence=(\[[\s\S]*?\]);/);
assert.ok(match, "film storyboard must expose the active v16 sequence array");
const sequence = vm.runInNewContext(match[1], Object.create(null));
const keys = ["EX01", "EX02", "EX03", "EX04", "EX05A", "EX05B"];
assert.deepEqual(Array.from(sequence, x => x.code), keys, "six ordered tracks");
assert.deepEqual(Object.keys(provenance.exercises), keys, "provenance must track all six");

const csvDirArg = process.argv.indexOf("--csv-dir");
const csvDir = csvDirArg >= 0 && process.argv[csvDirArg + 1]
  ? path.resolve(process.argv[csvDirArg + 1]) : null;

function rowsFromCsv(input) {
  const rows = [];
  let row = [], cell = "", quoted = false;
  for (let i = 0; i < input.length; i++) {
    const ch = input[i];
    if (ch === '"') {
      if (quoted && input[i + 1] === '"') { cell += '"'; i++; }
      else quoted = !quoted;
    } else if (ch === "," && !quoted) {
      row.push(cell); cell = "";
    } else if ((ch === "\n" || ch === "\r") && !quoted) {
      if (ch === "\r" && input[i + 1] === "\n") i++;
      if (cell.length || row.length) { row.push(cell); rows.push(row); }
      row = []; cell = "";
    } else cell += ch;
  }
  if (cell.length || row.length) { row.push(cell); rows.push(row); }
  return rows;
}

let slots = 0;
const distinct = new Set();
for (const section of sequence) {
  const ex = provenance.exercises[section.code];
  assert.ok(ex, "missing manifest exercise " + section.code);
  assert.equal(section.flip, ex.native_flipbook_drive_id,
    section.code + " active flipbook link is stale");
  assert.ok(traveler.includes(ex.native_flipbook_drive_id),
    section.code + " is not linked from the active pose traveler");
  assert.equal(section.frames.length, ex.frames.length, section.code + " pose count drift");
  for (let i = 0; i < section.frames.length; i++) {
    const [phase,, driveId,, status] = section.frames[i];
    const expected = ex.frames[i];
    assert.equal(phase, expected.phase, section.code + " phase order drift at " + i);
    assert.equal(driveId, expected.drive_id, section.code + " selected native PNG changed at " + phase);
    assert.ok(typeof driveId === "string" && driveId.length > 12,
      section.code + " phase is missing its native PNG: " + phase);
    assert.notEqual(status, "lowres", section.code + " has a lowres native placeholder");
    assert.match(expected.sha256, /^[a-f\d]{64}$/, section.code + " missing source SHA-256");
    distinct.add(expected.drive_id);
    slots++;
  }
  if (csvDir) {
    const csv = path.join(csvDir, section.code + "_NATIVE_CURRENT_480P_REVIEW_TEST.csv");
    assert.ok(fs.existsSync(csv), section.code + " missing local rendered SHA evidence " + csv);
    const rows = rowsFromCsv(fs.readFileSync(csv, "utf8"));
    const head = rows.shift();
    for (const field of ["pose_id", "source_file", "source_sha256"]) {
      assert.ok(head.includes(field), section.code + " CSV missing " + field);
    }
    const phaseIndex = head.indexOf("pose_id");
    const shaIndex = head.indexOf("source_sha256");
    const fileIndex = head.indexOf("source_file");
    assert.ok(rows.length >= ex.frames.length && rows.length % ex.frames.length === 0,
      section.code + " CSV has incomplete cycles");
    for (let i = 0; i < rows.length; i++) {
      const expected = ex.frames[i % ex.frames.length];
      assert.equal(rows[i][phaseIndex], expected.phase, section.code + " CSV phase drift at " + i);
      assert.equal(rows[i][shaIndex], expected.sha256, section.code + " CSV source SHA drift at " + i);
      assert.equal(path.basename(rows[i][fileIndex]), expected.file,
        section.code + " CSV source filename drift at " + i);
    }
  }
}
assert.equal(slots, 29, "Chart 1 must have exactly 29 ordered slots");
assert.equal(distinct.size, 18, "Chart 1 currently selects 18 distinct native files");
const repeats = {
  EX01: [["T01", "T03", "T05"]],
  EX02: [["S01", "S04"]],
  EX03: [["L01", "L03", "L05"]],
  EX04: [["K01", "K05"], ["K02", "K04"]],
  EX05A: [["R01", "R05"]],
  EX05B: [["C01", "C05"], ["C02", "C04"]]
};
for (const [code, groups] of Object.entries(repeats)) {
  const frames = provenance.exercises[code].frames;
  for (const group of groups) {
    const sources = group.map(phase => frames.find(x => x.phase === phase));
    assert.ok(sources.every(Boolean), code + " missing explicit return");
    assert.equal(new Set(sources.map(x => x.drive_id + ":" + x.sha256)).size, 1,
      code + " repeated return must be exactly the same image");
  }
}
console.log("PASS: 6 current native 480p flipbook links, 29 exact storyboard source slots, 18 unique PNG SHA records" +
  (csvDir ? ", and all rendered source CSV cycles" : "") + ".");
