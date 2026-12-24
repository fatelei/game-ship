# TapTap

[CLI](https://developer.taptap.cn/v3/cli/) · [Mini games](https://developer.taptap.cn/minigameapidoc/dev/tutorial/overview/) · [Assets](https://developer.taptap.cn/docs/store/release/publish/material/)

## Identify the app

Use taptap-cli as the command prefix. Install @taptap/cli per official instructions if missing. Check version, auth status and overview --json. Let the user sign in through the official link. Use skills list and skills read <name> for the relevant taptap-identity, taptap-publish-game, taptap-materials, taptap-package-management, taptap-app-edit or taptap-qualification guide. Verify syntax via schema <service> <operation> or --help.

Search with `app +list --dev-id <publisher> --kw "<title>"`. Verify developer/publisher roles and enum values. For a new listing preview app create and reuse the confirmed title, category, roles, package type, payload and idempotency key. Read app analyze-status and package-management get-available-package-types. Pass --dev-id and --app-id thereafter. Check editable drafts and existing versions before creating either. Preview draft creation and reread its fields.

For mini_app check game.js, game.json and project.config.json at root. The first tap.createCanvas is visible. Adapt safe areas, input, lifecycle, audio and storage. Remove WeChat buttons, open data domain and AppID. For declared H5 use upload-h5-package. Preserve the registered package type.

## Native release

1. Preview `upload-mini-app-package <directory-or-zip> --dry-run` inside the working directory. Use --yes for authorized execution. Save miniAppArtifactId, server taskId and local cliTaskId separately. On interruption inspect task +list and +get before +resume. Recover missing taskId from receipts and task details by matching publisher, app, artifact and digest. Check existing versions. Stop if mapping remains uncertain.
2. Preview `package-management +create-mini-app-version --artifact-id <artifact> --task-id <server-task> --version-name <version> --idempotency-key <stable-key> --dry-run`. Replace --dry-run with --yes after verification. Use --qr-output for self-test codes. Confirm package_id via list-mini-app-packages. Verify orientation, device self-test and automated results.
3. Inspect ready candidates and package_slots.main via app list-packages. Map package_id to package.id preserving its type. Copy candidate type, set slot to main and return expected unchanged. Preview and execute app select-package, then read current_bindings. Track upload, version creation, self-test and binding separately. Select the tested build again under 小游戏包体 if required for review.
4. Read basic-info, developer-info, assets-upload, profile-promotion and platform-status via app get-module. Follow image_spec and collection_spec. Preview upload and retain url and full info. Apply app save-changes with each latest current_value as expected and the intended screenshot array op. Read back changes and inspect conflicts. Asset uploads alone leave store fields unchanged.
5. Run app +readiness --with-precheck. Review feedback even if can_submit is true. Keep full titles on landscape art and remove instructions. Recheck after fixes. Inspect qualification get-assessment, get-privacy-progress and get-mini-app-filing-progress. Verify networking, purchases, in-game AI versus development tools, IP, age rating, privacy and TapTap-specific filing.
6. Verify Android and iOS distribution separately. Distinguish 敬请期待, 预约 and 正式上线. Follow the current CLI snapshot, precheck and submission flow. Query app list-versions. Confirm automatic or manual rollout and link any outstanding owner actions.
