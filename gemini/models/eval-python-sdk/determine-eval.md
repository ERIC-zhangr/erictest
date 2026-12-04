---
title: "定义评估指标"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval?hl=zh-cn
---

评估生成模型或应用的第一步是确定评估目标并定义评估指标。本页面简要介绍了针对您的使用场景定义评估指标的相关概念。

## 概览

生成式 AI 模型可用于创建应用来执行各种任务，例如总结新闻报道、回复客户咨询或协助编写代码。借助 Gemini Enterprise Agent Platform 中的 Gen AI Evaluation Service，您可以使用可解释的指标来评估任何模型。

例如，您可能正在开发一个用于总结文章的应用。为了评估您的应用在该特定任务中的表现，您需要考虑您要衡量的标准以及您将用于评分的指标：

- **标准**：您要评估的单个或多个维度，例如 `conciseness`、`relevance`、`correctness` 或 `appropriate choice of words`。
- **指标**：根据标准衡量模型输出的单项得分。

Gen AI Evaluation Service 提供两种主要类型的指标：

- [**基于模型的指标**](../../index.md#model-based-metrics)：基于模型的指标会根据评判模型评估候选模型。在大多数应用场景中，评判模型都是 Gemini，但您也可以使用 [MetricX](https://github.com/google-research/metricx) 或 [COMET](https://huggingface.co/Unbabel/wmt22-comet-da) 等模型来处理翻译应用场景。

  您可以测量基于模型的[成对指标或逐点指标](../../index.md#pointwise-pairwise)：

  - **逐点指标**：让评判模型根据评估标准评估候选模型的输出。例如，得分可以介于 0 到 5 之间，其中 0 表示回答不符合标准，而 5 表示回答完全符合标准。
  - **成对指标**：让判断模型比较两个模型的回答，并选择更好的一个。在将候选模型与基准模型进行比较时，通常会使用这种方法。 只有在将 Gemini 用作评判模型时，才支持成对指标。

- [**基于计算的指标**](../../index.md#computation-based-metrics)：这些指标是使用数学公式计算得出的，用于将模型的输出与标准答案或参考值进行比较。常用的基于计算的指标包括 ROUGE 和 BLEU。

您可以单独使用基于计算的指标，也可以将其与基于模型的指标结合使用。请参考下表，确定何时使用基于模型的指标或基于计算的指标：

|  | 评估方法 | 数据 | 费用和速度 |
| --- | --- | --- | --- |
| [基于模型的指标](../../index.md#model-based-metrics) | 使用评判模型根据描述性评估标准评估性能 | 标准答案为可选项 | 费用略高，速度较慢 |
| [基于计算的指标](../../index.md#computation-based-metrics) | 使用数学公式评估性能 | 标准答案通常为必选项 | 费用低且速度快 |

如需开始入门，请参阅[准备数据集](../evaluation-dataset.md)和[运行评估](../run-evaluation.md)。

## 定义基于模型的指标

基于模型的评估涉及使用机器学习模型作为评判模型来评估候选模型的输出。

专有的 Google 评判模型（例如 Gemini）由人工标注者进行校准，以确保其质量。这些模型有人管理并且开箱即用。基于模型的评估流程因您提供的评估指标而异。

基于模型的评估遵循以下流程：

1. **数据准备**：您以输入提示的形式提供评估数据。候选模型接收提示并生成相应回答。
2. **评估**：评估指标和生成的回答会发送到评判模型。评判模型会单独评估每条回答，并提供基于行的评估结果。
3. **汇总和说明**：Gen AI Evaluation Service 会将这些单项评估结果汇总为总分。输出内容还包含每项判定的[思维链](https://developers.google.com/machine-learning/glossary?hl=zh-cn#chain-of-thought-prompting)说明，概述了选择背后的理由。

Gen AI Evaluation Service 提供了以下选项，以便您使用 Vertex AI SDK 设置基于模型的指标：

| 选项 | 说明 | 支持的设备 |
| --- | --- | --- |
| 使用现有示例 | 使用预构建的指标提示模板开始操作。 | 常见应用场景，节省时间 |
| 使用模板化界面定义指标 | 获得定义指标方面的指导性帮助。我们的模板化界面提供了结构和建议。 | 通过支持进行自定义 |
| 从头开始定义指标 | 完全控制指标定义。 | 非常适合高度特定的应用场景。需要更多的技术知识和时间投入。 |

例如，您可能希望开发一个生成式 AI 应用，该应用可返回流畅且有趣的回答。对于此应用，您可以使用模板化界面定义两项评估标准：

- **流畅性**：句子流畅，避免了尴尬的措辞和不间断的长句。想法和句子逻辑地联系在一起，在需要的地方有效地使用过渡。
- **娱乐性**：文本简短、有趣，包含表情符号、感叹号和问号，用于快速、自然地进行交流和娱乐。

要将这两项标准转换为指标，您需要一个总体得分，范围为 -1 到 1，称为 `custom_text_quality`。您可以按如下方式定义指标：

```python
# Define a pointwise metric with two criteria: Fluency and Entertaining.
custom_text_quality = PointwiseMetric(
    metric="custom_text_quality",
    metric_prompt_template=PointwiseMetricPromptTemplate(
        criteria={
            "fluency": (
                "Sentences flow smoothly and are easy to read, avoiding awkward"
                " phrasing or run-on sentences. Ideas and sentences connect"
                " logically, using transitions effectively where needed."
            ),
            "entertaining": (
                "Short, amusing text that incorporates emojis, exclamations and"
                " questions to convey quick and spontaneous communication and"
                " diversion."
            ),
        },
        rating_rubric={
            "1": "The response performs well on both criteria.",
            "0": "The response is somewhat aligned with both criteria",
            "-1": "The response falls short on both criteria",
        },
    ),
)
```

如需查看指标提示模板的完整列表，请参阅[用于评估的指标提示模板](../metrics-templates.md)。

### 评估翻译模型

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“正式发布前产品条款”的约束。
>
>  正式发布前产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

[Gen AI Evaluation Service](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/evaluation-overview?hl=zh-cn) 提供以下翻译任务评估指标：

- [MetricX](https://github.com/google-research/metricx)
- [COMET](https://huggingface.co/Unbabel/wmt22-comet-da)
- BLEU

MetricX 和 COMET 是基于模型的逐点指标，已针对翻译任务进行训练。您可以评估翻译模型对您内容的翻译结果的质量和准确性，无论这些结果是 NMT、TranslationLLM 还是 Gemini 模型的输出。

您还可以将 Gemini 用作评判模型，结合使用 MetricX、COMET 或 BLEU 来评估模型的流畅度、连贯性、详细程度和文本质量。

- MetricX 是 Google 开发的一种基于误差的指标，用于预测介于 0 到 25 之间的浮点得分，表示翻译质量。MetricX 既可作为基于参考文本的方法，也可作为无参考文本 (QE) 的方法。使用此指标时，分数越低越好，因为这意味着错误越少。
- COMET 采用基于参考文本的回归方法，提供介于 0 到 1 之间的得分，其中 1 表示完美翻译。
- BLEU（双语替换评测）是一种[基于计算的指标](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/eval-python-sdk/determine-eval?hl=zh-cn#computation-based-metrics)。BLEU 得分表明了候选文本与参考文本的相似程度。BLEU 得分值越接近 1，说明译文越接近参考文本。

请注意，不建议将 BLEU 得分用于比较不同语料库和语言。例如，英语到德语的 BLEU 得分为 50，与日语到英语的 BLEU 得分为 50 是不可比的。许多翻译专家已转向基于模型的指标方法，这些方法与人工评分相关性更高，并且在识别错误场景方面更精细。

如需了解如何对翻译模型运行评估，请参阅[评估翻译模型](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/eval-python-sdk/run-evaluation?hl=zh-cn#translation)。

### 选择逐点评估或成对评估

请参阅下表，确定何时使用逐点评估或成对评估：

|  | 定义 | 何时使用 | 应用场景示例 |
| --- | --- | --- | --- |
| 逐点评估 | 评估一个模型，并根据标准生成得分 | - 需要为每个评估的模型提供得分时。 - 定义每项得分的评分准则不难时。 | - 了解模型在生产环境中的行为表现。 - 探索单个模型的优点和缺点。 - 确定在调优时要重点关注哪些行为。 - 获取模型的基准性能。 |
| 成对评估 | 将两个模型相互比较，并根据标准找出偏好模型 | - 您想比较两个模型，但不需要得分时。 - 逐点评估的评分准则难以定义时。例如，为逐点评估文本质量定义 1~5 分的评分准则可能比较困难，但比较两个模型并直接输出偏好模型则没有那么困难。 | - 确定要投入生产环境的模型。 - 选择模型类型。例如，Gemini-Pro 与 Claude 3。 - 在不同的提示之间进行选择。 - 确定调优是否对基准模型进行了改进。 |

## 基于计算的指标

基于计算的指标会比较 LLM 生成的结果是否与输入输出对的标准答案数据集一致。常用的指标可以分为以下几组：

- **基于词汇的指标**：使用数学方法计算 LLM 生成的结果与标准答案之间的字符串相似度，例如 `Exact Match` 和 `ROUGE`。
- **基于计数的指标**：汇总计算命中或未命中某些标准答案标签（例如 `F1-score`、`Accuracy` 和 `Tool Name Match`）的行数。
- **基于嵌入的指标**：计算 LLM 生成的结果与标准答案在嵌入空间中的距离，以反映它们的相似度级别。

### 常规文本生成

以下指标可帮助您评估模型确保回答对用户来说是实用、安全且有效的能力。

### 完全匹配

`exact_match` 指标评估模型回答是否与参考值完全匹配。

- **词元数量上限**：无

#### 评估标准

不适用。

#### 指标输入参数

| 输入参数 | 说明 |
| --- | --- |
| `response` | LLM 回答。 |
| `reference` | 可供参考的黄金 LLM 回答。 |

#### 输出得分

| 值 | 说明 |
| --- | --- |
| 0 | 不匹配 |
| 1 | 匹配 |

### BLEU

`bleu`（双语替换评测）指标提供用于评估回答质量的算法的结果，其中该回答已从一种自然语言翻译成另一种自然语言。回答的质量由 `response` 参数与其 `reference` 参数之间的一致程度来决定。

- **词元数量上限**：无

#### 评估标准

不适用。

#### 指标输入参数

| 输入参数 | 说明 |
| --- | --- |
| `response` | LLM 回答。 |
| `reference` | 可供参考的黄金 LLM 回答。 |

#### 输出得分

| 值 | 说明 |
| --- | --- |
| [0,1] 范围内的浮点数 | 得分越高，表示翻译越好。得分为 `1` 表示与 `reference` 完全匹配。 |

### ROUGE

`ROUGE` 指标用于将提供的 `response` 参数与 `reference` 参数进行比对。
所有 `rouge` 指标都会返回 F1 得分。默认情况下，系统会计算 `rouge-l-sum`，但您可以[指定要使用的 `rouge` 变体](../../reference/models/evaluation.md#rougeinput)。

- **词元数量上限**：无

#### 评估标准

不适用

#### 指标输入参数

| 输入参数 | 说明 |
| --- | --- |
| `response` | LLM 回答。 |
| `reference` | 可供参考的黄金 LLM 回答。 |

#### 输出得分

| 值 | 说明 |
| --- | --- |
| [0,1] 范围内的浮点数 | 得分越接近 `0`，表示 `response` 和 `reference` 之间的相似度越低。得分越接近 `1`，表示 `response` 与 `reference` 之间的相似度越高。 |

### 工具使用和函数调用

以下指标可帮助您评估模型预测有效[工具（函数）调用](../tools/function-calling.md)的能力。

### 调用有效

`tool_call_valid` 指标描述模型预测有效工具调用的能力。系统仅检查第一个工具调用。

- **词元数量上限**：无

#### 评估标准

| 评估标准 | 说明 |
| --- | --- |
| 有效性 | 模型的输出包含有效的工具调用。 |
| 格式设置 | JSON 字典包含 `name` 和 `arguments` 字段。 |

#### 指标输入参数

| 输入参数 | 说明 |
| --- | --- |
| `response` | 候选模型输出，这是一个包含 `content` 和 `tool_calls` 键的 JSON 序列化字符串。`content` 值是模型的文本输出。`tool_calls` 值是工具调用列表的 JSON 序列化字符串。示例如下： `{"content": "", "tool_calls": [{"name": "book_tickets", "arguments": {"movie": "Mission Impossible Dead Reckoning Part 1", "theater":"Regal Edwards 14", "location": "Mountain View CA", "showtime": "7:30", "date": "2024-03-30","num_tix": "2"}}]}` |
| `reference` | 标准答案参照预测，其格式与 `response` 相同。 |

#### 输出得分

| 值 | 说明 |
| --- | --- |
| 0 | 工具调用无效 |
| 1 | 工具调用有效 |

### 名称匹配

`tool_name_match` 指标描述了模型预测的工具调用具有正确的工具名称的能力。系统仅检查第一个工具调用。

- **词元数量上限**：无

#### 评估标准

| 评估标准 | 说明 |
| --- | --- |
| 名称匹配 | 模型预测的工具调用与参照工具调用的名称匹配。 |

#### 指标输入参数

| 输入参数 | 说明 |
| --- | --- |
| `prediction` | 候选模型输出，这是一个包含 `content` 和 `tool_calls` 键的 JSON 序列化字符串。`content` 值是模型的文本输出。`tool_call` 值是工具调用列表的 JSON 序列化字符串。示例如下： `{"content": "","tool_calls": [{"name": "book_tickets", "arguments": {"movie": "Mission Impossible Dead Reckoning Part 1", "theater":"Regal Edwards 14", "location": "Mountain View CA", "showtime": "7:30", "date": "2024-03-30","num_tix": "2"}}]}` |
| `reference` | 标准答案参照预测，其格式与 `prediction` 相同。 |

#### 输出得分

| 值 | 说明 |
| --- | --- |
| 0 | 工具调用名称与参照项不匹配。 |
| 1 | 工具调用名称与参照项匹配。 |

### 参数键匹配

`tool_parameter_key_match` 指标描述了模型预测的工具调用具有正确的参数名称的能力。

- **词元数量上限**：无

#### 评估标准

| 评估标准 | 说明 |
| --- | --- |
| 参数匹配率 | 与参照工具调用的参数名称匹配的预测参数的数量与参数总数之间的比率。 |

#### 指标输入参数

| 输入参数 | 说明 |
| --- | --- |
| `prediction` | 候选模型输出，这是一个包含 `content` 和 `tool_calls` 键的 JSON 序列化字符串。`content` 值是模型的文本输出。`tool_call` 值是工具调用列表的 JSON 序列化字符串。示例如下： `{"content": "", "tool_calls": [{"name": "book_tickets", "arguments": {"movie": "Mission Impossible Dead Reckoning Part 1", "theater":"Regal Edwards 14", "location": "Mountain View CA", "showtime": "7:30", "date": "2024-03-30","num_tix": "2"}}]}` |
| `reference` | 标准答案参照模型预测，其格式与 `prediction` 相同。 |

#### 输出得分

| 值 | 说明 |
| --- | --- |
| [0,1] 范围内的浮点数 | `1` 的得分越高，表示与 `reference` 参数的名称匹配的参数越多。 |

### 参数 KV 匹配

`tool_parameter_kv_match` 指标描述了模型预测的工具调用具有正确的参数名称和键值的能力。

- **词元数量上限**：无

#### 评估标准

| 评估标准 | 说明 |
| --- | --- |
| 参数匹配率 | 与参照工具调用的参数名称和值匹配的预测参数的数量与参数总数之间的比率。 |

#### 指标输入参数

| 输入参数 | 说明 |
| --- | --- |
| `prediction` | 候选模型输出，这是一个包含 `content` 和 `tool_calls` 键的 JSON 序列化字符串。`content` 值是模型的文本输出。`tool_call` 值是工具调用列表的 JSON 序列化字符串。示例如下： `{"content": "", "tool_calls": [{"name": "book_tickets", "arguments": {"movie": "Mission Impossible Dead Reckoning Part 1", "theater":"Regal Edwards 14", "location": "Mountain View CA", "showtime": "7:30", "date": "2024-03-30","num_tix": "2"}}]}` |
| `reference` | 标准答案参照预测，其格式与 `prediction` 相同。 |

#### 输出得分

| 值 | 说明 |
| --- | --- |
| [0,1] 范围内的浮点数 | `1` 的得分越高，表示与 `reference` 参数的名称和值匹配的参数越多。 |

在生成式 AI 评估服务中，您可以通过 Agent Platform SDK for Python [使用基于计算的指标](../run-evaluation.md)。

## 生成式任务的基准评估质量

在评估生成式 AI 模型的输出时，请注意评估过程本身具有主观性，评估质量可能会因具体任务和评估标准而异。这种主观性也适用于人工评估员。如需详细了解生成式 AI 模型在实现评估结果一致性方面的挑战，请参阅[使用 MT-Bench 和 Chatbot Arena 评估 LLM-as-a-Judge](https://arxiv.org/pdf/2306.05685) 和[从人类反馈中学习如何总结](https://arxiv.org/pdf/2009.01325)。

## 后续步骤

- 查找[基于模型的指标模板](../metrics-templates.md)。
- [准备评估数据集](../evaluation-dataset.md)。
- [运行评估](../run-evaluation.md)。
