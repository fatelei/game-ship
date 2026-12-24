# Xiaohongshu MiniTool

Open [Creator Center](https://creator.xiaohongshu.com/new/red-app) → Builder Hub → 小工具. Verify [current capabilities](https://miniapp-sandbox.xiaohongshu.com/minitool/doc), account access and existing entries.

## Choose a route

- Manual upload. Under 调整为符合小红书规范的代码格式 get the complete current 改写口令 for a new tool or existing H5. Obtain the matching official skill from the specified source. Unpack separately, read SKILL.md and inspect scripts before use. Follow that version's adaptation, validation, repair and packaging steps. Upload the complete ZIP in step two.
- Delegated. Under 用agent创作 verify the scope of 让agent帮我管理小工具. Use the current 开发口令 for authorized development, testing, preview, upload or status checks. Check beta AI API restrictions. Use the supported console route when third-party uploads are unavailable.
- Reuse authorized sessions. Keep prompts and credentials out of files, logs and replies. Without access, complete local work and identify the missing official step.

## Build and verify

1. Produce a standalone web build. Detect injected window.xhs, window.xhs.miniTool and individual methods. Remove Toy SDK, WeChat open data, Tap login and external analytics. No direct internet or CDN requests. Inspect CSS, dynamic imports, fonts, media and libraries.
2. Use one HTML entry, preferably index.html at root. Load packaged JS via `<script src="./app.js"></script>` and use addEventListener. Avoid inline scripts, handler attributes, javascript: URLs, eval, new Function, WebAssembly and SharedArrayBuffer. Inline CSS is allowed. Besides HTML, CSS and JS, package only png, jpg, jpeg, gif, webp, svg, mp3, m4a, aac, wav, mp4, woff, woff2 and json. Use relative paths. Keep critical files in the main bundle. Include optional optimized assets under assets/.
3. Target ES2017 and Chrome/WebView 61 including dependencies. Provide CSS fallbacks and feature checks. Test resizing, safe areas and input with getWindowInfo where available. Declare only required permissions such as camera, microphone, avatar and nickname. Handle denial.
4. Use miniTool.getStorage and setStorage from 9.46.0. Browser storage compatibility requires a confirmed older client and actual need. On unknown version, missing APIs, denial, quota or failure keep progress in memory and warn about persistence. For upgrades follow §3.7. Make migration retryable, read back writes, retain originals and preserve newer saves. Verify beta eligibility and versions for cloud storage and rankings. Otherwise keep local scores.
5. Run the xhs checker on the final ZIP and record official validation separately. Rebuild and retest fixes. Preview the same ZIP, test Canvas/WebGL stability on Android hardware and cross-check iOS. Record device, client and gaps. For black screens check script policy, syntax, paths and rendering support.
6. Verify name, gameplay, cover, declarations and version. Submit within scope. Record the digest, preview or live link, review status and rejection reasons.
