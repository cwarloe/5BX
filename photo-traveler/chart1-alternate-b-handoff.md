# Chart 1 — Alternate B: production handoff (v1.x TEST)

## Resume links

- [Agent instructions](../AGENTS.md) · [Production instructions](../CLAUDE.md) · [Alternate B capture contract](ALTERNATE_B_CAPTURE.md)
- [Chart 1 storyboard](https://cwarloe.github.io/5BX/photo-traveler/chart1-alternate-b.html) · [Master portal](https://cwarloe.github.io/5BX/photo-traveler/master-alternate-storyboard.html#chart-1)
- [Private production folder](https://drive.google.com/drive/folders/13KIau3vDggby-cb-22m0u4B1BBmSI6NB)
- [Current partial native/reference flipbook](https://drive.google.com/file/d/1G-kH1UfVI6K6hDNp2n0VjrW3dJ-FIC5n/view) · [Exact-source partial manifest](https://drive.google.com/file/d/1qCM3iIVOqWbjrgbwH_-iy-yd8JvlibHy/view)
- [Historical reference-only flipbook](https://drive.google.com/file/d/1lwt7RvF_z6nRCHxRCIhp_TIwnbrdyppI/view) · [Reference manifest](https://drive.google.com/file/d/1jHHBxVOkqGsJkaASznjWantsHtwYjpKr/view)

## Verified checkpoint — December 2, 2026

Drive contains 40 files, including 23 original generation outputs (12 initial cards/boards, 6 individual photographs, 5 later rejected multi-pose outputs), 13 reference crops, 2 flipbooks and 2 manifests. All listed files have shared=false. No images committed to the public repository. All outputs preserved; no duplication or regeneration to recover them.

Two distinct native poses have passed individual-pose QA, not final sequence QA:
- [T01 overhead](https://drive.google.com/file/d/15cCuxOMY9vph-I8tUXzD0GlkLVSY3FsB/view) — SHA-256 `7b817e53b6caa222e150144ebc50bf6da051db1063f3f24f97aa41fdaf73dd9b`.
- [T02 forward bend](https://drive.google.com/file/d/1BWpepUnNuucD9imvAAOuA_hdg3KYdEhG/view) — SHA-256 `f41b190cada3095d9ce1af1ab879b6fb741c898999c0dbda119fb6218d92b21a`. Wider stance and scale than T01; reconcile before sequence lock.
- [Side-profile actor reference](https://drive.google.com/file/d/1nJUKlaLSvWmRPuQbAhk_KWCAg0krPIZV/view) and [S03 candidate](https://drive.google.com/file/d/1Ur1hc0uG6qWd59RmkSdCLVNsc6m9nIZi/view) retained; S03 lift too high and foot spacing unconfirmed.

The latest partial flipbook includes 4 native slots (T01 repeated three times and T02 once), 15 reference-crop slots and 10 explicit missing markers. It is not a complete native flipbook.

## Production instructions for the next chat

Read latest repo instructions, recent commits, open PRs and current Drive QA before each production session. Use the independent Alternate B actor, not Mark v1.6. Use actual T01 and the relevant pose reference. Request one native photograph of one person in one pose at a time, no titles, borders, collage, card or chart. Validate each output before moving on, archive the exact bytes, record source IDs, SHA-256, available prompt and QA. No batch image jobs. Do not ask the owner to approve each pose.

Resume T04: modest backward bend, arms straight overhead, frontal camera, stance and scale consistent with T01. Attempts 20–23 returned full exercise boards; next isolated T04 attempt returned no image due to the generation usage limit. Do not repeat failed approaches indefinitely. A clean chat and isolated reference may help but are not guaranteed. No new output exists from the quota-blocked attempt. Preserve the two successful poses.

Required sequence: T01 T02 T01 T04 T01; S01 S02 S03 S01; L01 L02 L01 L04 L01; K01 K02 K03 K02 K01; R01 R02 R03 R02 R01; C01 C02 C03 C02 C01. Total 18 distinct native stills, 29 slots. Reuse exact same PNG for repeated poses. Review mechanics and identity per storyboard; keep missing phases explicit, do not upscale crops and call them native. In particular: straight-leg partial sit-up with small shoulder lift; alternate prone leg raises with full matching shoes; chest low in knee push-up; running foot lift about four inches; short scissor stance and true limb exchange, small hop.

When all poses pass, reconcile scale, stance, anatomy, identity, clothing and camera. Rebuild 480p exact-source combined flipbook and per-slot hash/ID manifest, verify the storyboard matches, update Alternate B hosted page and master navigation, and verify signed-in previews where possible. Report limitations honestly. Do not modify original production assets, spend on paid video generation or publish a completed workout. No live deployment or signed-in preview verification claimed at this checkpoint.
