import assert from "node:assert/strict";
import { test } from "node:test";
import { validateMediaApprovals, SITE_MEDIA_APPROVALS, MediaApprovalError } from "./public-media-approvals.mjs";

const valid = {
  schema_version: 1,
  approvals: [{
    path: "video/test.mp4",
    sha256: "a".repeat(64),
    classification: "TEST_ONLY",
    destination: "5BX_GITHUB_PAGES",
    owner_approval: "Charles approved these exact public test bytes",
  }],
};

test("approval manifest is strict, duplicate-free and scoped to exact Paths and SHA-256", () => {
  assert.equal(validateMediaApprovals(valid)["video/test.mp4"], "a".repeat(64));
  assert.equal(Object.getPrototypeOf(SITE_MEDIA_APPROVALS), null);
  assert.throws(() => validateMediaApprovals({ ...valid, schema_version: 2 }), MediaApprovalError);
  assert.throws(() => validateMediaApprovals({ ...valid, approvals: [...valid.approvals, ...valid.approvals] }), MediaApprovalError);
  for (const field of [
    { path: "../outside.mp4" }, { path: "/absolute.mp4" }, { path: "video/./test.mp4" },
    { sha256: "X".repeat(64) }, { sha256: "a".repeat(63) },
    { classification: "READY_FOR_REVIEW" }, { destination: "YOUTUBE" }, { owner_approval: "yes" },
  ]) {
    assert.throws(() => validateMediaApprovals({
      ...valid, approvals: [{ ...valid.approvals[0], ...field }],
    }), MediaApprovalError);
  }
});
