---
title: "优化提示"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-optimizer?hl=zh-cn
---

本文档介绍了如何使用 Gemini Enterprise Agent Platform 提示优化器通过改进一组提示的[系统指令](system-instructions.md)来自动优化提示效果。

Agent Platform 提示优化器可帮助您快速大规模改进提示，而无需手动重写系统指令或各个提示。当您在不同模型之间切换并希望重复使用系统指令和提示时，此功能非常有用。

您可以使用以下方法来优化提示：

- [**零样本优化器**](zero-shot-optimizer.md)是一种实时低延迟优化器，可改进单个提示或系统指令模板。它速度快，并且除了提供原始提示或系统指令外，无需进行任何额外设置。
  零样本优化器与模型无关，可以改进大多数Google 模型的提示。此外，它还提供 `gemini_nano` 模式，专门[针对较小的模型（例如 [Gemini Nano](https://developer.android.com/ai/gemini-nano?hl=zh-cn) 和 [Gemma 3n E4B](../open-models/use-gemma.md)）优化提示](zero-shot-optimizer.md#optimizing_for_smaller_models)。
- [**少样本优化器**](few-shot-optimizer.md)是一种实时低延迟优化器，可通过分析模型回答未达到预期的示例来优化系统指令。通过提供具体的提示示例、模型回答以及对这些回答的反馈，您可以系统地提高提示效果。
- [**数据驱动的优化器**](data-driven-optimizer.md)是一种批量任务级迭代优化器，它可针对所选目标模型，根据指定评估指标来评估模型对已加标签的样本提示的回答，从而改进提示。它适用于可让您配置优化参数并提供一些已加标签的样本的更高级优化。
  此外，数据驱动的优化器还支持针对正式版 Gemini 模型（例如 [Gemini Nano](https://developer.android.com/ai/gemini-nano?hl=zh-cn) 和 [Gemma 3n E4B](../open-models/use-gemma.md)）以及在本地或从 Gemini Enterprise Agent Platform Model Garden 部署的自定义模型进行优化。

用户可以通过 Google Cloud 控制台或 Vertex AI SDK 使用这些方法。

> 如需查看提示优化器的示例，请在您选择的环境中运行以下笔记本：
>
>
>
> - “零样本优化器”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fget_started_with_vertex_ai_prompt_optimizer.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fget_started_with_vertex_ai_prompt_optimizer.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer.ipynb)
> - “数据驱动的优化器”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fget_started_with_vertex_ai_prompt_optimizer.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fget_started_with_vertex_ai_prompt_optimizer.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer.ipynb)
> - “针对自定义指标的数据驱动的优化器”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer_custom_metric.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fget_started_with_vertex_ai_prompt_optimizer_custom_metric.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fget_started_with_vertex_ai_prompt_optimizer_custom_metric.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer_custom_metric.ipynb)

> **重要提示：**虽然提示优化器[已正式发布](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)，但其 SDK 库仍处于实验阶段。这意味着 SDK 随时可能会更改，恕不另行通知。我们会不断努力改进和稳定 SDK。您可能会遇到 API 和功能方面的 bug 或更改。

## 后续步骤

- 了解[零样本优化器](zero-shot-optimizer.md)
- 了解[少样本优化器](few-shot-optimizer.md)
- 了解[数据驱动的优化器](data-driven-optimizer.md)
