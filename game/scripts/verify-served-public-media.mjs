/** Verify that GitHub Pages serves the exact owner-approved video bytes. */
import { createHash } from "node:crypto";
import { fileURLToPath } from "node:url";
import path from "node:path";
import { SITE_MEDIA_APPROVAL_RECORDS } from "./public-media-approvals.mjs";

const PAGE_BASE = "https://cwarloe.github.io/5BX/";

export function pageMediaURL(baseUrl, relativePath) {
  const url = new URL(baseUrl);
  if (url.href !== PAGE_BASE && url.href !== PAGE_BASE.slice(0, -1)) {
    throw new Error("unexpected public Pages origin or path");
  }
  return new URL(relativePath, PAGE_BASE).href;
}

export async function verifyServedPublicMedia({
  baseUrl,
  approvals = SITE_MEDIA_APPROVAL_RECORDS,
  fetchImpl = fetch,
  attempts = 12,
  delayMs = 5000,
} = {}) {
  if (!Number.isSafeInteger(attempts) || attempts < 1 || !Number.isSafeInteger(delayMs) || delayMs < 0) {
    throw new Error("invalid verification retry configuration");
  }
  for (const approval of approvals) {
    const url = pageMediaURL(baseUrl, approval.path);
    let matched = false;
    for (let attempt = 0; attempt < attempts; attempt += 1) {
      try {
        const response = await fetchImpl(url, {
          redirect: "error",
          cache: "no-store",
          signal: AbortSignal.timeout(15000),
        });
        if (response.ok) {
          const actual = createHash("sha256").update(Buffer.from(await response.arrayBuffer())).digest("hex");
          matched = actual === approval.sha256;
        }
      } catch {
        matched = false;
      }
      if (matched) break;
      if (attempt < attempts - 1 && delayMs) {
        await new Promise((resolve) => setTimeout(resolve, delayMs));
      }
    }
    if (!matched) throw new Error("HOLD public Pages: served video does not match an exact approved SHA-256");
  }
  return approvals.length;
}

async function main(argv = process.argv.slice(2)) {
  if (argv.length !== 2 || argv[0] !== "--base-url") {
    console.error("HOLD public Pages: expected --base-url <deployment-page-url>");
    return 2;
  }
  try {
    const count = await verifyServedPublicMedia({ baseUrl: argv[1] });
    console.log(`PASS public Pages served-byte verification: ${count} exact approved video(s)`);
    return 0;
  } catch {
    console.error("HOLD public Pages: served-byte verification failed");
    return 1;
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.exitCode = await main();
}
