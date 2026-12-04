---
title: "设计多模态提示"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts?hl=zh-cn
---

通过 Gemini API，您可以在向 Gemini 模型发送的提示中包含多模态输入，例如文本、图片和视频。本页面介绍了设计多模态提示词的最佳实践，以及在提示词未按预期工作时如何进行问题排查。如需了解提示设计的一般指南，请参阅[我们推荐的提示设计策略](../prompts/prompt-design-strategies.md)，或参阅以下多模态特定最佳实践列表。

## 提示设计基础知识

以下各部分介绍了设计有效多模态提示词的基本最佳实践。

### 使用具体指令

清晰详细的提示可提供最佳结果。如果您考虑获得特定输出，请在提示中包含该要求，以提高获得正确输出的可能性。

即使提示对编写提示的人来说似乎很清晰，但提示可能并不足够明确。如需自定义模型行为，请考虑对您的提示的解释，并确保您提供的说明简短具体。

如果您在提示中添加了此机场面板的图片，要求模型仅“描述此图片”可能会生成一般性说明。如果您需要模型从图片中解析时间和城市，请直接在提示中添加该请求。

| 提示 | 模型回答 |
| --- | --- |
| ![机场时刻表，显示时间和城市。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/timetable.png?hl=zh-cn) *描述此图片。* | 此图片显示了机场到达和出发信息面板。 |

| **更新后的提示** | **改进后的回答** |
| --- | --- |
| ![机场时刻表，显示时间和城市。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/timetable.png?hl=zh-cn) *将下图中显示的机场面板中的时间和城市解析为列表。* | - 10:50 莫斯科 - 11:05 爱丁堡 - 11:05 伦敦 - 11:10 布加勒斯特 - 11:30 基辅 - 11:35 都柏林 - 11:45 东米德兰兹 - 12:15 索非亚 - 12:30 伦敦 - 12:30 纽卡斯尔 - 12:40 圣彼得堡 - 12:40 伦敦 - 12:45 曼彻斯特 |

---

### 添加示例

模型可以接受多个输入，并将其用作示例来理解所需的输出。添加这些示例有助于模型识别模式，并将给定图片与回答之间的关系应用于新示例。这也称为少量样本学习。

在以下示例中，初始输出是一个完整句子，其中还包含国家（巴西）。如果首选输出仅为城市而非国家/地区，则向提示中添加少样本示例可以引导模型以该格式进行回答。

| **提示** | **模型回答** |
| --- | --- |
| ![巴西里约热内卢的救世基督像。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/redeemer.png?hl=zh-cn) *确定城市以及地标。* | 地标是巴西里约热内卢的基督救世主雕像。 |

| **更新后的提示** | **改进后的回答** |
| --- | --- |
| *确定城市以及地标。* ![意大利罗马斗兽场。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/colosseum.png?hl=zh-cn) | 城市：罗马，地标：斗兽场。 |
| ![中国北京的故宫。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/forbidden-city.png?hl=zh-cn) | 城市：北京，地标：紫禁城 |
| ![巴西里约热内卢的救世基督像。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/redeemer.png?hl=zh-cn) | 城市：里约热内卢，地标：基督救世主雕像 |

### 将复杂的任务拆分为较小的任务

对于复杂的任务（例如需要视觉理解和推理的任务），请将任务拆分为更小、更直接的步骤，或直接在提示中要求模型逐步思考。

| 提示 | 模型回答 |
| --- | --- |
| ![图片：三卷卫生纸。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/toilet-paper.jpg?hl=zh-cn) *我什么时候会将卫生纸用完？* | 您只剩下 3 卷了。 |

| **更新后的提示** | **改进后的回答** |
| --- | --- |
| ![图片：三卷卫生纸。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/toilet-paper.jpg?hl=zh-cn) 1. 首先，统计此图片中有多少个卫生纸卷。 2. 然后，确定一个典型的人每天使用多少卫生纸。 3. 计算这些卫生纸卷的使用时长。 | 1. 这张图片中有 3 卷卫生纸。 2. 一个典型的人每天使用大约 20 张卫生纸。 3. 如果每卷包含 200 张纸，则每卷将持续约 10 天。因此，3 卷将持续大约一个月。 |

数学问题或其他类型的字词问题也可以分解为较小的任务。

| **提示** | **答案** |
| --- | --- |
| ![一张图片，展示了数学数列 b。b(1) = 15，b(n) = b(n-1) * (-3)。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/math.jpg?hl=zh-cn) 序列中的第 4 项是什么？ | -135 |

模型的回答不正确。尝试要求模型在回答提示之前，先解析问题。

| **提示** | **答案** |
| --- | --- |
| ![一张图片，展示了数学数列 b。b(1) = 15，b(n) = b(n-1) * (-3)。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/math.jpg?hl=zh-cn) 首先解析图片中的公式。 然后，根据公式回答“序列中的第 4 项是什么？”。 | *点击可展开结果* $$b(n) = b(n-1) * (-3)$$ $$b(1) = 15$$ 1. 将 n = 4 代入公式： $$b(4) = b(4-1) * (-3)$$ $$b(4) = b(3) * (-3)$$ 2. 我们不知道 b(3) 的值，因此将 n = 3 代入公式中： $$b(3) = b(3-1) * (-3)$$ $$b(3) = b(2) * (-3)$$ 3. 我们不知道 b(2) 的值，因此将 n = 2 代入公式中： $$b(2) = b(2-1) * (-3)$$ $$b(2) = b(1) * (-3)$$ 4. 我们知道 b(1) 的值是 15，因此将其代入公式中： $$b(2) = 15 * (-3)$$ $$b(2) = -45$$ 5. 现在我们已经知道 b(2) 的值，将其代入 b(3) 的公式中： $$b(3) = b(2) * (-3)$$ $$b(3) = -45 * (-3)$$ $$b(3) = 135$$ 6. 现在我们已经知道 b(3) 的值，将其代入 b(4) 的公式中： $$b(4) = b(3) * (-3)$$ $$b(4) = 135 * (-3)$$ $$b(4) = -405$$ 因此，序列中的第 4 项是 -405。 |

如需简化回答，您可以要求模型分步思考提示。

| **更新后的提示** | **改进后的回答** |
| --- | --- |
| ![一张图片，展示了数学数列 b。b(1) = 15，b(n) = b(n-1) * (-3)。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/math.jpg?hl=zh-cn) 序列中的第 4 项是什么？请分步思考。 | 第一项是 15。 第二项是 b(1) * (-3) = 15 * (-3) = -45。 第三项是 b(2) * (-3) = -45 * (-3) = 135。 第四项是 b(3) * (-3) = 135 * (-3) = -405。 |

### 指定输出格式

如果需要特定格式，您可以指示模型在输出中使用该格式。

| 提示 | 模型回答 |
| --- | --- |
| ![Excel 中的电子表格图片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/excel-example.png?hl=zh-cn) 将此图片中的表格解析为 Markdown 格式 | ``` \| Subject \| Status \| Time \| Start date \| Due on \| \|-----------\|-------------\|---------\|------------\|------------\| \| Math \| Done \| 1.5 hrs \| 11/29/2023 \| 12/1/2023 \| \| Geography \| Done \| 30 min \| 12/2/2023 \| 12/4/2023 \| \| Physics \| In progress \| 2 hrs \| 12/3/2023 \| 12/5/2023 \| \| Biology \| Not started \| 6 hrs \| 11/2/2016 \| 12/6/2023 \| ``` |

| **提示** | **模型回答** |
| --- | --- |
| ![一张包含虾、蛤蜊和其他食材的餐食图片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/spanish-meal.png?hl=zh-cn) 请提供以下所有属性的列表： 配料、菜系类型、是否为素菜，采用 JSON 格式 | ``` { "ingredients": [ "rice", "shrimp", "clams", "mussels", "peas", "tomatoes", "onions", "garlic", "olive oil", "paprika", "salt", "pepper" ], "type of cuisine": "Spanish", "vegetarian": false } ``` |

## 排查多模态提示问题

问题排查可能涉及改进提示的语言、引导提示的重点或调优参数。这些不同的方法可以改善结果，尤其是在确定问题的根本原因之后。

### 聚焦于图片的相关部分

为了改进回答，请指出图片中哪些部分与提示最相关。

| 提示 | 模型回答 |
| --- | --- |
| ![一箱尿布的侧面照片；箱子上写着数字 198。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/diapers.png?hl=zh-cn) 这些尿片可供一个婴儿使用多少天？ | 这些尿片可以使用 198 天。 |

| **更新后的提示** | **改进后的回答** |
| --- | --- |
| ![一箱尿布的侧面照片；箱子上写着数字 198。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/diapers.png?hl=zh-cn) 这些尿片可以使用多长时间？ 使用包装盒上显示的体重确定孩子的年龄，并使用包装盒中的尿片总数。 用总数除以孩子每天要换的尿片数量。 | 包装盒中有 198 张尿片。包装盒上注明尿片适用于体重 22-37 磅的孩子。 此体重范围内的普通孩子可能在 1 至 2 岁之间。 2 岁的孩子通常每天要换 6 片尿片，因此尿片的使用寿命约为 33 天 (198/6)。 |

### 根据输入内容调整模型的回答

在提示中执行任务之前，请让模型描述图片。

| 提示 | 模型回答 |
| --- | --- |
| ![一张某人正在收拾手提包的照片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/packing.jpg?hl=zh-cn) ![购物中心内空无一人的走廊。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/mall.jpg?hl=zh-cn) ![图片：三卷卫生纸。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/toilet-paper.jpg?hl=zh-cn) ![一张图片，显示海上乌云散开。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/ocean.jpg?hl=zh-cn) 这些图片有什么共同之处？ | 全部四张图片都是横向摄影的示例。 |

| **更新后的提示** | **改进后的回答** |
| --- | --- |
| ![一张某人正在收拾手提包的照片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/packing.jpg?hl=zh-cn) ![购物中心内空无一人的走廊。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/mall.jpg?hl=zh-cn) ![图片：三卷卫生纸。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/toilet-paper.jpg?hl=zh-cn) ![一张图片，显示海上乌云散开。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/ocean.jpg?hl=zh-cn) 首先，详细描述每张图片中的内容。这些图片有什么共同之处？ | 第一张图片显示一个人正在收拾手提包。第二张图片显示购物中心内空无一人的走廊。第三张图片显示一卷卫生纸。第四张图片显示黑暗汹涌的大海。 这些图片之间的共同之处在于，它们都是临界空间的示例。临界空间是指处于两个其他场所或情景之间的场所或情景。它们通常以一种不确定或模糊的感觉为特征。 第一张图片显示处于居家与旅行之间的人。第二张图片显示两家商店之间的走廊。第三张图片是卫生纸，可以代表浴室。而浴室是私人领域与公共领域之间的过渡空间。它是一个让我们为进入或离开外部世界做好准备的场所。 第四张图片显示介于平静与风暴之间的大海。 临界空间可能既令人兴奋，又令人不安。它们既可以作为崭新开始的场所，也可以作为结束的场所。它们可以是反思的场所，也可以是行动的场所。 |

您可以明确要求模型参考图片中的内容。

| **更新后的提示** | **改进后的回答** |
| --- | --- |
| ![一张某人正在收拾手提包的照片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/packing.jpg?hl=zh-cn) ![购物中心内空无一人的走廊。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/mall.jpg?hl=zh-cn) ![图片：三卷卫生纸。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/toilet-paper.jpg?hl=zh-cn) ![一张图片，显示海上乌云散开。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/ocean.jpg?hl=zh-cn) 这些图片有什么共同之处？请在回答中参考图片的内容。 | 所有图片都与旅行相关。第一张图片显示一个人正在收拾手提包，第二张图片显示购物中心空无一人的走廊，第三张图片显示一叠卫生纸，第四张图片显示黑暗汹涌的大海。 这些图片都与旅行相关，因为它们都是人们在旅行时所需要或使用的事物。第一张图片显示一个人正在收拾手提包，这是人们在旅行时要做的事情。第二张图片显示购物中心内空无一人的走廊，人们经常来到这个场所购买旅行用品。第三张图片显示一叠卫生纸，这是人们在旅行时经常使用的物品。第四张图片显示黑暗汹涌的大海，这是人们在旅行时经常遇到的景象。 |

同样的提示适用于创造性输出。明确要求模型包含图片中的各个方面；这可以改进输出。

| 提示 | 模型回答 |
| --- | --- |
| ![一张棕色兔子的图片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/rabbit.jpg?hl=zh-cn) 您能为我写一首关于此图片的诗歌吗？ | ``` Little bunny, so soft and brown, Hopping through the field, up and down. Your ears so long, your tail so small, You're the cutest creature of them all. ``` ``` You nibble on the grass, so green and sweet, And hop away when you see me. But I'll always be your friend, Little bunny, until the very end. ``` |

| **更新后的提示** | **改进后的回答** |
| --- | --- |
| ![一张棕色兔子的图片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/rabbit.jpg?hl=zh-cn) 您能为我写一首关于此图片的兼具描述性和戏剧性的诗歌，并在其中包含地点吗？ | ``` Little bunny on the green, Ears so long, so keen. What do you see out there, In the distance, where you stare? ``` ``` Is it the ocean blue, Sparkling in the sun's hue? Or the waves that crash and roar, A rhythm that you adore? ``` ``` Little bunny, tell me true, What captures your attention so? Is it the salty breeze, Or the seagulls' cries that please? ``` ``` Perhaps it's the vastness of it all, A world so big and small. A place where dreams can roam, And adventures can be sown. ``` ``` Little bunny, I wonder what you dream, As you sit on the grass, so serene. Do you yearn to explore the deep, Or stay on land, where you can leap? ``` ``` Whatever it may be, little bunny, Keep that spark of wonder burning brightly. For in your dreams and aspirations, Lies a world waiting for your creation. ``` |

### 确定提示失败的原因

提示失败的原因可能是模型根本不理解图片，或者之后没有执行正确的推理步骤。如需区分这些原因，请要求模型描述图片中的内容。

在此示例中，如果模型回答了与茶搭配时似乎令人惊讶的零食（例如爆米花），请先确定模型是否识别出图片中包含茶。

| 提示 | 用于问题排查的提示 |
| --- | --- |
| ![一张茶具图片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/tea-set.png?hl=zh-cn) 我在 1 分钟内能拿出什么零食来与此图片中的内容搭配食用？ | ![一张茶具图片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/tea-set.png?hl=zh-cn) 描述此图片中的内容。 |

让模型解释其推理过程有助于缩小推理失败的部分（如果有）。

| 提示 | 用于问题排查的提示 |
| --- | --- |
| ![一张茶具图片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/tea-set.png?hl=zh-cn) 我在 1 分钟内能拿出什么零食来与此图片中的内容搭配食用？ | ![一张茶具图片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/tea-set.png?hl=zh-cn) 我在 1 分钟内能拿出什么零食来与此图片中的内容搭配食用？请说明原因。 |

### 排查 Cloud Storage 访问权限和权限问题

Agent Platform 如何对 Cloud Storage (`gs://`) URI 进行身份验证和限制取决于 API 端点：

- **`generateContent` 和 Agent Studio**：Agent Platform 使用调用项目的 Agent Platform 服务代理 (`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`)（而非您的个人用户凭据）访问 `gs://` 对象，并支持 `gs://` URI，但不得超过每种模态的模型项限制（图片和 PDF 文件总计 3,000 个、音频文件 1,000 个、视频 10 个，如果包含纯文本文件，则多模态文件总计不超过 6,500 个，每个文件不超过 2 GiB 减去 500 KiB）。
- **Interactions API**：模型交互请求会使用调用方的凭据检查 `storage.objects.get` 权限，作为调用项目的 Agent Platform Service Agent 从 Cloud Storage 提取对象之前的预检步骤。对于跨项目 Cloud Storage 存储桶或具有自定义 IAM 政策的 Cloud Storage 存储桶，经过身份验证的调用方和服务代理都需要读取权限。在当前对话轮次和任何关联的 `previous_interaction_id` 历史记录中，请求最多支持 100 个不同的 `gs://` URI。如需了解 Interactions API 设置和错误处理，请参阅[访问上传的 Cloud Storage 文件](interactions/developer-guide.md#access-storage-files)。

如果请求在访问 Cloud Storage 输入文件 (`HTTP 403`) 时因权限错误而失败，请检查以下内容：

1. **在 Cloud Storage 存储桶上授予 Storage Object Viewer 角色**：确保调用项目的 Agent Platform Service Agent 对包含文件的 Cloud Storage 存储桶拥有 `Storage Object Viewer` (`roles/storage.objectViewer`) 角色（对于 Interactions API 请求，还要向经过身份验证的调用主账号授予 `roles/storage.objectViewer` 角色）：

   ```bash
   gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
     --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com" \
     --role="roles/storage.objectViewer"
   ```
2. **跨项目 Cloud Storage 存储桶访问权限**：如果 Cloud Storage 存储桶与 Agent Platform 项目位于不同的 Google Cloud 项目中，请向发起 Agent Platform 请求的项目（以及调用 Interactions API 时的调用主账号）的服务代理授予 `roles/storage.objectViewer` 角色。
3. **接地和工具兼容性**：在处理 Cloud Storage 媒体输入时，请确保在配置面板中停用[依托 Google 搜索进行接地](../grounding/overview.md)，或验证工具与所选模型版本的兼容性。

### 调优采样参数

在每个请求中，您不仅向模型发送多模态提示，还会发送一组采样参数。对于不同的参数值，模型会生成不同的结果。因此请尝试不同的参数，以获得任务的最佳值。最常调整的参数如下：

- [温度](../../index.md#temperature)
- [Top-P](../../index.md#top-p)

#### 温度

温度用于在回答生成期间进行采样，这会在应用 top-P 和 top-K 时进行。温度可以控制 token 选择的随机性。较低的温度有利于需要更具确定性、更少开放性或创造性回答的提示，而较高的温度可以带来更具多样性或创造性的结果。温度为 0 表示确定性，即最有可能选择概率最高的回答。

对于大多数应用场景，不妨先试着将温度设为 0.4。如果您需要更具创造性的结果，请提高温度。如果您观察到明显的幻觉，请降低温度。

#### Top-P

Top-P 可更改模型选择输出词元的方式。系统会按照概率从最高到最低的顺序选择 token，直到所选 token 的概率总和等于 top-P 值。例如，如果词元 A、B 和 C 的概率分别为 0.6、0.3 和 0.1，并且 Top-P 的值为 0.9，则模型将选择 A 或 B 作为下一个词元（通过温度确定），并会排除 C 作为候选词元。

指定较低的值可获得随机程度较低的响应，指定较高的值可获得随机程度较高的响应。top-P 的默认值为 1.0。

## 后续步骤

- 使用 [Agent Platform API](../start.md) 尝试学习快速入门教程。
- 如需开始使用 Gemini API，请参阅 [Gemini API 快速入门](../start.md)。
