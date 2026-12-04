---
title: "在 Cloud TPU 上使用 vLLM TPU 部署开放模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/vllm/use-vllm-tpu?hl=zh-cn
---

vLLM TPU 是一种高效的大语言模型 (LLM) 部署框架，针对 [Cloud TPU](https://docs.cloud.google.com/tpu?hl=zh-cn) 硬件进行了优化。它由 [tpu-inference](https://tpu.vllm.ai) 提供支持，这是一个富有表现力且功能强大的新硬件插件，可通过单一的下推路径将 [JAX](https://docs.jax.dev/en/latest/index.html) 和 [Pytorch](https://pytorch.org/get-started/locally/) 进行统一整合。

如需详细了解此框架，请参阅 [vLLM TPU 博文](https://blog.vllm.ai/2025/10/16/vllm-tpu.html)。

可在 [Model Garden](../../model-garden/explore-models.md) 中通过一键式部署和笔记本来使用 vLLM TPU。

## 开始使用 Model Garden

vLLM TPU 服务容器已集成到 Model Garden 中。您可以通过一键式部署和 Colab Enterprise 笔记本示例在各种模型中使用该数据供给解决方案。

### 使用一键式部署

您可以通过模型卡片为以下模型部署提供 vLLM TPU 的自定义 Agent Platform 端点：

- [google/gemma-3-27b-it](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma3;publisherModelVersion=gemma-3-27b-it?hl=zh-cn)
- [meta-llama/Llama-3.3-70B-Instruct](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3-3;publisherModelVersion=llama-3.3-70b-instruct?hl=zh-cn)
- [meta-llama/Llama-3.1-8B-Instruct](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3_1;publisherModelVersion=llama-3.1-8b-instruct?hl=zh-cn)
- [Qwen/Qwen3-32B](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3;publisherModelVersion=qwen3-32b?hl=zh-cn)
- [Qwen/Qwen3-8B](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3;publisherModelVersion=qwen3-8b?hl=zh-cn)
- [Qwen/Qwen3-4B](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3;publisherModelVersion=qwen3-4b?hl=zh-cn)
- [Qwen/Qwen3-4B-Instruct-2507](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3;publisherModelVersion=qwen3-4b-instruct-2507?hl=zh-cn)

步骤：

1. 前往模型卡片页面（例如 [google/gemma-3-27b-it](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma3;publisherModelVersion=gemma-3-27b-it?hl=zh-cn)），然后点击**部署模型**以打开部署面板。
2. 在**资源 ID** 下，选择要部署的模型变体。
3. 对于要部署的模型变体，请点击**修改设置**，然后在**机器规格**下选择 vLLM TPU 选项进行部署。
4. 点击面板底部的**部署**以开始部署流程。
   端点准备就绪后，您会收到邮件通知。

### 使用 Colab Enterprise 笔记本

为了实现灵活的自定义内容，您可以使用 Colab Enterprise 笔记本示例通过 Agent Platform SDK for Python 部署提供 vLLM TPU 的 Agent Platform 端点。

1. 在 Colab Enterprise 中打开 [vLLM TPU 笔记本](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_vllm_tpu_qwen3_deployment.ipynb?hl=zh-cn)。
2. 运行该笔记本，以使用 vLLM TPU 部署模型，并将预测请求发送到端点。

### 申请 Cloud TPU 配额

在 Model Garden 中，默认配额为 europe-west4 区域中的 16 个 Cloud TPU v6e 芯片。此配额适用于一键式部署和 Colab Enterprise 笔记本部署。如果您的默认配额为 0，或者您想申请更多配额，请参阅[申请配额调整](https://docs.cloud.google.com/docs/quotas/help/request_increase?hl=zh-cn)。
