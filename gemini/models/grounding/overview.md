---
title: "建立依据概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview?hl=zh-cn
---

> 如需查看接地示例，请在以下任一环境中运行“接地简介”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/grounding/intro-grounding-gemini.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fgrounding%2Fintro-grounding-gemini.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fgrounding%2Fintro-grounding-gemini.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/grounding/intro-grounding-gemini.ipynb)

在生成式 AI 中，建立依据是指将模型输出连接到可验证的信息源的能力。如果您为模型提供访问特定数据源的权限，则建立依据可以将其输出仅限于这些数据范围，从而降低内容创造的可能性。 在准确率和可靠性非常重要的情况下，这一点尤为重要。

连接功能具有以下优势：

- 减少模型误区，即模型生成不真实内容的情况。
- 将模型回答固定到您的数据源。
- 通过提供接地支持（即指向来源的链接）来提供可审核性。

您可以通过以下方式在 Gemini Enterprise Agent Platform 中对受支持的模型输出进行接地：

| **接地类型** | **说明** |
| --- | --- |
| [使用 Google 搜索建立依据](grounding-with-google-search.md) | 使用 Google 搜索引擎的结果，将模型与世界知识和各种主题相连接。 |
| [依托 Google 地图进行接地](grounding-with-google-maps.md) | 将 Google 地图数据与模型结合使用，以便针对您的提示提供更准确、更符合情境的回答，包括地理空间情境。 |
| [使用 Gemini Enterprise Agent Platform 上的 Agent Search 建立依据](grounding-with-vertex-ai-search.md) | 使用检索增强生成 (RAG) 将模型连接到您的网站数据或存储在 Agent Search 中的文档集。 |
| [使用 Gemini Enterprise Agent Platform 上的 RAG 引擎建立依据](../../build/rag-engine/rag-overview.md) | 通过 Gemini Enterprise Agent Platform 上的 RAG 引擎（一种可配置的托管 RAG 服务）使用您的数据进行接地。 |
| [基于 Elasticsearch 进行接地](grounding-with-elasticsearch.md) | 将检索增强生成与现有 Elasticsearch 索引和 Gemini 搭配使用。 |
| [基于您的搜索 API 进行接地](grounding-with-your-search-api.md) | 通过任何搜索 API 进行接地，将 Gemini 连接到外部数据源。 |
| [适用于企业的 Web 接地](web-grounding-enterprise.md) | 使用适用于高度管制行业的 Web 索引，生成有依据且符合合规管控的回答。 |
| [依托 Parallel 网页搜索建立依据](grounding-with-parallel.md) | 将 Gemini 连接到针对 LLM 优化的网络索引，以便使用网络上的最新信息。 |

如需了解语言支持，请参阅[支持的提示语言](https://docs.cloud.google.com/gemini/docs/codeassist/supported-languages?hl=zh-cn#supported_languages_for_prompts)。

## 后续步骤

- 如需详细了解 Responsible AI 最佳实践和 Gemini Enterprise Agent Platform 的安全性过滤机制，请参阅 [Responsible AI](../responsible-ai.md)。
