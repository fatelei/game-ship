# WeChat Mini Games

[微信公众平台](https://mp.weixin.qq.com/) · [Game guide](https://developers.weixin.qq.com/minigame/dev/guide/) · [DevTools CLI](https://developers.weixin.qq.com/miniprogram/dev/devtools/cli.html)

## Build

- Check compileType=game, AppID, miniprogramRoot and build settings in project.config.json. Verify game.js and game.json under the resolved game root. Fix engine exports in their generator or build hooks.
- Use wx.createCanvas, window safe areas and the menu capsule rectangle. Separate logical touch coordinates from bitmap pixels. Handle touch IDs and cancellation. Pause timers and release inputs on wx.onHide. Avoid duplicate loops on wx.onShow. Test mute, first gesture and audio recovery on device. Hide inactive native buttons.
- Inspect DevTools package analysis for mixed projects, atlases, subpackages, audio paths, case and size. Exclude other builds, docs and tests via packOptions.ignore. Preserve babelSetting.ignore and user edits.

## Networking and rankings

Check 版本管理 → 网络类型设置, filing status and the effective 用户隐私保护指引. In restricted 单机游戏 mode keep saves local and disable cloud reads, score writes, friend access and related UI. Verify account requirements before switching to 联网模式.

For friend rankings use managed storage and game.json openDataContext. Send personal scores and commands from the main domain. Read participating friends, sort and draw on the shared canvas in the open data domain. Display that canvas in the main domain. Keep best times per level. Test empty lists, denial, offline play, ties and level changes. Evaluate a separate service for global rankings.

Check 微信朋友关系 purpose and consent flow. For 1026 inspect the complete errMsg, network mode, declarations and consent status before diagnosing. Log only sanitized errors.

## Release

1. Check DevTools login, service port and local preview/upload help. Typical macOS CLI path is `/Applications/wechatwebdevtools.app/Contents/MacOS/cli`. Supply project path, version and notes. Save preview codes outside the package. Reuse authorized miniprogram-ci key references without copying keys.
2. Test simulator and device previews including weak networks, permission denial and decoding. If hardware is unavailable, provide the preview route and outstanding checks.
3. Verify the development build, version and notes in 版本管理. Configure 体验版, testers, review path, category, credentials and privacy as needed. Recheck filing restrictions separately at upload, review and release. Confirm submission and verify the live version after the selected rollout. Report remaining console steps.
