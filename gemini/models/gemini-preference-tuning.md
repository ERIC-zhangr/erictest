---
title: "Gemini 模型的偏好调优简介"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-preference-tuning?hl=zh-cn
---

> 如需查看偏好调优示例，请在以下任一环境中运行“开始使用 Gemini 偏好优化”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/dpo_gemini_get_started.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fdpo_gemini_get_started.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fdpo_gemini_get_started.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/dpo_gemini_get_started.ipynb)

借助 Gemini Enterprise Agent Platform 偏好调整功能，您可以使用人工反馈数据来调整 Gemini 模型。

偏好调优使模型能够从难以使用特定标签或仅通过监督式微调来定义的偏好中学习。

偏好调整输入数据集包含一些示例，这些示例由提示和一对回答组成，用于指明哪个回答是首选回答，哪个回答是不受欢迎的回答。模型会学习以更高的概率生成首选回答，并以更低的概率生成非首选回答。

如需了解如何准备数据集，请参阅[为 Gemini 模型准备偏好调优数据](gemini-preference-tuning-prepare.md)。

## 支持的模型

以下 Gemini 模型支持偏好调优：

#### 点击即可展开支持的型号

- [Gemini 2.5 Flash](gemini/2-5-flash.md)
- [Gemini 2.5 Flash-Lite](gemini/2-5-flash-lite.md)

## 限制

| 规范 | 值 |
| --- | --- |
| 模态 | 文本 |
| 训练数据集的文件大小 | 1GB |
| 每个训练示例的输入和输出 token 数上限 | 131,072 |
| 输入和输出传送 token 数上限 | 与基础 Gemini 模型相同 |
| 训练数据集中的训练样本数上限 | 1,000 万个纯文本训练样本 |
| 验证数据集大小上限 | 5000 个样本；如果验证样本超过 1000 个，则为训练样本数量的 30% |
| 适配器大小 | 支持的值包括 1、2、4、8 和 16 |

## 最佳做法

在将偏好优化算法应用于模型之前，我们强烈建议您执行以下操作：

1. 使用首选回答数据通过[监督式微调](gemini-supervised-tuning-prepare.md)对模型进行调优。这会教导模型在推理期间生成首选回答。
2. 使用偏好调优，从第 1 步生成的检查点[继续调优](gemini-use-continuous-tuning.md)。这会教模型增加首选回答和非首选回答之间的似然差距。

如需创建监督式微调数据集，请使用偏好数据集中的提示和已接受的回答对作为监督式微调数据集的提示和目标。通常，一到两个周期的监督式微调就足够了，不过这可能会因数据集大小以及训练数据集与 Gemini 模型最初的对齐程度而异。

如需使用监督式微调来调优模型，请按照[使用监督式微调来调优 Gemini 模型](gemini-use-supervised-tuning.md)中的步骤操作。

## Quota

系统对并发调优作业的数量实施配额。每个项目都配有运行至少一个调优作业的默认配额。这是一个全球配额，所有可用区域和支持的模型共用这一配额。如果要同时运行更多作业，则需要为 `Global concurrent tuning jobs` [申请更多配额](https://docs.cloud.google.com/docs/quota_detail/view_manage?hl=zh-cn#requesting_higher_quota)。

## 价格

您可以在此处查看 Gemini 偏好调优的价格：[Gemini Enterprise Agent Platform 价格](../pricing.md#model-tuning)。

为了便于计费，每个调优示例的 token 数的计算方式如下：提示中的 token 数乘以 2，然后加上补全 token 数。

## 后续步骤

- 准备[偏好调优数据集](gemini-preference-tuning-prepare.md)。
- [了解如何部署调优后的 Gemini 模型](deploy/overview.md#deploy_a_tuned_model)。
