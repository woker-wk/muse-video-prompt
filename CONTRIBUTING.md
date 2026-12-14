# 贡献指南

感谢愿意改进 `muse-video-prompt`。欢迎提交：

- 新的镜头模式或类型模板；
- 真实生成结果的失败案例，以及可复现的改稿前后对比；
- 更准确、可检查的提示词约束；
- 文档、翻译和校验脚本改进。

## 提交流程

1. 先开 Issue 说明要解决的问题；小型修正可以直接提 Pull Request。
2. 从 `main` 新建分支，例如 `feat/product-macro-template` 或 `fix/audio-sync-wording`。
3. 修改后运行本地校验与提示词结构检查：

   ```bash
   python scripts/validate_skill.py
   python scripts/prompt_lint.py --self-test
   python scripts/prompt_lint.py path/to/prompt.txt --duration 8 --strict
   ```

4. 在 Pull Request 里写清：
   - 改了什么；
   - 为什么改；
   - 适用场景与已知局限；
   - 如涉及生成效果，附原始提示词、实际现象和修改后提示词。

## 内容规范

- 一个模板只解决一个镜头或一个叙事功能，保持“单镜头一条提示词”。
- 动作必须可见、按时间顺序、有物理后果；不写纯心理活动。
- 一条提示词只给一个主要运镜。
- 声音与画面动作绑定；明确有无对白与配乐；标签文字与对白分开写。
- 连续性锁定必须可检查：人数、身份、服装、产品几何、标签、场景布局、光线、轴线。
- 避免项控制在 3–6 条，写具体失败模式。
- 首尾帧模板必须先确认入口支持首尾帧输入；仅支持首帧时不要使用首尾帧措辞。
- 新增或修改后按 `references/qa-rubric.md` 达到 8/10，且没有严重失败项。
- 示例尽量使用虚构品牌、虚构人物，避免真实商标和真实人物隐私信息。
- 中文文档使用简体中文；提示词示例可以使用英文，或保留原始语言的对白。

## 校准 Skill

- 修改 `SKILL.md` 时，同步检查 `references/templates.md`、`references/iteration.md`、`references/continuity-ledger.md` 和 `references/qa-rubric.md` 是否保持一致。
- 新增文件后，更新 `README.md` 的“文件结构”与 `CHANGELOG.md`；发布新版本时同步更新 `VERSION`。
- 修改校验脚本或 `scripts/prompt_lint.py` 后，运行 `python scripts/validate_skill.py` 并确认 `prompt_lint.py --self-test` 通过。
- 不要把生成出来的大视频或压缩包提交进仓库；视频放外链，压缩包放在 GitHub Releases。
