# Game Ship

[English](README.md)

为 Codex 提供的小游戏发布 Skill（英文指令，中文上架材料）。覆盖 TapTap、Bilibili Toy、微信小游戏和小红书小工具，帮助开发者分平台适配、验包、准备材料和跟踪审核。

## 安装

首次安装可在终端运行以下命令。已有同名 Skill 时先比较版本，保留本地修改。

```sh
git clone https://github.com/fatelei/game-ship.git
skills="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skills"
test ! -e "$skills/game-publish-cn" && cp -R game-ship/game-publish-cn "$skills/"
```

重新打开 Codex，在游戏项目中输入以下请求。

> 用 $game-publish-cn 检查当前游戏，分别为四个平台打包自测，列出缺少的上架材料，暂不上传。

## 分平台指南

- [TapTap](game-publish-cn/references/taptap.md)
- [Bilibili Toy](game-publish-cn/references/toy.md)
- [微信小游戏](game-publish-cn/references/wechat.md)
- [小红书小工具](game-publish-cn/references/xhs.md)
- [通用上架材料](game-publish-cn/references/materials.md)

## 本地预检

在仓库根目录使用 Python 3.9 或更高版本运行。把示例路径换成实际产物路径。

```sh
python3 game-publish-cn/scripts/check.py tap dist/tap.zip
python3 game-publish-cn/scripts/check.py toy dist/toy.zip
python3 game-publish-cn/scripts/check.py wx ./wechat
python3 game-publish-cn/scripts/check.py xhs dist/xhs.zip
```

脚本只读取本地文件，检查包结构和常见资源问题。发布前仍需按各平台要求完成官方校验、真机测试和账号授权。
