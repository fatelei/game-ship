# TapTap

[官方 CLI](https://developer.taptap.cn/v3/cli/) · [小游戏工程](https://developer.taptap.cn/minigameapidoc/dev/tutorial/overview/) · [素材要求](https://developer.taptap.cn/docs/store/release/publish/material/)

## 识别与创建

先执行 `taptap-cli version`、`auth status`、`overview --json`。缺少工具时按官方说明安装 @taptap/cli。登录由用户在官方链接完成，不读取凭据文件。查 `taptap-cli skills list`，按阶段用 `taptap-cli skills read <名称>` 读取本机 taptap-identity、taptap-publish-game、taptap-materials、taptap-package-management、taptap-app-edit 或 taptap-qualification。用 `schema 服务 操作` 或完整命令的 `--help` 核对输入。

- 用 `app +list --dev-id <厂商ID> --kw "<游戏名>"` 查重，匹配后再读实际资料。确认厂商在此作品中的开发、发行角色与枚举含义，不根据英文名称猜。新建用 app create 预览，按用户已确认的游戏名、分类、角色和包体方向执行，复用预览的幂等键和数据。读回 app analyze-status 和 package-management get-available-package-types。
- 微信 Canvas 项目可选 Tap 小游戏 mini_app，根目录检查 game.js、game.json、project.config.json。首个 tap.createCanvas 用作上屏画布，按宿主能力适配安全区、触控、后台、音频和本地存档。去除微信专属按钮、开放数据域和 AppID。若明确采用 H5，走 H5 构建和 upload-h5-package 流程。应用已声明的包体类型不能擅自切换。
- 后续命令带本项目的 --dev-id、--app-id。新版本先查草稿是否可编辑和包体库已有版本，避免重复建包。需要建草稿时按当前 CLI 预览、创建并重读字段快照。

## 原生小游戏发布路径

1. 用 `upload-mini-app-package <目录或ZIP> --dry-run` 检查入口与归档。上传路径在工作目录内。获授权执行时改用 --yes。保存返回的 miniAppArtifactId、taskId、cliTaskId，分别用于建版和恢复任务。中断先查 task +list / +get，确认可续传时用 +resume。只有产物 ID 时，先查原上传回执和本地任务详情，以厂商、应用、产物 ID 和文件摘要核对，找回服务端 taskId。cliTaskId 仅用于本地任务，不能当作 taskId。再查已有开发版本，无法确认对应关系时停止建版，避免重复上传。
2. 用 `package-management +create-mini-app-version --artifact-id <产物ID> --task-id <任务ID> --version-name <版本> --idempotency-key <本次稳定键> --dry-run`。核对后同一参数改用 --yes，按需加 --qr-output 指定自测码。读 list-mini-app-packages 确认真正的 package_id，核实横竖屏、扫码实测与平台自动测试结果。
3. 用 app list-packages 找到 ready 候选和 package_slots.main。可用时将候选的 package_id 原类型填到 package.id，type 取候选 type，slot 用 main，expected 原样带回。app select-package 预览后执行，再读 current_bindings。产物上传、开发版本、自测、资料主包绑定是四个独立状态。核准材料另有选包入口时按其要求再选已自测版本。
4. app get-module 分别读 basic-info、developer-info、assets-upload、profile-promotion、platform-status。按实际 image_spec 和 collection_spec 备图。upload 预览并上传图片，资料写入保留 url 和完整 info。app save-changes 每个字段带最近一次 current_value 作为 expected，截图数组按意图设置 op。保存后回读，冲突先查差异。上传素材库本身不会更新商店页。
5. 用 `app +readiness --with-precheck` 核对文案、素材、资质、预审和分发。检查预审反馈，即使 can_submit 为真也不能推断内容通过。横图保留完整标题，去掉无关宣传语和操作指令。修正后重跑。查 qualification get-assessment、get-privacy-progress、get-mini-app-filing-progress，按实际结果核对联网、内购、AI、IP、适龄、隐私、备案和其他资质。区分制作时用 AI 和游戏内接入 AI。微信的办理记录不能证明 TapTap 已完成。
6. 分别确认 Android、iOS 等可见平台允许的状态和上线安排。敬请期待、预约、正式上线互不等价。依本机审核流程准备快照、预检、提交、查询 app list-versions。区分审核通过后自动上线与手动发布。对需要本人操作的事项提供后台实际链接。
