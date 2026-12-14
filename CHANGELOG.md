# Changelog

本项目采用 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 的结构，版本号遵循 [Semantic Versioning](https://semver.org/lang/zh-CN/)。

## [0.2.0] - 2026-12-14

### Added

- 新增 `首尾帧过渡`模式：入口支持时只写首尾帧之间的连续轨迹，仅支持首帧时自动降级为终点描述。
- 新增 `references/continuity-ledger.md`：角色、服装、道具、场景、光线、轴线、声音与文字的跨镜头连续性账本。
- 新增 `references/qa-rubric.md`：10 项提示词评分表、严重失败项、修复顺序与 A/B 记录卡。
- 新增 `scripts/prompt_lint.py`：提示词结构质检脚本，支持 JSON、严格模式和内置自检。
- 模板扩充到 10 类：新增首尾帧过渡、美食 / ASMR 微距两个完整成品示例。
- 新增 `VERSION` 文件，开始做版本一致性校验。

### Changed

- `SKILL.md` 增加快速路由、提示词密度档位、素材角色确认、连续性账本复制规则、交付门槛与改稿版本号。
- 产品与屏幕文字模式补充标签/对白分离、字幕安全区与关键文字后期策略。
- `references/iteration.md` 增加 I2V / 首尾帧专项检查、三条新症状与 A/B 记录卡。
- `README.md` 更新 v0.2.0 特性、质检命令、文件结构与校验范围。
- `scripts/validate_skill.py` 扩展为检查必备文件、版本、核心章节、本地引用、Markdown 围栏和 `prompt_lint.py --self-test`。
- `CONTRIBUTING.md` 更新内容规范与提交前校验要求。

## [0.1.0] - 2026-12-14

### Added

- `muse-video-prompt` Skill 首个版本。
- 文生视频、图生视频、多镜头、对白/原生音频、产品广告、POV、教学动画、口播 UGC 的提示词模板。
- 提示词核心骨架、连续性锁定、自检清单与输出格式。
- 生成失败的症状诊断与单变量改稿流程。
- Python 校验脚本、GitHub Actions 工作流、Issue 模板与贡献指南。
