# Bilibili Toy

[Publish](https://www.bilibili.com/toy/publish/) · [Guide](https://www.bilibili.com/toy/publish/guide) · [SDK](https://www.bilibili.com/toy/publish/sdk)

## Build

- Put index.html at the ZIP root. Use relative paths and optional hash routing. Bundle media, fonts and decoders. Check generated URLs, extensions, counts, account limits, external service permissions and CSP. Remove test hosts and external navigation. Use toy.navigate for internal links.
- Load `<script src="//s1.hdslb.com/bfs/seed/toy/app/sdk/toy-sdk.js"></script>` in the head. Handle SDK timing and failure without blocking startup. Serve locally under /toy/test/ and check refresh, audio unlock, console errors and missing files before platform preview.
- Probe toy.isSupport and catch failures. Subscribe to onContainerChange for initial and updated viewport and safeArea in CSS pixels. Count the capsule only once. Fall back to getContainerState on resize or ordinary web layout. Unsubscribe on teardown. Map touches via canvas bounds. Test fullscreen, desktop, rotation and any enabled 边看边玩 layout with video and audio.
- Keep guest play available. Request profiles or payment only when needed. Merge cloud progress before batched checkpoint writes. Page close callbacks can be missed. Boards 1–5 retain the highest integer score. For timed runs use negative centiseconds within the supported range and reverse for display. Plan board allocation across levels. Submit once per result and allow for caching without polling. Check player input before public display.

## Publish

1. Verify account, eligibility, listing history, slug and draft. Prefer official tools or the authorized Chrome session. Limit MCP or CDP to the target page.
2. Preserve the slug on updates. For new entries set title, available path and game category. Upload the ZIP. Check current specs and cropping. Common sizes are 1200×900 for covers and 500×500 for icons.
3. Verify theme, discoverability, App-only access, 边看边玩, video links, watermarks and gifts. Check for link-only defaults. Explain linked 动态 visibility and deletion behavior. Obtain authorization for associations. Follow watermark rules for user content.
4. Preview for overlays, black screens, timeouts and safety checks. Read back title, slug, time, audience and status. After HTTP timeout inspect records and errors. Retry the same form and path once only after confirming non-acceptance. Never resubmit during review. Verify the live page after approval and distinguish preview links from public URLs.
