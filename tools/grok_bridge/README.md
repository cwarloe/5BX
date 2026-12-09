# Grok bridge — load Drive stills into Grok Imagine by script

Used on 9 December 2026 to give Grok Imagine the exact native PNGs from Drive without anyone uploading files by hand. It runs entirely in Charles's own Chrome, through Claude in Chrome's JavaScript tool. No credentials are copied, and no file leaves his browser except into his own Grok account.

## Why it is needed

- grok.com's content security policy blocks `fetch` to Drive, GitHub raw and jsDelivr, so the Grok page cannot download the stills itself.
- The Claude workspace shell cannot reach `assets.grok.com` or Drive.
- A Drive thumbnail URL (`drive.google.com/thumbnail?id=FILE_ID&sz=w1920`) opened in Charles's signed-in Chrome redirects to `lh3.googleusercontent.com` and returns the full 1920-pixel image.

## How it works

1. **Helper tab** (an ordinary tab): navigate to the Drive thumbnail URL. It lands on `lh3.googleusercontent.com`, so `fetch(location.href)` works same-origin. Store the blob in that origin's IndexedDB (`kfdb`, store `kf`) under a short name such as `C4_R01`. Repeat for each still. IndexedDB survives tab changes; Drive's redirect drops `window.opener`, which is why the helper tab is separate.
2. **Popup tab**: from the Grok tab run `window.open('https://lh3.googleusercontent.com/favicon.ico','kfpop')`. That popup is on the same origin as the helper, so it can read the IndexedDB, and it keeps `window.opener` pointing at the Grok tab. It sends each blob with `window.opener.postMessage({kfname, blob}, '*')`.
3. **Grok tab**: a `message` listener stores blobs in `window.__kf`. `__upload([...names])` builds `File`s, puts them in Grok's hidden `input[type=file]` with a `DataTransfer` and fires `change`. Upload order sets `Image 1`, `Image 2` and so on.
4. **Tag the images** by typing `@` in the prompt box and choosing `Image N`. Keyboard `Down` and `Return` pick from the list.
5. **Fetch results back** with `fetch(url, {credentials: 'include'})`. Without `include` the asset URL returns 403, and even with it there are occasional 403s, so retry. Save to Charles's Downloads with an `<a download>` click; Drive sync puts it in his Drive `Downloads` folder, and the Drive connector's `copy_file` then files a named copy in the right chart folder.

The code is in [grok_bridge.js](grok_bridge.js). Paste the Grok-tab block into the Grok tab, the helper block into the helper tab, and the popup block into the popup.

## Gotchas

- A full page load of the Grok tab (Back button, typing a URL) wipes `window.__kf`. Re-run the Grok-tab bootstrap, then resend from the popup; IndexedDB still has everything. Move around Grok with its sidebar links, which do not reload.
- If the Claude in Chrome extension stops responding, the popup tab may have died. Open a new one from the Grok tab; IndexedDB is per origin, so nothing is lost.
- `__sheet(videoUrl, N, cols, crop)` draws N frames of a Grok video onto canvases on the page for a quick contact sheet. Drawing a cross-origin video onto a canvas for display is allowed; reading pixels back is not, so this is for viewing only.
- Do not commit Grok asset URLs: they contain Charles's account ID. Record the generation ID (the UUID after `/generated/` or `/imagine/post/`) instead.
