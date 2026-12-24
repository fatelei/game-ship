---
name: game-publish-cn
description: Plan compatibility, port, package, test, publish, update or troubleshoot games for TapTap, Bilibili Toy, WeChat Mini Games and Xiaohongshu MiniTool. Use for store materials and review status too.
---

# Game Ship

Respect the requested stage and platforms. Plan for all four by default during development. The original three are TapTap, Toy and WeChat. Building a game alone grants no upload permission. Keep status checks read-only. Reply in the user's language. Default to Simplified Chinese for listings and review materials.

Load only relevant guides. Check current console and CLI requirements.

- [TapTap](references/taptap.md) — native or H5, CLI, package binding
- [Bilibili Toy](references/toy.md) — web SDK, ZIP, visibility
- [WeChat Mini Games](references/wechat.md) — DevTools, privacy, friend rankings
- [Xiaohongshu MiniTool](references/xhs.md) — official prompts, container, validation
- [Release materials](references/materials.md) — screenshots, DOCX, handoff

## Workflow

1. Check project instructions, pending changes, release history, account, publisher, app ID and version. Reuse existing listings. Resolve ambiguous matches and pending review conflicts before writing. Keep IDs, credentials, declarations and assets project-specific.
2. Share gameplay and assets. Isolate canvas, input, saves, audio, lifecycle and host APIs. Avoid global API substitutions. Test missing SDKs and denied permissions. Build from clean staging directories outside other upload roots or explicitly exclude them. Omit secrets, source trees, tests, stale builds and store materials.
3. Run the relevant offline check on the final directory or ZIP. For WeChat pass the project containing project.config.json.

```sh
CHECK="${CODEX_HOME:-$HOME/.codex}/skills/game-publish-cn/scripts/check.py"
python3 "$CHECK" toy dist/toy.zip
python3 "$CHECK" tap dist/tap.zip
python3 "$CHECK" h5 dist/h5
python3 "$CHECK" wx ./wechat
python3 "$CHECK" xhs dist/xhs.zip
```

4. Fix errors and review warnings. Run regressions across affected builds. Test cold start, assets, rotation, safe areas, touch cancellation, audio, backgrounding, retries and save recovery. Distinguish simulation, host preview and device tests.
5. Verify audience, linked posts, release mode and artifact before publishing. Use confirmed facts for privacy, rights and filings. Leave personal signatures and identity checks to the owner. Keep credentials, login codes and player data private. On timeout check receipts and drafts before retrying. Pause uncertain writes and continue other authorized work.
6. Report each platform's artifact path, version, verified link, status, blockers and next action. Distinguish local validation, upload, binding, submission, approval and public availability.
