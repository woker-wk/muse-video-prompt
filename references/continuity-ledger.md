# 跨镜头连续性账本

多镜头、多版本和首尾帧项目都先把“必须保持不变的事实”写进一份账本，再让每个镜头从账本复制关键锚点。账本不是导演阐述，而是唯一事实来源。

## 何时使用

- 2 个以上镜头，需要角色、场景、服装、产品或光线跨镜头一致。
- 首尾帧过渡，需要锁定端点共有的内容与允许变化的区域。
- 同一镜头反复改稿，需要避免上一版锁定的内容在新版丢失。
- 同一产品拍多个角度、多个场景，需要保持包装几何、标签与颜色。

## 账本结构

| 类别 | 要写的内容 | 允许变化 | 复制到镜头的方式 |
| --- | --- | --- | --- |
| 角色 Character | 年龄、发型、脸型、可见识别特征、肤色与体型 | 表情、视线、呼吸、手部动作 | `Keep the same face, short black hair, and ... throughout.` |
| 服装 Wardrobe | 每件衣物、颜色、材质、配饰、磨损细节 | 布料随动作摆动 | `Wearing the same olive trench coat and red canvas tote in every shot.` |
| 关键物件 Props | 数量、形状、材质、标签拼写、位置关系 | 被拿取、移动、打开或使用 | `Exactly three ice cubes, one can, and one yuzu half; no extras.` |
| 场景 Environment | 时间、地点、天气、2–4 个固定参照物及左右方向 | 可进入画面的临时元素 | `Green mailbox left of the wooden door; amber lamp behind the window.` |
| 光线与色彩 Light & palette | 时间、主光方向、轮廓光、色温、主色、对比度、颗粒 | 由动作触发的局部光影变化 | `Night throughout; cold blue street light and warm amber shop light only.` |
| 镜头与轴线 Camera & axis | 画幅、景别、机位高度、主体在画面中的方向、轴线 | 每个镜头允许换景别，但不跳轴 | `Keep the woman screen-right facing left; the window stays screen-left.` |
| 声音 Audio bed | 环境底噪、配乐主题、旁白与对白规则、声像方向 | 当前镜头新增的同步拟音 | `Rain bed throughout; no dialogue; one low cello note enters at the end.` |
| 文字 Text | 只允许出现的标签、字幕或 UI 文字，拼写与位置 | 不变化；关键文字后期叠加 | `Only the label "LUMEN" is visible; static, flat, centered.` |

## 可直接复制的账本模板

```text
Continuity ledger
- Character: <年龄、发型、脸型、识别特征>
- Wardrobe: <衣物、颜色、材质、配饰>
- Props: <数量、几何、标签文字、初始位置>
- Environment: <地点、时间、天气、左右参照物>
- Light & palette: <主光方向、色温、主色、对比度>
- Camera & axis: <画幅、屏幕方向、机位限制>
- Audio bed: <环境声、配乐、对白限制>
- Text: <只允许出现的文字与位置>
- Allowed changes: <这一支片允许发生的变化>
- Forbidden drift: <最常出错的 2–5 个漂移点>
```

## 复制到镜头的规则

1. **每个镜头独立可读。** 不依赖“和上一镜头一样”这种隐含上下文；每个镜头都复制最易漂移的 2–5 个锚点。
2. **具体到可检查。** 用数量、方位、材质、颜色和拼写，不写“保持风格一致”这类空话。
3. **写清允许变化。** 只锁死不该变的；人物呼吸、布料摆动、镜头缓推要明确允许。
4. **方向必须一致。** 如果镜头 1 中窗户在左侧，后续镜头不要无理由翻到右侧；换角度时写清机位如何移动。
5. **光线不随镜头漂移。** 时间、主光方向、色温和对比度要跨镜头复制；只有剧情明确要求变化时才改变。
6. **声音连续但可分层。** 环境底噪和音乐主题可以贯穿；对白、拟音按镜头单独安排。没有配乐就明确写 `no music`。
7. **文字单独成项。** 标签、屏幕文字、字幕都写进 Text；不要把标签拼写混进对白，避免模型把标签念出来。

## 图生视频与首尾帧的锚点

- **图生视频（首帧）**：把参考图当第 0 帧；用 `Preserve [脸、发型、服装、构图、背景、产品几何、光线] exactly.` 锁住画面，再用 `Only [允许运动的区域/物件] moves.` 明确活动范围。
- **首尾帧过渡**：写明起点状态、连续动作轨迹和终点状态；两端共有的角色、物件、文字、背景必须一致，只允许中间过程变化。
- **风格参考图**：不要把参考图当首帧；写 `Use the reference only for [palette/material/style]; generate a new composition.`，否则模型容易逐像素复制构图。

## 示例：雨夜旧书店 · 三镜头

| 类别 | 锁定值 |
| --- | --- |
| 角色 | 二十八九岁女性，黑色齐肩短发，浅色皮肤，红色帆布托特包 |
| 服装 | 橄榄绿长风衣，内搭深灰高领毛衣，黑色短靴 |
| 关键物件 | 一本深绿布面旧书，书页间一片干燥红枫叶；绿色铁皮邮筒 |
| 场景 | 街尾旧书店，木门左侧是绿色邮筒，橱窗内一盏琥珀色台灯；靠窗小桌 |
| 光线 | 夜晚；店外冷蓝雨光，店内琥珀暖光，窗玻璃有雨痕 |
| 镜头与轴线 | 16:9，实拍感，细颗粒；人物由右向左进入，店铺始终位于画面右侧 |
| 声音 | 雨声贯穿，旧木地板轻响；无对白；低沉大提琴单音在最后一镜进入 |
| 文字 | 无屏幕文字，无字幕 |
| 允许变化 | 人物行走、翻书、枫叶落下；伞、雨丝、窗帘的轻微摆动 |

镜头内只复制当前镜头需要的锚点。例如特写镜头不必重复整条街道的布局，但必须重复 `same red maple leaf, same hand, same book, same amber lamp and window light`。

## 漂移排查

| 症状 | 先查账本的哪一项 | 修复方向 |
| --- | --- | --- |
| 人脸或服装变了 | Character / Wardrobe | 补外观锚点，减少动作与人群，改用中近景 |
| 道具数量或形状变了 | Props | 写精确数量与几何，删掉遮挡和重复物件 |
| 背景左右颠倒 | Environment / Camera & axis | 固定屏幕方向与机位高度，减掉大幅运镜 |
| 光线变色或变昼夜 | Light & palette | 锁时间、主光方向和色温，删掉矛盾光源 |
| 角色换了衣服但剧情没换 | Wardrobe | 把服装锚点复制到该镜头的 Continuity 句 |
| 标签文字被念出或变形 | Text / Audio bed | 标签与对白分开写；关键文字后期叠加 |
