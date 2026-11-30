import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { test } from "node:test";
import { pageMediaURL, verifyServedPublicMedia } from "./verify-served-public-media.mjs";

const bytes = Buffer.from("exact owner-authorized test bytes");
const approval = {
  path: "photo-traveler/assets/review.mp4",
  sha256: createHash("sha256").update(bytes).digest("hex"),
};
const baseUrl = "https://cwarloe.github.io/5BX/";

test("live verification accepts only the exact 5BX GitHub Pages base URL", () => {
  assert.equal(pageMediaURL(baseUrl, approval.path), `${baseUrl}${approval.path}`);
  assert.equal(pageMediaURL(baseUrl.slice(0, -1), approval.path), `${baseUrl}${approval.path}`);
  for (const wrong of [
    "http://cwarloe.github.io/5BX/", "https://other.github.io/5BX/",
    "https://cwarloe.github.io/", "https://cwarloe.github.io/5BX/../",
    "https://cwarloe.github.io/5BX/evil/",
  ]) assert.throws(() => pageMediaURL(wrong, approval.path));
});

test("served-byte verifier passes an exact response", async () => {
  const requests = [];
  const count = await verifyServedPublicMedia({
    baseUrl, approvals: [approval], attempts: 1, delayMs: 0,
    fetchImpl: async (url, options) => {
      requests.push({ url, ...options });
      return new Response(bytes, { status: 200 });
    },
  });
  assert.equal(count, 1);
  assert.equal(requests[0].url, `${baseUrl}${approval.path}`);
  assert.equal(requests[0].redirect, "error");
  assert.equal(requests[0].cache, "no-store");
});

test("served-byte verifier fails on missing bytes, replacement, or fetch failure", async () => {
  for (const fetchImpl of [
    async () => new Response(null, { status: 404 }),
    async () => new Response(Buffer.from("different"), { status: 200 }),
    async () => { throw new Error("network error"); },
  ]) {
    await assert.rejects(verifyServedPublicMedia({
      baseUrl, approvals: [approval], attempts: 2, delayMs: 0, fetchImpl,
    }), /HOLD public Pages/);
  }
});
