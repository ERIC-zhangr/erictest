---
title: "Lyria 音乐生成提示指南"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/music/music-gen-prompt-guide?hl=zh-cn
---

本指南举例说明了您可以使用 Lyria 创建的音乐和音频音景类型，并介绍了修改提示的特定部分会如何产生不同结果。

## 提示指南概览

如需使用 Lyria，您必须提供提示，说明您希望 Lyria 生成的内容。

Lyria 支持以下内容：

- 多模态提示，包括对图片和文本输入的支持
- 歌曲的人声生成
- 音频生成

## 安全过滤器

Lyria 会在整个 Agent Platform 应用安全过滤器，以帮助确保生成的音频不包含冒犯性内容或违反使用准则。例如，违反[Responsible AI 准则](../responsible-ai.md)的提示会被屏蔽。Lyria 还包括背诵检查和艺术家意图检查。

如果您怀疑存在滥用 Lyria 的行为，或者任何生成的输出包含不当材料或不准确的信息，请使用[举报上的疑似滥用行为表单 Google Cloud](https://support.google.com/code/contact/cloud_platform_report?hl=zh-cn)。

## 编写提示的基础知识

好的提示应具有描述性且清晰明了。虽然关键字列表可以生成不错的歌曲，但若要精准控制模型，请使用以下结构化框架来创建提示：

```text only
[Genre & style] + [Mood] + [Instrumentation] + [Tempo & rhythm] + [Vocal style & language] + [Lyrics]
```

- **流派和风格**： 定义主要音乐类别（例如 `"cinematic orchestral fantasy"`、`"electronic dance"`、`"classical"`、`"jazz"`、`"ambient"`）和风格特征（例如 `"8-bit"`、`"cinematic"`、`"lo-fi"`）。
- **曲调和情感**： 描述音乐应唤起的感觉（例如 `"energetic"`、`"melancholy"`、`"peaceful"`、`"tense and suspenseful"`）。
- **乐器**： 列出您想要听到的主要乐器（例如 `"piano"`、`"synthesizer"`、`"acoustic guitar"`、`"string orchestra"`、`"electronic drums"`）。
- **节奏和节拍**： 设置速度（例如 `"fast tempo"`、`"slow ballad"`、`"120 BPM"`）和节奏特征（例如 `"driving beat"`、`"syncopated rhythm"`、`"gentle waltz"`）。
- **声音风格和语言**： 指定性别、音域（例如 `"smooth baritone"`、`"breathy soprano"`）、唱法（例如 `"rapping"`）和语言。
- **歌词**： 您可以提供一个主题供 Lyria 生成歌词（例如 `"song about a cross-cultural connection"`），也可以在引号内提供确切的歌词，让模型根据这些歌词来演唱。
- （可选）**编曲/结构**： 描述音乐的进展或层次（例如 `"starts with a solo piano, then strings enter"`、`"crescendo into a powerful chorus"`）。在提示中指定 `"instrumental"` 可完全排除人声。
- （可选）**音景/氛围**： 背景声音或整体声音
  环境（例如 `"rain falling"`、`"city nightlife"`、`"spacious reverb"`、`"underwater feel"`）。
- （可选）**制作质量**： 期望的音频保真度或录制风格（例如 `"high-quality production"`、`"clean mix"`、`"vintage recording"`、`"raw demo feel"`）。

## 提示和生成的输出示例

本部分介绍了提示，以及详细程度如何影响音乐。

### 英语和法语融合二重唱

此示例演示了如何在提示中使用多个元素。在此示例中，它结合了经典 Bossa Nova 和现代 R&B
风格，使用了详细的乐器、节奏描述和人声二重唱。

| 提示 | 生成的输出 |
| --- | --- |
| 一首浪漫的融合歌曲，将经典 Bossa Nova 和现代 R&B 融为一体。曲调亲和、温馨且深情。以柔和的尼龙弦吉他、温暖的电钢琴和弦以及清脆、悠闲的现代嘻哈鼓点为特色。节奏缓慢而富有摇曳感。人声表现为二重唱：一位音色丝滑的男性歌手用英语演唱；一位声音柔和且带有呼吸感的女性歌手用法语演唱。歌词是一首关于不可动摇的跨文化联结的优美情歌。 | *说明：一段 2 分 50 秒的歌曲片段，结合了经典 Bossa Nova 和现代 R&B 风格，由浪漫的男女二重唱用英语和法语演唱，伴以温暖的钢琴和弦和悠闲的嘻哈节拍。* |

## 管理人声和歌词

借助 Lyria 3 模型，您可以执行以下操作：

- **使用自己的歌词**： 在希望模型演唱的歌词行前面输入 `"Lyrics:"`。
- **添加和声**： 如果您希望和声歌手与主唱相呼应，请在提示中说明您希望和声出现的位置。
- **让模型撰写歌词**： 如需让模型为您撰写歌词，请在提示中清楚地说明主题（例如要求创作 `"a love song"` 或 `"new happy birthday song"`）。

| 提示 | 生成的输出 |
| --- | --- |
| 一首舒缓、忧郁的爵士民谣，以钢琴和低音贝斯为主伴奏。人声应由女歌手演唱，音域为带呼吸感的深情女高音。演唱风格起初应富有自信，并随着曲目推进逐渐变得更加平静和轻柔。歌词主题为在纽约遇见一生挚爱。 |  |

## 控制声音

详细定义您想要的人声风格，以获得您想要的表演：

- **歌手特征和音域**： 明确您需要男歌手还是女歌手，并指定其音域。例如，您可以要求 `"commanding baritone vocals"` 或 `"clear and high soprano range"`。
- **声音质感（音色）**： 描述声音的质感，您可以要求 `"gravelly,"` `"soulful,"` 或 `"breathy."` 的人声。
- **演唱风格**： 描述您想要的演唱风格，例如 `"fast-paced"` 或 `"laid-back"` 的节拍。您还可以尝试叠加不同的演唱风格，或让人声动态变化，例如 `"calmer and quieter as the track progresses."`
- **语言**： 您可以指定演唱所使用的语言。该模型支持八种语言的多人声生成：英语、德语、西班牙语、法语、印地语、日语、韩语和葡萄牙语。

| 提示 | 生成的输出 |
| --- | --- |
| 一首节奏欢快、充满活力的日本流行歌曲，明亮的合成器音色与电吉他交织，伴随着律动感极强的贝斯线。由音色通透、表现力出众的男高音用日语演绎。演唱风格应节奏明快且旋律优美，具有悦耳且经过高度打磨的质感。 |  |

## 高级创意工作流

以下部分展示了高级工作流，演示了如何使用结构化提示技术来指导生成的音频的准确构成和演变。

### 工作流 1：时间戳提示

时间戳提示非常适合用于为歌曲结构中的分段指定特定动作，从而创建动态流派转换或为视频内容配乐。

#### 时间轴序列提示（Pro 模型）

您可以使用 `[mm:ss]` 指示符设置分段的格式，从而设计多场景音乐结构。

| 提示 | 生成的输出 |
| --- | --- |
| `[00:00]` 开场即以气势磅礴的福音合唱团唱响充满力量的激昂和声，主题是“学会温柔对待自己”。 `[00:15]` 沉重的现代嘻哈鼓点和深沉的 808 贝斯线切入，与合唱团的能量感相辅相成。 `[00:30]` 一位男主唱开始自信地说唱一段关于克服人生挑战的主歌，大合唱团在背景中错落有致地为歌词伴奏点睛。 `[01:10]` 过渡到宏大、胜利的副歌，礼赞成功与胜利。福音合唱团放声歌唱，在强劲的嘻哈节拍和胜利的铜管乐声中，叠加丰富而深情的和声。 `[01:50]` 节奏骤然收敛，只留下一架 Hammond B3 管风琴在轻吟。说唱者在合唱团温暖柔和的哼鸣衬托下，静静倾诉着与自我和解的感性桥段。 `[02:10]` 嘻哈律动再度全开，庞大的合唱团以最饱满的情绪唱响最后的激昂副歌，并在 `[03:00]` 最终定格在一个余音缭绕、悠长深远的合唱和弦上。 |  |

### 工作流 2：多模态生成

Lyria 模型允许您上传最多 10 张参考图片或 PDF 文件，为生成的曲目建立情感基调和视觉叙事基调。

| 提示 | 生成的输出 |
| --- | --- |
| 一首深情的现代宝莱坞英文歌曲。歌词和曲调应与所附图片中的故事相符。 |  |

## 否定提示

否定提示有助于指定要从音乐中排除的元素。描述您希望模型避免生成的内容。

- API 参数为 `negative_prompt`。
- 列出要排除的元素，例如 `negative_prompt: "vocals, excessive cymbal crashes, distorted guitar"`。

| 提示场景 | 生成的输出 |
| --- | --- |
| 提示：“柔和且现代的低保真嘻哈节拍，适合学习使用，以低沉的鼓点和充满复古颗粒感的爵士钢琴采样为特色。纯音乐。” （不含否定提示） | *说明：嘻哈纯音乐通常平静舒缓，但可能包含 一些意想不到的响亮动态或复杂的演奏，可能会 分散学习时的注意力。* |
| 提示：“柔和且现代的低保真嘻哈节拍，适合学习使用，以低沉的鼓点和充满复古颗粒感的爵士钢琴采样为特色。纯音乐。” 否定提示："complex melodies, loud dynamics, sudden changes, drums, vocals" | *说明：生成的嘻哈纯音乐始终平静舒缓且 简单。曲调更加平稳， 适合作为背景音乐，帮助集中注意力。* |

## 有关编写提示的更多技巧

以下技巧可帮助您为 Lyria 撰写有效的提示：

- **具有描述性且具体**： 使用形容词和副词来描绘清晰的声音画面。描述越详细，Lyria 就越能更好地理解您的意图。
- **引用流派、曲调和风格**： 清楚说明音乐类别、您想要唤起的感觉以及任何风格特征。
- **指定主要乐器和节奏**： 列出重要乐器，并描述您想要的速度和节奏感。
- **迭代和实验**： 如果第一个结果不理想，请通过添加、移除或更改关键字来修改提示。如需了解
  一般策略，请参阅[提示](../prompts/introduction-prompt-design.md)简介。

## 详细结构

您可以提供详细的提示来描述歌曲的结构，以便在多个部分中引导音乐。

以下是可用于生成详细音乐结构的参数：

- **时间戳**：以 `[mm:ss - mm:ss]` 格式提供时间戳，以指定片段中的
  事件。
- **歌曲调号**：描述歌曲片段的调号。例如，**A 大调** 。
- **节拍率**：描述所需的每分钟节拍数。例如，**150 BPM** 。
- **强度**：描述歌曲片段的强度。例如，**强度：1/10（非常低）** 。

以下是一个包含详细结构的提示示例，用于创建多部分歌曲：

```text only
Create a 60-second instrumental track at 80 BPM. The feeling is nostalgic,
introspective, and atmospheric - a warm, comforting melancholy with a soft,
minor-key feel. The sound should be centered around a warm, slightly overdriven
Fender Rhodes and soft, ethereal synth pads. The rhythm is a minimalist,
laid-back drum beat with a relaxed, human feel. Weave subtle atmospheric
textures, like soft static or room tone, through the entire track for texture.

[0:00 - 0:12] Intro: Begin atmospherically with just the Fender Rhodes
playing soft, hazy chords. Drench it in warm reverb and introduce a light
atmospheric texture. The mood is like a memory coming into focus. Intensity:
1/10 (Very Low)

[0:12 - 0:24] Verse 1: The laid-back drum beat enters with a simple kick and
snare. A soft, ethereal synth pad swells in the background. A clean, subtle
sub-bass joins, adding depth. The Rhodes melody becomes slightly more defined,
following a simple, melancholic progression. Intensity: 3/10 (Low)

[0:24 - 0:36] Build: The groove deepens as a gentle, syncopated hi-hat is added.
A simple, memorable lead melody appears, played on a warm, rounded synth. This
section should feel like the gentle peak of the track's focus, with a chord
progression that builds a sense of hopeful tension. Intensity: 5/10 (Medium)

[0:36 - 0:48] Chorus: Gracefully pull back the intensity. The synth lead melody
fades out, returning focus to the core Rhodes groove and the drums. This gives
the track space to breathe, resolving the tension from the build. Intensity:
4/10 (Medium-Low)

[0:48 - 1:00] Outro: The drums and bass drop out completely. The track fades out
leaving only the Rhodes playing spacious chords, the lingering synth pad, and
the persistent atmospheric texture. Intensity: 2/10 (Very Low)
```
