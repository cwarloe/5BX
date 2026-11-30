/** Code-owned, exact-byte Pages media approvals. Do not accept CLI/env overrides. */
import records from "../public-media-approvals.json" with { type: "json" };

export class MediaApprovalError extends Error {}

export function validateMediaApprovals(input) {
  if (!input || input.schema_version !== 1 || !Array.isArray(input.approvals)) {
    throw new MediaApprovalError("invalid public media approval manifest");
  }
  const approved = Object.create(null);
  for (const record of input.approvals) {
    if (!record || typeof record.path !== "string" ||
      !/^[a-zA-Z0-9_./-]+\.(?:mp4|webm|mov|m4v)$/.test(record.path) ||
      record.path.startsWith("/") || record.path.split("/").some((part) => part === ".." || part === "." || part === "") ||
      typeof record.sha256 !== "string" || !/^[a-f0-9]{64}$/.test(record.sha256) ||
      !["HISTORICAL_REFERENCE", "TEST_ONLY"].includes(record.classification) ||
      record.destination !== "5BX_GITHUB_PAGES" ||
      typeof record.owner_approval !== "string" || record.owner_approval.trim().length < 20 ||
      Object.hasOwn(approved, record.path)) {
      throw new MediaApprovalError("invalid, duplicate, or unauthorized public media approval");
    }
    approved[record.path] = record.sha256;
  }
  return Object.freeze(approved);
}

export const SITE_MEDIA_APPROVALS = validateMediaApprovals(records);
export const SITE_MEDIA_APPROVAL_RECORDS = Object.freeze(records.approvals.map((item) => Object.freeze(item)));
