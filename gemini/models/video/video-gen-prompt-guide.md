---
title: "视频生成提示指南"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide?hl=zh-cn
---

Gemini Omni Flash 和 Veo 支持通过文本提示词进行无限自定义。本指南介绍了如何修改提示以产生不同的结果和效果。

如需详细了解最佳实践，请参阅 [Gemini Enterprise Agent Platform 上的 Veo 的最佳实践](best-practice.md)。

## 安全过滤器

Gemini Omni Flash 和 Veo 在 Agent Platform 中应用了安全过滤器，有助于确保生成的视频和上传的照片不包含冒犯性内容。例如，违反[Responsible AI 准则](../responsible-ai.md)的提示会被屏蔽。

如果您怀疑有人滥用 Gemini Omni Flash 或 Veo，或者任何生成的输出包含不当内容或不准确信息，请使用[举报 Google Cloud上的疑似滥用行为表单](https://support.google.com/code/contact/cloud_platform_report?hl=zh-cn)。

## 提示的构成

使用 Gemini Omni Flash 或 Veo 生成视频时，使用正确的关键字和提示结构有助于模型生成您想要的内容。将想法分解为关键组成部分，是引导 Gemini Omni Flash 或 Veo 生成理想结果的最有效方式。

以下部分介绍了如何在提示中使用关键元素和关键字，以引导 Gemini Omni Flash 或 Veo 生成视频。

您不一定需要在每个提示中使用所有元素，但了解每个元素的作用有助于您在 Gemini Omni Flash 或 Veo 提示中有效应用这些元素。

## 主题

主体是生成的视频动作所围绕的“谁”或“什么”。具体化有助于避免生成宽泛的输出。

以下是您可以使用的示例主题：

- **人员**：

  - **通用描述词**：男人、女人、老人
  - **具体职业**：“经验丰富的侦探”“快乐的面包师”“未来主义宇航员”
  - **历史人物**
  - **神话生物**：“调皮的仙子”“坚忍的骑士”

- **动物或生物**：

  - **特定品种的动物**：“一只爱玩的金毛幼犬”“一只威武的白头海雕”“一只矫健的黑豹”
  - **奇幻生物**：“一条长着彩虹色鳞片的迷你龙”“一棵智慧、古老且会说话的树”

- **物体**：

  - **日常物品**：“一台复古打字机”“一杯热气腾腾的咖啡”“一本磨损的皮革装订书”
  - **交通工具**：“一辆 20 世纪 60 年代的经典肌肉车”“一艘未来主义风格的气垫船”“一艘饱经风霜的海盗船”
  - **抽象形状**：“发光的球体”“晶体结构”

您可以在同一视频中组合人物、动物、物体或任何组合（例如，“一群不同的朋友围着篝火欢笑，而一只好奇的狐狸在阴影中观看”“一个繁忙的市场场景，有小贩和购物者”）。

**示例**：以下视频和提示展示了包含多个主体的复杂细节：

```
"A hyper-realistic, cinematic portrait of a wise, androgynous shaman of
indeterminate age. Their weathered skin is etched with intricate, bioluminescent
circuit-like tattoos that pulse with a soft, cyan light. They are draped in
ceremonial robes woven from dark moss and shimmering, metallic fiber-optic
threads. In one hand, they hold a gnarled wooden staff entwined with glowing
energy conduits and topped with a floating, crystalline artifact. Perched on
their shoulder is a small, mechanical owl with holographic wings and camera-lens
eyes that blink with a soft, red light. Their expression is serene and ancient,
eyes holding a deep, knowing look"
```

## 操作

动作描述的是视频中的“动词”或正在发生的事情。动作能让主体栩栩如生，描述动作、互动和细微表情。

以下是一些可使用的动作示例：

- **基本动作**：行走、跑步、跳跃、飞行、游泳、跳舞、旋转、跌落、静止站立、坐下
- **互动**：交谈、大笑、争吵、拥抱、打斗、玩游戏、烹饪、建造、写作、阅读、观察
- **情感表达**：微笑、皱眉、惊讶、专注、沉思、兴奋、哭泣
- **细微动作**：微风吹拂头发、树叶沙沙作响、微微点头、手指不耐烦地敲击、眼睛缓缓眨动
- **转变或过程**：花朵快速绽放、冰块融化、城市天际线随时间推移而变化（不过，对于发生时间较长的事件，请注意片段长度）

**示例**：以下视频和提示展示了如何通过对动作和情绪变化进行排序来导演故事：

```
"A gloved hand carefully slices open the spine of an ancient, leather-bound book
with a scalpel. The hand then delicately extracts a tiny, metallic data chip
hidden within the binding. The character's eyes, previously focused and calm,
widen in a flash of alarm as a floorboard creaks off-screen. They quickly palm
the chip, their head snapping up to scan the dimly lit room, their body tense
and listening for any other sound"
```

## 场景或环境

场景或环境描述的是视频的“地点”和“时间”。也就是说，环境要能衬托主体，并营造视频的基调和氛围。

以下是一些可使用的场景或背景示例：

- **地点（室内）**：壁炉里火光闪烁的舒适客厅、一尘不染的未来主义实验室、杂乱的艺术家工作室、宏伟的宴会厅、尘土飞扬的阁楼
- **地点（室外）**：阳光普照的热带海滩、雾气缭绕的古老森林、繁华的未来主义城市夜景、黎明时分宁静的山峰、荒凉的外星球
- **时间**：黄金时段、正午阳光、暮色、深夜、黎明前
- **天气**：晴朗的蓝天、阴沉沉的天空、毛毛细雨、雷电交加的暴风雨、温柔的飘雪、缭绕的雾气
- **历史或奇幻时期**：中世纪城堡庭院、咆哮的 20 年代爵士乐俱乐部、赛博朋克小巷、魔法森林空地
- **氛围细节**：阳光中漂浮的尘埃、闪烁的热浪、潮湿路面上的倒影、随风飘散的树叶

**示例**：以下视频演示了如何构建沉浸式世界：

```
"The scene is a rain-slicked, crumbling street in a forgotten city, shrouded in
perpetual twilight. Giant, bioluminescent mushrooms have sprouted from the
cracked asphalt, casting an eerie, pulsating green and purple glow onto the
decaying facades of skeletal skyscrapers. A gentle, constant rain creates
shimmering reflections in the puddles below, and the only sounds are the soft
patter of rain and a low, otherworldly hum from the glowing fungi"
```

## 摄像头角度

相机角度定义了镜头的视角，直接影响观众对主体的感知。

**重要提示**：部分高级相机角度不受官方支持。结果和可靠性可能会因整体提示和具体应用场景而异。

以下是一些可使用的镜头角度示例：

- **平视镜头**：提供中立、常见的视角，就像从人的高度观看一样。例如，“平视镜头，一位女士正在品茶。”
- **低角度镜头**：将相机置于主体下方，向上仰视，使主体显得强大或威严。例如，“超级英雄着陆的低角度跟踪镜头”。
- **俯拍**：将相机置于主体上方，向下拍摄，这可以使主体看起来渺小、脆弱，或成为更大图案的一部分。例如，“俯拍一个在人群中迷路的孩子”。
- **鸟瞰图或俯视图**：直接从上方拍摄的镜头，提供类似地图的场景视角。例如，“鸟瞰视角下的繁华城市十字路口。”
- **虫眼视角**：从地面垂直向上拍摄的极低角度镜头，强调高度和宏伟感。例如，“从虫眼视角仰望高耸入云的摩天大楼。”
- **荷兰角或倾斜角**：相机向一侧倾斜，形成倾斜的地平线，通常用于传达不安、迷失方向或动感。例如，“一个角色在走廊里奔跑的荷兰角镜头”。
- **特写**：紧凑地对拍摄对象进行拍摄，通常聚焦于面部，以强调情绪或特定细节。例如，“角色坚定眼神的特写。”
- **大特写**：隔离拍摄对象的极小细节，例如眼睛或水滴。例如，“一滴水落在叶子上的特写镜头”。
- **中景**：展示主体大约腰部以上的部分，兼顾细节与环境背景。通常用于对话。例如，“两人交谈的中景镜头”。
- **全景镜头或远景镜头**：显示从头到脚的整个主体，并显示部分周围环境。例如，“舞者表演的全景镜头”。
- **广角镜头或场景设定镜头**：显示主体所处的广阔环境，通常用于在序列开头设定位置和背景。例如，“雪景中孤零零的小屋的广角镜头”。
- **过肩镜头**：从一个人的身后拍摄，越过其肩膀看向另一个人或物体，常用于对话场景。例如，“紧张谈判期间的过肩镜头”。
- **视角镜头**：从角色的直接视觉视角展示场景，让观众仿佛通过角色的眼睛看到画面。例如，“某人乘坐过山车的主视角镜头”。

**示例**：以下视频和提示展示了鸟瞰视角：

```
"A bird's-eye view of a vast, intricate maze made of high green hedges. A lone
figure in a red coat is visible, moving through the labyrinthine paths below"
```

**示例**：以下视频和提示展示了特写镜头角度：

```
"An extreme close-up of a single, glistening drop of rain as it lands on the
petal of a vibrant red rose, causing the petal to tremble slightly"
```

## 摄像头移动

镜头的移动有助于为画面注入动感，营造更具电影感的体验。

以下是一些可使用的镜头移动示例：

- **静态镜头（或固定镜头）**：相机保持完全静止，没有任何移动。例如，“宁静风景的静态镜头”。
- **平移（左/右）**：摄像头从固定位置水平向左或向右旋转。例如，“黄昏时分，镜头缓慢向左摇摄城市天际线”。
- **倾斜（向上/向下）**：摄像头从固定位置垂直向上或向下旋转。例如，“镜头从角色震惊的面部向下倾斜，聚焦于他们手中揭示真相的信件。”
- **推拉（推近/拉远）**：相机实际靠近或远离拍摄对象。例如，“镜头从角色身上拉远，以强调其孤立感”。
- **横摇（左/右）**：摄像机在水平方向（侧向）向左或向右移动，通常与拍摄主体或场景平行。例如，“向右平移，跟随一个角色沿着繁忙的人行道行走”。
- **升降（上/下）**：相机在保持水平视角的同时，在垂直方向上向上或向下移动。例如，“向上升降镜头，展现一棵古老参天大树的全貌。”
- **缩放（放大/缩小）**：相机镜头会改变焦距，以放大或缩小拍摄对象。这与推轨镜头不同，因为相机本身不会移动。例如，“缓慢放大桌子上的神秘物品”。
- **摇臂镜头**：摄像机安装在摇臂上，垂直（上下）移动或以大弧度移动，通常用于戏剧性的揭示或高角度视角。例如，“升降镜头，展现广阔的中世纪战场。”
- **航拍或无人机拍摄**：从高空拍摄的镜头，通常使用飞机或无人机，通常涉及平稳的飞行运动。“无人机航拍热带岛链的广角镜头。”
- **手持或抖动镜头**：摄影师手持摄影机，导致画面不太稳定，通常会有抖动，可以传达真实感、即时感或不安感。例如，“在混乱的市场追逐场景中，手持相机拍摄的镜头”。
- **甩镜头**：一种极快的摇摄，会使画面模糊，通常用作转场或传达快速移动或迷失方向的感觉。例如，“从一个争吵的角色快速摇摄到另一个角色”。
- **弧形镜头**：相机沿圆形或半圆形路径围绕主体移动。例如，“一对情侣在雨中拥抱的环绕镜头”。

**示例**：以下视频和提示展示了放大镜头移动：

```
"A slow, dramatic zoom in on a mysterious, ancient compass lying on a dusty map.
The camera starts wide, showing the map and a flickering candle, then smoothly
zooms in until the intricate, glowing symbols on the compass face fill the
entire frame"
```

**示例**：以下视频和提示展示了无人机航拍镜头：

```
"Sweeping aerial drone shot flying over a tropical island chain"
```

## 镜头和光学效果

镜头和光学效果会改变相机“看”世界的方式。使用镜头和光学效果有助于增添专业质感和风格魅力。

**重要提示**：部分高级相机镜头未获得官方支持。结果和可靠性可能会因整体提示和具体应用场景而异。

以下是您可以使用的镜头和光学效果示例：

- **广角镜头**：可拍摄比标准镜头更宽广的视野范围。
  它能夸大透视效果，使前景元素看起来更大，营造出宏大的空间感，或在近距离拍摄时产生变形效果。
  例如，“使用广角镜头拍摄宏伟的大教堂内部，突出其高耸的拱门。”
- **长焦镜头**：缩小视野范围并压缩透视，使远处的拍摄主体看起来更近，并且通常通过营造浅景深来突出拍摄主体。例如，“长焦镜头拍摄的画面，一只远处的鹰在山脉背景下飞翔。”
- **浅景深**：一种光学效果，其中只有图像的狭窄平面清晰对焦，而前景或背景模糊。这种模糊效果的美学质量称为“焦外成像”。例如，“一个男人的肖像，景深较浅，面部清晰，背景是柔和模糊的公园，带有美丽的焦外成像效果。”
- **大景深**：使图片的大部分或全部区域（从前景到背景）都保持清晰对焦。例如，“风景场景，景深较深，从前景中的野花到远处的山脉，细节清晰可见。”
- **镜头光晕**：当明亮的光源直接照射到相机镜头时，会在图像中产生条纹、星芒或光圈效果。通常用于营造戏剧性或电影效果。例如，“太阳落到地平线以下，一对情侣的剪影背后出现电影般的镜头光晕”。
- **移焦**：在单个连续镜头中，将镜头焦点从一个主体或深度平面转移到另一个主体或深度平面的技术。例如，“焦点从前景中角色若有所思的面部切换到其身后墙上的一张重要照片”。
- **鱼眼镜头效果**：一种超广角镜头，可产生极端的桶形失真，从而形成圆形或强烈凸起的宽全景图片。例如，“从车内拍摄的鱼眼镜头视角，捕捉到驾驶员以及整个弧形仪表板和挡风玻璃。”
- **眩晕效果（滑动变焦）**：一种相机效果，通过将相机推向或拉离拍摄对象，同时向相反方向缩放镜头来实现。这会使主体在画面中的大小大致保持不变，但背景透视会发生巨大变化，通常会传达出迷失方向或不安的感觉。例如，“一个角色站在悬崖边缘，背景迅速后退，呈现眩晕效果（推拉变焦）。

**示例**：以下视频和提示展示了浅景深光学效果：

```
A cinematic close-up portrait of a woman sitting in a café at night, with a very
shallow depth of field. Her face is in sharp focus, while the city lights
outside the window behind her are transformed into soft, beautiful bokeh circles
```

**示例**：以下视频和提示展示了焦点切换镜头效果：

```
"A medium shot of a detective's hand in the foreground, holding a single, spent
bullet casing. The camera then performs a slow rack focus, shifting from the
casing to reveal the anxious face of a witness in the background, now in sharp
focus"
```

## 视觉风格与美学

视觉风格和美学描述了视频的整体艺术氛围，是打造独特风格的最重要元素之一。

这一大类可以细分为四个关键组成部分：

- 照明
- 语气或情绪
- 艺术风格
- 氛围

### 照明

光效会改变相机拍摄主体和周围区域的方式。使用灯光效果有助于营造特定的风格。

以下是一些可使用的灯光效果示例：

- **自然光**：“柔和的晨光透过窗户洒进来”“阴天的日光”“月光”
- **人造光**：“壁炉的温暖光芒”“摇曳的烛光”“刺眼的办公室荧光灯”“闪烁的霓虹灯”
- **电影级光效**：“人像上的伦勃朗光效”“具有深邃阴影和鲜明高光的黑色电影风格”“高调光效，营造明亮欢快的场景”“低调光效，营造黑暗神秘的氛围”
- **特定效果**：“体积光，营造可见光束”“背光，营造剪影效果”“黄金时段光芒”“戏剧性侧光”

### 语气或情绪

色调和氛围效果描述了视频的氛围质量或整体感觉。

以下是一些可使用的色调或氛围效果示例：

- **快乐/愉悦**：明快、充满活力、欢快、振奋人心、奇思妙想。
- **悲伤/忧郁**：阴郁、柔和的色彩、缓慢的节奏、凄美、伤感。
- **悬疑/紧张**：黑暗、阴森、快速剪辑（如果暗示剪辑）、不安感、惊险刺激。
- **宁静/安详**：平静、安宁、柔和、温和、冥想。
- **史诗/宏大**：气势磅礴、雄伟壮观、戏剧性、令人敬畏。
- **未来主义/科幻**：时尚、金属、霓虹、科技、反乌托邦、乌托邦。
- **复古/怀旧**：棕褐色调、粗粒胶片、特定时代美学（例如“20 世纪 50 年代美国风情”“20 世纪 80 年代蒸汽波”）。
- **浪漫**：柔焦、暖色调、亲密。
- **恐怖**：黑暗、令人不安、怪异、血腥（但请注意内容过滤器）。

### 艺术风格

您可以描述一种艺术风格，让视频在生成过程中从中汲取灵感。

以下是一些可使用的艺术风格效果示例：

- **逼真**：“超逼真渲染”“使用 8K 摄像头拍摄”
- **电影效果**：“电影效果”“35 毫米胶片拍摄”“变形宽银幕”
- **动画风格**：“日本动漫风格”“经典迪士尼动画风格”“皮克斯风格 3D 动画”“黏土动画风格”“定格动画”“卡通渲染动画”
- **艺术流派/艺术家**：“梵高风格”“超现实主义绘画”“印象派”“装饰艺术设计”“包豪斯美学”
- **具体风格**：“粗犷的图像小说插图”“栩栩如生的水彩画”“炭笔素描动画”“蓝图示意图风格”。

**示例**：以下视频和提示展示了日本动漫动画风格：

```
"A dynamic scene in a vibrant Japanese anime style. A magical girl with silver
hair and glowing blue eyes walks in a forest. The style features sharp lines,
bright, saturated colors, and expressive"
```

**示例**：以下视频和提示展示了复古艺术风格：

```
"A vintage 1920s street scene, sepia toned, film grain, with characters in
period attire"
```

### 氛围

氛围描述了视频发生地点或环境的特征。

以下是一些可使用的氛围效果示例：

- **Color palettes**：“单色黑白”“充满活力且饱和的热带色彩”“柔和的大地色调”“冷蓝色和银色未来主义配色方案”“温暖的秋季橙色和棕色”
- **大气效果**：“浓雾在荒野上翻滚”“沙漠中风沙飞扬”“雪花轻柔飘落，铺成一层软绵绵的雪毯”“沥青路面上方热气蒸腾”“空气中闪烁着神奇的发光粒子”“半透明物体上的次表面散射”
- **质感**：“粗糙的石墙”“光滑、抛光的镀铬表面”“柔软、天鹅绒般的面料”“蜘蛛网上附着的露珠”

## 时间元素

时间元素会影响视频中的时间流，您可以使用这些元素来突出显示变化，即使在短视频片段中也是如此。

以下是您可以使用的时态元素示例：

- **节奏**：“慢动作”“快节奏动作”“延时摄影”
- **演变（短片段中的细微变化）**：“花蕾慢慢绽放”“蜡烛微微燃尽”“黎明破晓，天空逐渐变亮”
- **节奏**：“脉动的光线”“有节奏的运动”

**示例**：以下视频和提示展示了演变时间效果：

```
"A close-up of a single red rose bud, its petals tightly closed. The camera
remains static as the flower slowly and gracefully unfurls over the course of
the shot, revealing its vibrant inner layers. The evolution is subtle, showing a
clear but gradual change"
```

**示例**：以下视频和提示展示了延时摄影时间效果：

```
"A time-lapse of a bustling city skyline as day transitions to night. The camera
is static. Watch as the sun sets, casting long shadows, and the city lights
begin to twinkle on, with streaks of car headlights moving along the streets
below"
```

## 音频

音频提示有助于根据声音引导视频的视觉效果。音频方向可以有力地塑造视频的动作、节奏和氛围。

明确指定您是否需要音频。我们建议您在提示中使用单独的句子来描述音频。以下是您可以使用的常见音频元素示例：

- **音效**：场景中出现的独特声音。
  例如，“手机铃声”“背景中的水花声”“轻柔的室内声音、衣柜门吱吱作响的声音和时钟滴答声”。
- **环境噪音**：让地点感觉真实的一般背景噪音。例如，“城市交通和远处警笛的声音”“海浪拍打海岸的声音”“办公室里安静的嗡嗡声”。
- **对话**：角色或朗读者的口头表达。例如，“戴红帽子的男人说：兔子在哪里？”，“a voiceover with a polished British accent speaks in a serious, urgent tone”（一个带有优雅英式口音的旁白以严肃、急迫的语气说话）、“two people discuss a movie”（两个人讨论一部电影）。

**示例**：以下视频和提示展示了如何使用对话：

```
"A medium shot in a dimly lit interrogation room. The seasoned detective says:
Your story has holes. The nervous informant, sweating under a single bare bulb,
replies: I'm telling you everything I know. The only other sounds are the slow,
rhythmic ticking of a wall clock and the faint sound of rain against the window"
```

## 电影术语

您可以使用电影术语来指定剪辑风格和特定技巧。例如，“匹配剪辑”“跳跃剪辑”“建立镜头序列”“蒙太奇”“分体屈光度效果”。

**示例**：以下视频和提示展示了如何使用跳切技巧：

```
"A person sitting in the same position but wearing different outfits, with sharp
jump cuts between each outfit change. The background should stay static and the
person should reappear instantly in the new outfit, creating a fast-paced,
rhythmic jump cut effect. The lighting and framing should remain consistent to
emphasize the sudden changes"
```

## 否定提示

反向提示是一种工具，可帮助您指定不希望在视频中生成的元素。使用反向提示时，您需要描述模型在生成视频时不应包含的元素。

我们建议您执行以下操作：

- **不建议**：使用指令语言或“没有”或“不”等字词。例如，请避免使用“没有墙”或“不要显示墙”之类的提示。
- **推荐：**描述您不想看到的内容。例如，“墙、框架”，这意味着您不希望视频中出现墙或框架。

| **提示** | **生成的输出** |
| --- | --- |
| 生成一段简短的风格化动画，展示一棵巨大的孤立橡树，树叶在强风中剧烈摇曳。树木应具有略微夸张、奇幻的形态，树枝灵动飘逸。树叶应呈现各种秋天的色彩，在风中旋转飞舞。动画应配有柔和、富有氛围感的配乐，并采用温暖、诱人的色调。 | ![灵树，上面有文字。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/video/images/tree_with_no_negative.gif?hl=zh-cn) |
| 生成一段简短的风格化动画，展示一棵巨大的孤立橡树，树叶在强风中剧烈摇曳。树木应呈现略微夸张、奇幻的形态，枝条灵动飘逸。 树叶应呈现各种秋天的色彩，在风中旋转飞舞。动画应配有柔和、富有氛围感的配乐，并采用温馨、吸引人的色调。 使用反向提示 - 城市背景、人造结构、黑暗、暴风雨或威胁性氛围。 | ![没有否定词的树。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/video/images/tree_with_negative.gif?hl=zh-cn) |

## 后续步骤

- [生成视频的最佳实践](best-practice.md)
- [根据文本提示生成视频](generate-videos-from-text.md)
- [根据图片生成视频](generate-videos-from-an-image.md)
- [使用视频的第一帧和最后一帧生成视频](generate-videos-from-first-and-last-frames.md)
- [延长视频](extend-videos.md)
- [编辑视频](edit-videos.md)
- [了解适用于 Veo on Gemini Enterprise Agent Platform 的 Responsible AI 及使用指南](responsible-ai-and-usage-guidelines.md)
