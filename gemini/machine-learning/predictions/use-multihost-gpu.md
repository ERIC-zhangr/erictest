---
title: "使用多主机 GPU 部署进行 DeepSeek-V3 模型部署"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-multihost-gpu?hl=zh-cn
---

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

## 概览

Gemini Enterprise Agent Platform 支持多主机 GPU 部署，以部署超出单个 GPU 节点内存容量的模型，例如 [DeepSeek-V3](https://huggingface.co/deepseek-ai/DeepSeek-V3)、[DeepSeek-R1](https://huggingface.co/deepseek-ai/DeepSeek-R1) 和 [Meta LLama 3.1 405B](https://huggingface.co/meta-llama/Llama-3.1-405B)（非量化版本）。

本指南介绍了如何使用 Gemini Enterprise Agent Platform 上的多主机图形处理器 (GPU) 和 [vLLM](https://github.com/vllm-project/vllm) 来部署 DeepSeek-V3 模型。其他模型的设置类似。如需了解详情，请参阅[适用于文本和多模态语言模型的 vLLM 服务](../../models/open-models/vllm/use-vllm.md)。

在开始之前，请确保您熟悉以下内容：

- [按区域列出的 GPU 版本可用性](../general/locations.md#accelerators)
- [按区域列出的 GPU 价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#accelerators)
- [Cloud Storage 价格](https://cloud.google.com/storage/pricing?hl=zh-cn)
- [Gemini Enterprise Agent Platform 价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn)

请使用[价格计算器](https://cloud.google.com/products/calculator/?hl=zh-cn)根据您的预计用量来估算费用。

> **注意**：Model Garden 中还提供 [DeepSeek V3](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v3?hl=zh-cn) 和 [DeepSeek R1](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-r1?hl=zh-cn)。如需详细了解 Model Garden，请参阅[在 Model Garden 中探索 AI 模型](../../models/model-garden/explore-models.md)。

## 容器

为了支持多主机部署，本指南使用来自 [Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn) 的预构建 vLLM 容器映像，该映像集成了 [Ray](https://docs.ray.io/en/latest/ray-overview/index.html)。Ray 支持在多个 GPU 节点上运行模型所需的分布式处理。

如果需要，您可以[创建自己的 vLLM 多节点映像](https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/serve-multihost-gpu?hl=zh-cn#create_your_own_vllm_multi-node_image)。请注意，此自定义容器映像需要[与 Gemini Enterprise Agent Platform 兼容](use-custom-container.md)。

## 准备工作

在开始部署模型之前，完成本部分中列出的前提条件。

### 设置 Google Cloud 项目

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)

   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works?hl=zh-cn) 会话随即会在 Google Cloud 控制台的底部启动，并显示命令行提示符。Cloud Shell 是一个已安装 Google Cloud CLI 且已为当前项目设置值的 Shell 环境。该会话可能需要几秒钟时间来完成初始化。

### 申请 GPU 配额

如需部署 DeepSeek-V3，您需要两台 [`a3-highgpu-8g`](configure-compute.md#a3-series) 虚拟机，每台虚拟机配备八个 [H100](https://docs.cloud.google.com/compute/docs/gpus?hl=zh-cn#h100-gpus) GPU，总共需要 16 个 H100 GPU。您可能需要申请增加 H100 GPU 配额，因为默认值小于 16。

1. 如需查看 H100 GPU 配额，请前往 Google Cloud 控制台的**配额和系统限制**页面。

   [进入“配额和系统限制”](https://console.cloud.google.com/iam-admin/quotas?metric=aiplatform.googleapis.com%2Fcustom_model_serving_nvidia_h100_gpus&hl=zh-cn)
2. [申请配额调整](https://docs.cloud.google.com/docs/quotas/help/request_increase?hl=zh-cn)。

## 上传模型

1. 如需将模型作为 `Model` 资源上传到 Gemini Enterprise Agent Platform，请运行 [`gcloud ai models upload` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload?hl=zh-cn)，如下所示：

   ```bash
   gcloud ai models upload \
       --region=LOCATION \
       --project=PROJECT_ID \
       --display-name=MODEL_DISPLAY_NAME \
       --container-image-uri=us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250312_0916_RC01 \
       --container-args='^;^/vllm-workspace/ray_launcher.sh;python;-m;vllm.entrypoints.api_server;--host=0.0.0.0;--port=7080;--model=deepseek-ai/DeepSeek-V3;--tensor-parallel-size=8;--pipeline-parallel-size=2;--gpu-memory-utilization=0.82;--max-model-len=163840;--max-num-seqs=64;--enable-chunked-prefill;--kv-cache-dtype=auto;--trust-remote-code;--disable-log-requests' \
       --container-deployment-timeout-seconds=7200 \
       --container-ports=7080 \
       --container-env-vars=MODEL_ID=deepseek-ai/DeepSeek-V3
   ```

   进行以下替换：

  - `LOCATION`：您使用 Gemini Enterprise Agent Platform 的区域
  - `PROJECT_ID`：您的 Google Cloud 项目的 ID
  - `MODEL_DISPLAY_NAME`：您希望用于模型的显示名称

## 创建专用在线推理端点

为了支持聊天完成请求，Model Garden 容器需要[专用端点](../general/deployment.md#create-dedicated-endpoint)。
专用端点目前处于预览状态，不支持 Google Cloud CLI，因此您需要使用 REST API 来创建端点。

1. 如需创建专用端点，请运行以下命令：

   ```bash
   PROJECT_ID=PROJECT_ID
   REGION=LOCATION
   ENDPOINT="${REGION}-aiplatform.googleapis.com"

   curl \
     -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json" \
     https://${ENDPOINT}/v1/projects/${PROJECT_ID}/locations/${REGION}/endpoints \
     -d '{
       "displayName": "ENDPOINT_DISPLAY_NAME",
       "dedicatedEndpointEnabled": true
       }'
   ```

   进行以下替换：

  - `ENDPOINT_DISPLAY_NAME`：端点的显示名称

## 部署模型

1. 运行 [`gcloud ai endpoints list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list?hl=zh-cn) 命令，获取在线推理端点的端点 ID：

   ```bash
   ENDPOINT_ID=$(gcloud ai endpoints list \
    --project=PROJECT_ID \
    --region=LOCATION \
    --filter=display_name~'ENDPOINT_DISPLAY_NAME' \
    --format="value(name)")
   ```
2. 运行 [`gcloud ai models list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/list?hl=zh-cn) 命令，来获取模型的模型 ID：

   ```bash
   MODEL_ID=$(gcloud ai models list \
    --project=PROJECT_ID \
    --region=LOCATION \
    --filter=display_name~'MODEL_DISPLAY_NAME' \
    --format="value(name)")
   ```
3. 运行 [`gcloud ai deploy-model`](https://docs.cloud.google.com/sdk/gcloud/reference/alpha/ai/endpoints/deploy-model?hl=zh-cn) 命令，来将模型部署到端点：

   ```bash
   gcloud alpha ai endpoints deploy-model $ENDPOINT_ID \
    --project=PROJECT_ID \
    --region=LOCATION \
    --model=$MODEL_ID \
    --display-name="DEPLOYED_MODEL_NAME" \
    --machine-type=a3-highgpu-8g \
    --traffic-split=0=100 \
    --accelerator=type=nvidia-h100-80gb,count=8 \
    --multihost-gpu-node-count=2
   ```

   将 `DEPLOYED_MODEL_NAME` 替换为所部署的模型的名称。
   这可以与模型显示名称 (`MODEL_DISPLAY_NAME`) 相同。

   部署 DeepSeek-V3 等大型模型可能需要比默认部署超时更长的时间。如果 `deploy-model` 命令超时，部署过程会继续在后台运行。

   `deploy-model` 命令会返回操作 ID，可用于检查操作完成时间。您可以轮询操作状态，直到响应包含 `"done": true`。可使用以下命令轮询状态：

   ```bash
   gcloud ai operations describe \
   --region=LOCATION \
   OPERATION_ID
   ```

   将 `OPERATION_ID` 替换为上一条命令返回的操作 ID。

## 从已部署的模型获取在线推理

本部分介绍了如何[向部署了 DeepSeek-V3 模型的专用公共端点发送在线推理请求](get-online-predictions.md#inference-request-dedicated)。

1. 运行 [`gcloud projects describe`](https://docs.cloud.google.com/sdk/gcloud/reference/projects/describe?hl=zh-cn) 命令，来获取项目编号：

   ```bash
   PROJECT_NUMBER=$(gcloud projects describe PROJECT_ID --format="value(projectNumber)")
   ```
2. 发送原始预测请求：

   ```bash
   curl \
   -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   https://${ENDPOINT_ID}.${REGION}-${PROJECT_NUMBER}.prediction.vertexai.goog/v1/projects/${PROJECT_NUMBER}/locations/${REGION}/endpoints/${ENDPOINT_ID}:rawPredict \
   -d '{
      "prompt": "Write a short story about a robot.",
      "stream": false,
      "max_tokens": 50,
      "temperature": 0.7
      }'
   ```
3. 发送对话补全请求：

   ```bash
   curl \
   -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   https://${ENDPOINT_ID}.${REGION}-${PROJECT_NUMBER}.prediction.vertexai.goog/v1/projects/${PROJECT_NUMBER}/locations/${REGION}/endpoints/${ENDPOINT_ID}/chat/completions \
   -d '{"stream":false, "messages":[{"role": "user", "content": "Summer travel plan to Paris"}], "max_tokens": 40,"temperature":0.4,"top_k":10,"top_p":0.95, "n":1}'
   ```

   如需启用流式传输，请将 `"stream"` 的值从 `false` 更改为 `true`。

## 清理

为避免产生额外的 [Gemini Enterprise Agent Platform 费用](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn)，请删除您在本教程中创建的 Google Cloud 资源：

1. 如需从端点取消部署模型并删除端点，请运行以下命令：

   ```bash
   ENDPOINT_ID=$(gcloud ai endpoints list \
      --region=LOCATION \
      --filter=display_name=ENDPOINT_DISPLAY_NAME \
      --format="value(name)")

   DEPLOYED_MODEL_ID=$(gcloud ai endpoints describe $ENDPOINT_ID \
      --region=LOCATION \
      --format="value(deployedModels.id)")

   gcloud ai endpoints undeploy-model $ENDPOINT_ID \
     --region=LOCATION \
     --deployed-model-id=$DEPLOYED_MODEL_ID

   gcloud ai endpoints delete $ENDPOINT_ID \
      --region=LOCATION \
      --quiet
   ```
2. 如需删除模型，请运行以下命令：

   ```bash
   MODEL_ID=$(gcloud ai models list \
      --region=LOCATION \
      --filter=display_name=DEPLOYED_MODEL_NAME \
      --format="value(name)")

   gcloud ai models delete $MODEL_ID \
      --region=LOCATION \
      --quiet
   ```

## 后续步骤

- 如需详细了解如何在 Gemini Enterprise Agent Platform 上使用 vLLM 部署多主机 GPU，请参阅[适用于文本和多模态语言模型的 vLLM 服务](../../models/open-models/vllm/use-vllm.md)。
- 了解如何[创建自己的 vLLM 多节点映像](https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/serve-multihost-gpu?hl=zh-cn#create_your_own_vllm_multi-node_image)。请注意，您的自定义容器映像需要[与 Gemini Enterprise Agent Platform 兼容](use-custom-container.md)。
