# muse-video-prompt

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Muse Video](https://img.shields.io/badge/Muse%20Video-Prompt%20Skill-111827)
![Version](https://img.shields.io/badge/version-0.2.0-blue)

一个用于 **Muse Video** 的视频生成提示词 Skill。它把一句创意、脚本、产品 Brief、参考图、首尾帧或分镜表，转换成可直接粘贴到 Muse 的生成提示词；覆盖文生视频、图生视频、首尾帧过渡、原生音频、多镜头连续叙事、连续性账本、提示词质检与失败改稿。

适用于任何能读取 `SKILL.md` 的 Agent 宿主。

## 特性

- **单镜头导演**：一条提示词只导演一个连续镜头；超过单次时长、换场景或换说话人会自动拆成多镜头。
- **首尾帧过渡**：入口支持首尾帧时，只写中间连续轨迹，锁住两端画面与身份；仅支持首帧时自动降级为“终点描述”。
- **连续性账本**：角色、服装、道具、场景、光线、轴线、声音与文字统一入账，每个镜头独立复制关键锚点。
- **提示词质检**：10 项评分表 + 严重失败项 + `prompt_lint.py` 结构检查，交付前先过质量门槛。
- **可拍的动作节拍**：把“难过、高级、电影感”翻译成可见动作、光源、材质和结果。
- **原生音频设计**：对白、环境声、同步拟音和配乐逐项写清，明确有无配乐。
- **失败改稿**：按症状定位原因，一次只改一个主要变量，并保留版本与 A/B 记录卡。
- **开箱即用的模板**：10 类镜头骨架与完整成品示例，包含首尾帧过渡和美食 / ASMR 微距。

## 安装

把整个 `muse-video-prompt/` 文件夹放进你的 Agent 可读取的 `skills/` 目录。具体目录名以宿主工具为准。

也可以使用 Git：

```bash
git clone https://github.com/woker-wk/muse-video-prompt.git
```

或者从 GitHub Releases 下载 `muse-video-prompt.zip`，解压到 skills 目录。

## 快速使用

在对话里直接描述需求：

- “用 muse-video-prompt，帮我写一条 8 秒的雨夜书店开场提示词，16:9。”
- “按 muse-video-prompt 把这张产品图改成图生视频提示词，只让冷凝水和雾气动。”
- “这是首帧和尾帧，按 muse-video-prompt 写一条中间过渡提示词，8 秒，无对白。”
- “这是 Muse 生成失败的结果：人物脸变了、镜头也太晃。按 muse-video-prompt 改一版。”
- “用 muse-video-prompt 把这个 30 秒脚本拆成 4 个镜头，并给连续性账本。”
- “用 muse-video-prompt 检查这条提示词，按质检表打分并指出最该先改的一个变量。”

默认输出：一个可直接粘贴的代码块提示词、最多两条设定/假设；改稿时附 2–4 条改动说明。

## 示例

**输入**

> 用 muse-video-prompt，写一条 8 秒、16:9 的第一人称海岸木栈道提示词，清晨，无对白，无配乐。

**输出提示词**

```text
First-person point of view walking slowly along a narrow seaside boardwalk at dawn. The wooden planks are wet underfoot; the sea is calm on the left, a row of closed pale-blue kiosks on the right. The walker's hand enters the lower frame and brushes the top of a damp metal railing, then drops out of view. A small fishing boat crosses in the distance while gulls lift from the water; morning mist drifts across the horizon. Camera: natural handheld walking gait with a gentle, unhurried rhythm, eyes forward and slightly toward the sea. Light and color: soft pink-grey dawn light, muted teal water, warm highlights on wet wood. Audio: slow footsteps on wet planks, soft waves against the pilings, distant gull calls, quiet breeze; no music, no voice. Continuity: the boardwalk stays on the right and the sea on the left for the entire shot. Avoid: seeing the walker's face, third-person view, sudden camera turns, changing weather, text, watermarks.
```

**设定/假设**

- 默认 8 秒、单镜头；若单次生成长度不足，拆成两段连续镜头。
- 画面以第一人称视角呈现，不出现主角正脸。

## 提示词质检

SKILL 自带 10 项评分表（`references/qa-rubric.md`）和结构检查脚本，交付前先过质量门槛。

```bash
python scripts/prompt_lint.py path/to/prompt.txt --duration 8
python scripts/prompt_lint.py path/to/prompt.txt --duration 8 --strict
python scripts/prompt_lint.py --self-test
```

`prompt_lint.py` 会检查未替换占位符、多个/冲突运镜、声音与连续性提示、配乐/对白矛盾、避免项数量、时长与信息密度等。它是启发式检查，最终结合 `references/qa-rubric.md` 人工打分；通过线为 **8/10** 且没有严重失败项。

## 文件结构

```text
muse-video-prompt/
├─ SKILL.md                     # 主技能：工作流、提示词骨架、自检与输出格式
├─ README.md
├─ LICENSE
├─ CONTRIBUTING.md
├─ CHANGELOG.md
├─ VERSION                      # 当前版本号
├─ references/
│  ├─ templates.md              # 10 类镜头骨架 + 成品示例
│  ├─ iteration.md              # 症状诊断与单变量改稿法
│  ├─ continuity-ledger.md      # 跨镜头连续性账本
│  └─ qa-rubric.md              # 10 项提示词质检表与 A/B 记录卡
├─ scripts/
│  ├─ validate_skill.py         # 本地/CI 校验脚本
│  └─ prompt_lint.py            # 提示词结构质检脚本
└─ .github/
   ├─ workflows/validate.yml    # GitHub Actions 校验
   └─ ISSUE_TEMPLATE/prompt_feedback.yml
```

## 本地校验

需要 Python 3.9+：

```bash
python scripts/validate_skill.py
python scripts/prompt_lint.py --self-test
```

校验项包括：`SKILL.md` frontmatter、name/description 长度与格式、必备文件、`VERSION` 与 `CHANGELOG.md` 一致性、核心章节与本地引用文件、Markdown 代码围栏是否闭合，以及 `prompt_lint.py` 内置自检。

## 设计基线

能力基线参考 Muse Video 的公开预览信息（文本/首帧输入、原生音频、详细提示词、动作与主体时序一致性）。具体时长、画幅、入口与限制以 Muse 当前产品界面为准。

参考：

- [Introducing Muse Image and Muse Video](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/)
- [Awesome Muse Video Prompts & Skills](https://github.com/imagineVid/Awesome-muse-video-prompts-and-skills)

## 贡献

欢迎提交新的镜头模式、失败案例和改稿前后对比。提交前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 并运行本地校验。

## License

[MIT](LICENSE)
