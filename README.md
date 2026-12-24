# Game Ship

[简体中文](README.zh-CN.md)

A Codex skill for adapting, checking and publishing mini games on four platforms in China. It keeps builds separate and prepares store listings and review notes in Chinese.

## Install

For a first install, run the following commands. If you already have a copy, compare it with the new version before replacing local changes.

```sh
git clone https://github.com/fatelei/game-ship.git
skills="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skills"
test ! -e "$skills/game-publish-cn" && cp -R game-ship/game-publish-cn "$skills/"
```

Reopen Codex in your game project and try this prompt.

> Use $game-publish-cn to build and test this game on all four platforms. List missing release materials. Keep everything local.

## Platform guides

- [TapTap](game-publish-cn/references/taptap.md)
- [Bilibili Toy](game-publish-cn/references/toy.md)
- [WeChat Mini Games](game-publish-cn/references/wechat.md)
- [Xiaohongshu MiniTool](game-publish-cn/references/xhs.md)
- [Release materials](game-publish-cn/references/materials.md)

## Check local builds

Run from the repository root with Python 3.9 or later. Substitute your build paths.

```sh
python3 game-publish-cn/scripts/check.py tap dist/tap.zip
python3 game-publish-cn/scripts/check.py toy dist/toy.zip
python3 game-publish-cn/scripts/check.py wx ./wechat
python3 game-publish-cn/scripts/check.py xhs dist/xhs.zip
```

The checker reads local files only. It checks structure and common asset issues. Publishing still requires platform access, official checks and device testing.
