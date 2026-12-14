# Muse Video 提示词诊断与迭代

改稿时遵循三条：

1. **看结果改，不靠猜。** 只针对实际出现的问题下药。
2. **一次只改一个主要变量。** 动作、运镜、主体数量、声音、风格分开测；否则无法判断哪项改动有效。
3. **先减法，后加法。** 大多数失败来自信息过载；先删动作、删运镜、删风格词，再补约束。

## 症状 → 原因 → 改法

| 观察到的症状 | 更可能的原因 | 定向修改 | 可直接补进提示词的句子 |
| --- | --- | --- | --- |
| 核心动作没有发生 | 动作太抽象、放在长段落中间、被其他动作竞争 | 只留一个主要动作，提前到第一句，写出可见结果 | `Her right hand lifts the cup to her lips; she takes one sip and sets it down.` |
| 人物脸或衣服漂移 | 动作太多、主体太小、缺少外观锚点 | 锁定 2–3 个外观特征，用中近景，简化背景动作 | `Keep the same face, short black hair, and olive trench coat throughout.` |
| 人数不对、多出或消失 | 没有精确计数、人物运动互相遮挡 | 开头和连续性段都写精确数量，删掉人群与遮挡动作 | `Exactly five ducklings, the same five from start to finish; never add, remove, or duplicate one.` |
| 画面几乎不动 | 只有氛围形容词，没有动作动词或运镜 | 加一个动作和一个明确方向的小幅运镜 | `She turns her head to the window; the camera pushes in slowly.` |
| 镜头乱晃/眩晕 | 同时写了多个运镜或冲突角度 | 只留一个主要运镜，其余交给主体运动 | `Camera: locked-off tripod shot, no camera movement.` |
| 画面太乱、信息过载 | 主体多、动作多、场景细节多 | 一主体、一动作、一运镜、2–4 个空间参照 | `Only one person and one moving object appear in the shot.` |
| 风格跑偏 | 风格词堆叠、前后指令矛盾 | 媒介与质感前置，删掉无关风格词，锁定色彩与材质 | `Shot as live-action 35mm film with fine grain and muted teal and amber tones.` |
| 看起来像廉价素材库 | 风格描述太宽泛 | 加入具体年代、地域、服装、光源和材质，不用 `cinematic/4K` 独占风格位 | `A worn 1990s seaside diner: chipped mint-blue laminate counter, fluorescent tubes, salt-stained windows.` |
| 音画不同步 | 节拍太密、动作与声音分开写 | 把每个声音和触发动作写进同一句，删掉次要节拍 | `A soft clink sounds exactly as the mug touches the wooden table.` |
| 对白缺失/口型不匹配 | 台词过长、说话人未露嘴、多人同时说话 | 缩短到一句，中近景，写清“看着镜头/某人说话”，一条只给一个人 | `Medium close-up on her face, mouth clearly visible. She says "..." and then pauses.` |
| 文字错乱 | 字符太多、倾斜、被遮挡或运动 | 只留 1–2 个短词，正对镜头、平面、静止；关键文字改后期 | `The label reads "LUMEN" in large, flat, centered letters and stays still.` |
| 物理不自然 | 动作太快、接触与重量未写、物体太小 | 慢动作、简化碰撞、写出接触点和重量反馈 | `In gentle slow motion, the ball lands on the taut fabric; the fabric dips under its weight, then rebounds.` |
| 出现多余剪切 | 默认按叙事理解成多镜头 | 明确单镜头与禁止剪切，前提是时长足够 | `One continuous shot with no cuts for the entire 8 seconds.` |
| 结尾仓促/没有落点 | 没写最终画面 | 单独补一句结束状态或定格 | `End on a steady close-up of the closed book with her hand resting on it.` |
| 画面太满、主体被裁掉 | 构图和运镜不明确 | 写清主体位置、景别和构图点，运镜幅度减小 | `Medium-wide shot, the woman centered on the right third, the empty road on the left.` |
| 音乐缺失或多余 | 声音指令不清或互相矛盾 | 明确写出 `no music` 或具体音乐进入点 | `No music. A single low cello note enters at the 6-second mark.` |
| 镜头中途变白天/变天气 | 时间与光线状态未锁定 | 在连续性段锁时间、主光和色温 | `Night throughout; cold blue street light and warm amber shop light only.` |
| 图生视频把原图重画了 | 重新描述整张图，或没有限定可动区域 | 删除重复描述，只写运动与变化；锁构图和背景 | `Preserve the face, composition, and background layout exactly. Only the curtain and steam move.` |
| 首尾帧之间瞬移/跳变 | 缺少中间轨迹，或端点画面被改写 | 写出起点 → 连续动作/接触点 → 终点的路径，锁两端共有锚点 | `The hand lifts the cover continuously; the page turns once and settles before the leaf lands.` |
| 标签被当成台词念出 | 标签与对白没有分开写 | 标签用 `the label reads "..."`，对白只放进 `Audio:`，并写明无旁白 | `The label reads "LUMEN"; no voiceover and no dialogue.` |

## I2V / 首尾帧专项检查

1. **参考图角色**：是首帧、尾帧、角色参考、产品参考还是风格参考？角色混用会导致重画或构图漂移。
2. **保持区**：脸、发型、服装、产品几何、标签、背景布局与光线，哪些必须逐像素保持？
3. **允许变化区**：只列出会动的物件或区域，用 `Only ... moves`；不要把镜头大运动写进活动区。
4. **动作轨迹**：首尾帧之间是否有连续的接触点、方向和速度变化？如果中间会凭空出现物件，改成分步入画或删掉。
5. **端点对齐**：最后状态是否能从动作自然到达？必要时在尾帧描述里写清位置关系和光照。
6. **画幅与稳定**：需要极慢运镜还是锁定机位？优先减少运镜，先保证主体和构图稳定。

## 单变量测试顺序

画面问题优先按这个顺序排查，每次只动一个：

1. **动作**：是否只有一个主要动作，是否具体，是否在开头就出现？
2. **运镜**：是否只有一个，是否和动作冲突？
3. **主体与数量**：是否写死数量、外观、位置？
4. **时长**：这个动作在 5–10 秒内是否做得完？
5. **声音**：每个声音是否绑定一个触发动作？对白是否太长？
6. **风格**：媒介、材质、色彩、光线是否具体且互不矛盾？

## 改写示例

### 例 1：动作没执行

原句：

```text
她在雨夜街头感到很难过，回忆起过去，然后决定重新开始。
```

问题：全是抽象情绪和心理活动，没有可拍动作。

改为：

```text
She stops under a streetlamp, opens her red canvas bag, takes out a folded photograph, looks at it for one beat, then tears it in half and drops the pieces into a wet gutter. She turns and walks out of frame. One continuous shot, no cuts.
```

### 例 2：人物漂移

原句：

```text
A woman dances in a crowded market, the camera orbits around her, she spins and changes into a red dress.
```

问题：动作多、运镜大、服装中途变化、背景复杂，都会抢主体。

改为：

```text
A woman with a short black bob, wearing a rust-red linen dress, stands in a quiet empty market street at dawn. She lifts both arms slowly and turns once in place; her dress hem swings with the turn. Camera: a locked-off medium shot. Keep her face, hair, dress color, and the empty market layout unchanged. No extra people.
```

### 例 3：声音太满

原句：

```text
Audio: rain, loud music, traffic, birds, footsteps, and she says a long story about her life.
```

问题：声音层次太多，对白长得无法在 8 秒内完成。

改为：

```text
She looks toward the window and says "雨停了，我们走吧。" in a quiet voice. Audio: steady rain on the glass, one chair leg scraping the floor as she stands, no music.
```

### 例 4：多镜头不拆分

原句：

```text
一个男人走进咖啡馆，点单，坐下，打开电脑，工作到深夜，然后离开。
```

问题：横跨多个时间点和空间，一条提示词无法承载清楚。

改为：拆成 3 个 5–8 秒镜头——进店点单 / 坐下打开电脑 / 深夜合上电脑离开。每个镜头保持同一套人物、咖啡馆布局、光线与声音设定。

## 返工输出格式

````markdown
修改后的提示词（v2）
```text
<完整、可直接粘贴的提示词>
```

改动说明
- 只改了：<一个主要变量>
- 原因：<对应症状与质检最低项>
- 预期：<画面/声音上应看到的变化>
- 保持固定：<未改的时长、画幅、运镜或声音设定>
````

## A/B 记录卡

```text
版本：v1 → v2
只改的变量：<动作 / 运镜 / 主体数量 / 声音 / 风格 / 约束>
保持不变：<时长、画幅、模型、种子或入口设置>
改动前：<实际现象与质检分 X/10>
改动后：<实际现象与质检分 Y/10>
结论：<保留 / 回退 / 再测一次>
```

更完整的评分标准与严重失败项见 `references/qa-rubric.md`；跨镜头锚点见 `references/continuity-ledger.md`。
