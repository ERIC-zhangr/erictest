---
title: "Gemini Enterprise Agent Platform 配额和限制"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas?hl=zh-cn
---

Google Cloud 使用配额来帮助确保公平性、缓解资源用量激增，并避免可用性问题。配额用于限制您的 Google Cloud 项目可使用多少Google Cloud 资源。配额适用于一系列资源类型，包括硬件、软件和网络组件。例如，配额可以限制对某项服务的 API 调用次数、您的项目并发使用的负载均衡器数量或者您可以创建的项目数量。配额可以防止服务过载，从而保护Google Cloud 用户社区。配额还可以帮助您管理自己的 Google Cloud 资源。

Cloud 配额系统执行以下操作：

- 监控 Google Cloud 产品和服务的消耗情况
- 限制这些资源的消耗量
- 提供了[请求更改配额值](https://docs.cloud.google.com/docs/quotas/help/request_increase?hl=zh-cn)和[自动调整配额](https://docs.cloud.google.com/docs/quotas/quota-adjuster?hl=zh-cn)的途径

在大多数情况下，当您尝试消耗的资源超出其配额允许的范围时，系统会阻止对资源的访问，并且您尝试执行的任务会失败。

配额通常在 Google Cloud 项目级别应用。您在一个项目中使用资源不会影响您在另一个项目中的可用配额。在 Google Cloud 项目中，配额在所有应用和 IP 地址间共享。

如需了解详情，请参阅 [Cloud 配额概览](https://docs.cloud.google.com/docs/quotas/overview?hl=zh-cn)。

Gemini Enterprise Agent Platform 资源也存在限制。这些限制与配额系统无关。限制不能更改。

## 速率配额

以下配额适用于给定项目和受支持的区域的 Gemini Enterprise Agent Platform 请求。例如，在单个项目中，您在一个区域内每分钟可以有多达 3 万个在线推理请求，在另一个支持的区域每分钟又有 3 万个在线推理请求。

如需了解 Gemini 模型的配额，请参阅 [Agent Platform 上的生成式 AI 的配额和系统限制](../models/quotas.md)。如需了解 OpenMaaS 和第三方 MaaS 模型的配额，请参阅[适用于 MaaS 的 Gemini Enterprise Agent Platform 托管式模型](../models/model-garden/explore-models.md)。如需查看 Llama 4 Maverick 的示例，请参阅 [Llama 4 Maverick 17B-128E](../models/partner-models/llama/llama4-maverick.md)

| 请求类型 | 每分钟请求数 |
| --- | --- |
| 资源管理 (CRUD) 请求1 | 600 |
| 作业或长时间运行的操作 (LRO) 提交请求3 | 60 |
| 在线推理请求2 | 30000 |
| 在线推理请求吞吐量 | 1.5 GB |
| 在线说明请求 | 600 |
| [Vertex AI TensorBoard](experiments/tensorboard-introduction.md) 时序读取请求 | 60000 |
| 机器学习元数据 (CRUD) 请求 | 12,000 |
| 生成式 AI 缓存 (CRUD) 请求 | 200 |
| Agent Platform Vizier (CRUD) 请求 | 6000 |
| Vertex AI Feature Store 在线传送请求 | 300,000 |
| Vertex ML Metadata 请求 | 12,000 |
| 计数令牌或计算令牌请求 | 3000 |

1 资源管理请求包括除以下请求外的任何请求：针对作业、LRO、在线推理请求、Agent Platform Vizier 请求、机器学习元数据请求、Vertex AI TensorBoard Timeseries Insights API 读取请求、Vertex AI Feature Store 请求、Vertex AI Feature Store 流式传输请求或 Vector Search 请求。资源管理请求可以是全球性的，也可以是区域性的。

2 此配额仅适用于公共端点。
3 作业或 LRO 提交请求可以是全球性的，也可以是区域性的。

作业或 LRO 包括以下请求：

- 创建或删除数据集。
- 在数据集中导入或导出数据。
- 创建端点。
- 创建或删除自定义作业。
- 创建或删除为数据加标签作业。
- 创建或删除超参数调节作业。
- 创建或删除批量推理作业。
- 创建或删除模型。
- 上传、删除或导出模型。
- 创建或删除笔记本运行时模板。
- 分配、删除、启动或升级笔记本运行时。
- 创建、删除或更新模型监控。
- 创建或删除模型监控作业。

## AutoML 模型配额

以下配额适用于指定项目和地区的每种数据类型和目标。例如，在特定项目和区域中，您可以部署 10 个 AutoML Image 图片分类模型和 10 个 AutoML Image 图片对象检测模型，总共部署 20 个部署的模型。

### 图片

### 分类

| 配额 | 值 |
| --- | --- |
| 并发训练作业数 | 5 |
| 使用 Explainable AI 的并发训练作业数 | 2 |
| 并发批量推理作业数 | 5 |
| 并发模型部署作业数 | 5 |
| 并发模型取消部署作业数 | 5 |
| 部署的模型数 | 10 |

### 对象检测

| 配额 | 值 |
| --- | --- |
| 并发训练作业数 | 5 |
| 并发批量推理作业数 | 5 |
| 部署的模型数 | 10 |

### 表格

| 配额 | 值 |
| --- | --- |
| 并发训练作业数 | 5 |
| 并发批量推理作业数 | 5 |
| 部署的模型数 | 30 |

## Gemini Enterprise Agent Platform Model Registry

Gemini Enterprise Agent Platform Model Registry 支持的模型大小上限为 1 TB。

## AutoML 模型限制

以下限制适用于给定项目和区域的每种数据类型。例如，在特定项目和区域中，您最多可以在批量请求输入中包含 1,000,000 张图片。

### 图片

| 限制类型 | 值 |
| --- | --- |
| 图片文件大小 | 最大值：30 MB |
| 每个数据集的图片数 | 最大值：100 万 |
| 每个数据集的标签数 | 最小值：2 最大值：5000 |
| 每个标签的图片数 | 最小值：10 推荐值：1000 |
| 批量输入 CSV 文件大小 | 最大值：100 MB |
| 批量输入的图片数 | 最大值：100 万 |

### 表格

| 限制类型 | 值 |
| --- | --- |
| 大小上限 | 100 GB |
| 行数 | 1000 至 1 亿行 |
| 列数 | 2 至 1000 列 |
| 并发运行的数据集导入数量 | 5 次导入 |
| CSV 文件大小 | 上限：每个文件不超过 10 GB，总大小不超过 100 GB |

## 自定义训练模型配额

以下配额适用于给定项目和区域的 Gemini Enterprise Agent Platform 自定义训练模型。

> **注意**：CPU 或 GPU 的数量不计入 Compute Engine 配额。它们是单独计算的，不能一起使用。

### 培训

| 配额 | 值 |
| --- | --- |
| 并发自定义训练流水线数 | 2,000 |

| 每个区域用于训练的 N1 和 E2 CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 2,200 |
| `us-west2` | 20 |
| `us-west3` | 2,200 |
| `us-west4` | 20 |
| `us-central1` | 2,200 |
| `us-east1` | 2,200 |
| `us-east4` | 20 |
| `us-east5` | 450 |
| `us-south1` | 450 |
| `northamerica-northeast1` | 2,200 |
| `northamerica-northeast2` | 20 |
| `southamerica-east1` | 20 |
| `southamerica-west1` | 20 |
| `europe-west2` | 2,200 |
| `europe-west1` | 2,200 |
| `europe-west4` | 2,200 |
| `europe-west6` | 20 |
| `europe-west3` | 2,200 |
| `europe-north1` | 20 |
| `europe-central2` | 450 |
| `europe-west8` | 20 |
| `europe-west9` | 450 |
| `europe-southwest1` | 20 |
| `asia-south1` | 2,200 |
| `asia-south2` | 20 |
| `asia-southeast1` | 2,200 |
| `asia-southeast2` | 2,200 |
| `asia-east2` | 2,200 |
| `asia-east1` | 2,200 |
| `asia-northeast1` | 2,200 |
| `asia-northeast2` | 20 |
| `australia-southeast1` | 2,200 |
| `australia-southeast2` | 20 |
| `asia-northeast3` | 2,200 |
| `me-west1` | 450 |
| `me-central1` | 450 |
| `me-central2` | 450 |
| `europe-west12` | 450 |
| `africa-south1` | 450 |

| 每个地区用于训练的 N2 CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 20 |
| `us-west2` | 20 |
| `us-west3` | 20 |
| `us-west4` | 20 |
| `us-central1` | 450 |
| `us-east1` | 20 |
| `us-east4` | 20 |
| `us-east5` | 450 |
| `us-south1` | 20 |
| `northamerica-northeast1` | 20 |
| `northamerica-northeast2` | 20 |
| `southamerica-east1` | 20 |
| `southamerica-west1` | 20 |
| `europe-west2` | 20 |
| `europe-west1` | 20 |
| `europe-west4` | 450 |
| `europe-west6` | 20 |
| `europe-west3` | 20 |
| `europe-north1` | 20 |
| `europe-central2` | 20 |
| `europe-west8` | 20 |
| `europe-west9` | 450 |
| `europe-southwest1` | 20 |
| `asia-south1` | 20 |
| `asia-south2` | 20 |
| `asia-southeast1` | 20 |
| `asia-southeast2` | 20 |
| `asia-east2` | 20 |
| `asia-east1` | 450 |
| `asia-northeast1` | 20 |
| `asia-northeast2` | 20 |
| `australia-southeast1` | 20 |
| `australia-southeast2` | 20 |
| `asia-northeast3` | 20 |
| `me-west1` | 20 |
| `me-central1` | 450 |
| `me-central2` | 450 |
| `europe-west12` | 450 |
| `africa-south1` | 450 |

| 每个区域用于训练的 N2D CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 90 |
| `us-west2` | 180 |
| `us-west3` | 90 |
| `us-west4` | 180 |
| `us-central1` | 180 |
| `us-east1` | 180 |
| `us-east4` | 180 |
| `us-east5` | 180 |
| `us-south1` | 180 |
| `northamerica-northeast1` | 180 |
| `northamerica-northeast2` | 21 |
| `southamerica-east1` | 90 |
| `southamerica-west1` | 180 |
| `europe-west2` | 180 |
| `europe-west1` | 180 |
| `europe-west4` | 180 |
| `europe-west6` | 180 |
| `europe-west3` | 180 |
| `europe-north1` | 180 |
| `europe-central2` | 90 |
| `europe-west8` | 90 |
| `europe-west9` | 90 |
| `europe-southwest1` | 90 |
| `asia-south1` | 180 |
| `asia-south2` | 180 |
| `asia-southeast1` | 180 |
| `asia-southeast2` | 180 |
| `asia-east2` | 90 |
| `asia-east1` | 180 |
| `asia-northeast1` | 180 |
| `asia-northeast2` | 90 |
| `australia-southeast1` | 90 |
| `australia-southeast2` | 90 |
| `asia-northeast3` | 180 |
| `me-west1` | 90 |
| `me-central1` | 90 |
| `me-central2` | 21 |
| `europe-west12` | 90 |
| `africa-south1` | 21 |

| 每个区域用于训练的 N4 CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 20 |
| `us-west2` | 20 |
| `us-west3` | 20 |
| `us-west4` | 20 |
| `us-central1` | 450 |
| `us-east1` | 20 |
| `us-east4` | 20 |
| `us-east5` | 450 |
| `us-south1` | 20 |
| `northamerica-northeast1` | 20 |
| `northamerica-northeast2` | 20 |
| `southamerica-east1` | 20 |
| `southamerica-west1` | 450 |
| `europe-west2` | 20 |
| `europe-west1` | 20 |
| `europe-west4` | 450 |
| `europe-west6` | 20 |
| `europe-west3` | 20 |
| `europe-north1` | 450 |
| `europe-central2` | 20 |
| `europe-west8` | 450 |
| `europe-west9` | 450 |
| `europe-southwest1` | 450 |
| `asia-south1` | 20 |
| `asia-south2` | 20 |
| `asia-southeast1` | 20 |
| `asia-southeast2` | 20 |
| `asia-east2` | 20 |
| `asia-east1` | 450 |
| `asia-northeast1` | 20 |
| `asia-northeast2` | 180 |
| `australia-southeast1` | 20 |
| `australia-southeast2` | 450 |
| `asia-northeast3` | 20 |
| `me-west1` | 20 |
| `me-central1` | 450 |
| `me-central2` | 450 |
| `europe-west12` | 450 |
| `africa-south1` | 450 |

| 每个区域用于训练的 N4D CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 20 |
| `us-west2` | 20 |
| `us-west3` | 20 |
| `us-west4` | 20 |
| `us-central1` | 180 |
| `us-east1` | 20 |
| `us-east4` | 20 |
| `us-east5` | 450 |
| `us-south1` | 20 |
| `northamerica-northeast1` | 20 |
| `northamerica-northeast2` | 20 |
| `southamerica-east1` | 20 |
| `southamerica-west1` | 450 |
| `europe-west2` | 20 |
| `europe-west1` | 20 |
| `europe-west4` | 450 |
| `europe-west6` | 20 |
| `europe-west3` | 20 |
| `europe-north1` | 450 |
| `europe-central2` | 20 |
| `europe-west8` | 450 |
| `europe-west9` | 450 |
| `europe-southwest1` | 450 |
| `asia-south1` | 20 |
| `asia-south2` | 20 |
| `asia-southeast1` | 20 |
| `asia-southeast2` | 20 |
| `asia-east2` | 20 |
| `asia-east1` | 450 |
| `asia-northeast1` | 20 |
| `asia-northeast2` | 180 |
| `australia-southeast1` | 20 |
| `australia-southeast2` | 450 |
| `asia-northeast3` | 20 |
| `me-west1` | 20 |
| `me-central1` | 450 |
| `me-central2` | 450 |
| `europe-west12` | 450 |
| `africa-south1` | 450 |

| 每个区域用于训练的 M1 CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 0 |
| `us-west2` | 0 |
| `us-west3` | 0 |
| `us-west4` | 0 |
| `us-central1` | 0 |
| `us-east1` | 0 |
| `us-east4` | 0 |
| `us-east5` | 0 |
| `us-south1` | 0 |
| `northamerica-northeast1` | 0 |
| `northamerica-northeast2` | 0 |
| `southamerica-east1` | 0 |
| `southamerica-west1` | 0 |
| `europe-west2` | 0 |
| `europe-west1` | 0 |
| `europe-west4` | 0 |
| `europe-west6` | 0 |
| `europe-west3` | 0 |
| `europe-north1` | 0 |
| `europe-central2` | 0 |
| `europe-west8` | 0 |
| `europe-west9` | 0 |
| `europe-southwest1` | 0 |
| `asia-south1` | 0 |
| `asia-south2` | 0 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 0 |
| `asia-east2` | 0 |
| `asia-east1` | 0 |
| `asia-northeast1` | 0 |
| `asia-northeast2` | 0 |
| `australia-southeast1` | 0 |
| `australia-southeast2` | 0 |
| `asia-northeast3` | 0 |
| `me-west1` | 0 |
| `me-central1` | 0 |
| `me-central2` | 0 |
| `europe-west12` | 0 |
| `africa-south1` | 0 |

| 每个地区用于训练的 C2 CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 20 |
| `us-west2` | 20 |
| `us-west3` | 20 |
| `us-west4` | 20 |
| `us-central1` | 450 |
| `us-east1` | 20 |
| `us-east4` | 20 |
| `us-east5` | 450 |
| `us-south1` | 20 |
| `northamerica-northeast1` | 20 |
| `northamerica-northeast2` | 20 |
| `southamerica-east1` | 20 |
| `southamerica-west1` | 20 |
| `europe-west2` | 20 |
| `europe-west1` | 20 |
| `europe-west4` | 450 |
| `europe-west6` | 20 |
| `europe-west3` | 20 |
| `europe-north1` | 20 |
| `europe-central2` | 20 |
| `europe-west8` | 20 |
| `europe-west9` | 450 |
| `europe-southwest1` | 20 |
| `asia-south1` | 20 |
| `asia-south2` | 20 |
| `asia-southeast1` | 20 |
| `asia-southeast2` | 20 |
| `asia-east2` | 20 |
| `asia-east1` | 450 |
| `asia-northeast1` | 20 |
| `asia-northeast2` | 20 |
| `australia-southeast1` | 20 |
| `australia-southeast2` | 20 |
| `asia-northeast3` | 20 |
| `me-west1` | 20 |
| `me-central1` | 20 |
| `me-central2` | 20 |
| `europe-west12` | 20 |
| `africa-south1` | 20 |

| 每个区域用于训练的 C3 CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 21 |
| `us-west2` | 21 |
| `us-west3` | 21 |
| `us-west4` | 21 |
| `us-central1` | 21 |
| `us-east1` | 21 |
| `us-east4` | 21 |
| `us-east5` | 21 |
| `us-south1` | 21 |
| `northamerica-northeast1` | 21 |
| `northamerica-northeast2` | 21 |
| `southamerica-east1` | 21 |
| `southamerica-west1` | 21 |
| `europe-west2` | 21 |
| `europe-west1` | 21 |
| `europe-west4` | 21 |
| `europe-west6` | 21 |
| `europe-west3` | 21 |
| `europe-north1` | 21 |
| `europe-central2` | 21 |
| `europe-west8` | 21 |
| `europe-west9` | 21 |
| `europe-southwest1` | 21 |
| `asia-south1` | 21 |
| `asia-south2` | 21 |
| `asia-southeast1` | 21 |
| `asia-southeast2` | 21 |
| `asia-east2` | 21 |
| `asia-east1` | 21 |
| `asia-northeast1` | 21 |
| `asia-northeast2` | 21 |
| `australia-southeast1` | 21 |
| `australia-southeast2` | 21 |
| `asia-northeast3` | 21 |
| `me-west1` | 21 |
| `me-central1` | 21 |
| `me-central2` | 21 |
| `europe-west12` | 21 |
| `africa-south1` | 21 |

| 每个区域用于训练的 C4 CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 0 |
| `us-west2` | 21 |
| `us-west3` | 21 |
| `us-west4` | 21 |
| `us-central1` | 21 |
| `us-east1` | 21 |
| `us-east4` | 21 |
| `us-east5` | 21 |
| `us-south1` | 21 |
| `northamerica-northeast1` | 21 |
| `northamerica-northeast2` | 21 |
| `southamerica-east1` | 21 |
| `southamerica-west1` | 21 |
| `europe-west2` | 21 |
| `europe-west1` | 21 |
| `europe-west4` | 21 |
| `europe-west6` | 21 |
| `europe-west3` | 21 |
| `europe-north1` | 21 |
| `europe-central2` | 21 |
| `europe-west8` | 21 |
| `europe-west9` | 21 |
| `europe-southwest1` | 21 |
| `asia-south1` | 21 |
| `asia-south2` | 21 |
| `asia-southeast1` | 21 |
| `asia-southeast2` | 21 |
| `asia-east2` | 21 |
| `asia-east1` | 21 |
| `asia-northeast1` | 21 |
| `asia-northeast2` | 21 |
| `australia-southeast1` | 21 |
| `australia-southeast2` | 21 |
| `asia-northeast3` | 21 |
| `me-west1` | 21 |
| `me-central1` | 21 |
| `me-central2` | 21 |
| `europe-west12` | 21 |
| `africa-south1` | 21 |

| 每个区域用于训练的 C4D CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 0 |
| `us-west2` | 21 |
| `us-west3` | 21 |
| `us-west4` | 21 |
| `us-central1` | 21 |
| `us-east1` | 21 |
| `us-east4` | 21 |
| `us-east5` | 21 |
| `us-south1` | 21 |
| `northamerica-northeast1` | 21 |
| `northamerica-northeast2` | 21 |
| `southamerica-east1` | 21 |
| `southamerica-west1` | 21 |
| `europe-west2` | 21 |
| `europe-west1` | 21 |
| `europe-west4` | 21 |
| `europe-west6` | 21 |
| `europe-west3` | 21 |
| `europe-north1` | 21 |
| `europe-central2` | 21 |
| `europe-west8` | 21 |
| `europe-west9` | 21 |
| `europe-southwest1` | 21 |
| `asia-south1` | 21 |
| `asia-south2` | 21 |
| `asia-southeast1` | 21 |
| `asia-southeast2` | 21 |
| `asia-east2` | 21 |
| `asia-east1` | 21 |
| `asia-northeast1` | 21 |
| `asia-northeast2` | 21 |
| `australia-southeast1` | 21 |
| `australia-southeast2` | 21 |
| `asia-northeast3` | 21 |
| `me-west1` | 21 |
| `me-central1` | 21 |
| `me-central2` | 21 |
| `europe-west12` | 21 |
| `africa-south1` | 21 |

| 每个地区用于训练的 A2 CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 无限制 |
| `us-east1` | 无限制 |
| `us-east4` | 无限制 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 无限制 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 无限制 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 无限制 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个地区用于训练的并发 A3 CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 无限制 |
| `us-west2` | 无限制 |
| `us-west3` | 无限制 |
| `us-west4` | 无限制 |
| `us-central1` | 无限制 |
| `us-east1` | 无限制 |
| `us-east4` | 无限制 |
| `us-east5` | 无限制 |
| `us-south1` | 无限制 |
| `northamerica-northeast1` | 无限制 |
| `northamerica-northeast2` | 无限制 |
| `southamerica-east1` | 无限制 |
| `southamerica-west1` | 无限制 |
| `europe-west2` | 无限制 |
| `europe-west1` | 无限制 |
| `europe-west4` | 无限制 |
| `europe-west6` | 无限制 |
| `europe-west3` | 无限制 |
| `europe-north1` | 无限制 |
| `europe-central2` | 无限制 |
| `europe-west8` | 无限制 |
| `europe-west9` | 无限制 |
| `europe-southwest1` | 无限制 |
| `asia-south1` | 无限制 |
| `asia-south2` | 无限制 |
| `asia-southeast1` | 无限制 |
| `asia-southeast2` | 无限制 |
| `asia-east2` | 无限制 |
| `asia-east1` | 无限制 |
| `asia-northeast1` | 无限制 |
| `asia-northeast2` | 无限制 |
| `australia-southeast1` | 无限制 |
| `australia-southeast2` | 无限制 |
| `asia-northeast3` | 无限制 |
| `me-west1` | 无限制 |
| `me-central1` | 无限制 |
| `me-central2` | 无限制 |
| `europe-west12` | 无限制 |
| `africa-south1` | 无限制 |

| 每个区域用于训练的并发 H200 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 0 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 8 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 0 |
| `europe-west4` | 不可用 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 8 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个地区用于训练的 P4 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 6 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 6 |
| `us-east1` | 不可用 |
| `us-east4` | 1 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 6 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 6 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 6 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 6 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个地区用于训练的 T4 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 2 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 12 |
| `us-east1` | 2 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 6 |
| `europe-west1` | 不可用 |
| `europe-west4` | 2 |
| `europe-west6` | 不可用 |
| `europe-west3` | 0 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 6 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 1 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 6 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 1 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个地区用于训练的 L4 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 0 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 0 |
| `us-east4` | 0 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 0 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 0 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 0 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 0 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 0 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于训练的 RTX PRO 6000 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 0 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 0 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 0 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 0 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

> **注意：**NVIDIA P100 GPU 将于 2026 年 9 月 15 日停止提供支持。如需了解详情，请参阅 [NVIDIA P100 停止提供支持](https://docs.cloud.google.com/compute/docs/eol/p100-eos?hl=zh-cn)。

| 每个地区用于训练的 P100 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 30 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 56 |
| `us-east1` | 30 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 30 |
| `europe-west4` | 不可用 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 30 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 6 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个地区用于训练的 V100 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 6 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 6 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 6 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 6 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个地区用于训练的 A100 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 8 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 8 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 8 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于训练的并发 A100 80 GB GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 0 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 0 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

如需了解详情，请参阅[查看和管理配额](https://docs.cloud.google.com/docs/quotas/view-manage?hl=zh-cn#managing_your_quota_console)。

| 每个地区用于训练的 H100 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 0 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 0 |
| `us-east5` | 0 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 0 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 0 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于训练的并发 B200 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 0 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 0 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 0 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 不可用 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于训练的并发 GB200 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 不可用 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于训练的并发 H100 Mega GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 0 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 0 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 0 |
| `us-east5` | 0 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 0 |
| `europe-west4` | 0 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 0 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 0 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

如需了解详情，请参阅[查看和管理配额](https://docs.cloud.google.com/docs/quotas/view-manage?hl=zh-cn#managing_your_quota_console)。

| 每个区域用于训练的 TPU V2 核心数 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 0 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 0 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于训练的 TPU V2 pod 核心数 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 不可用 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 不可用 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于训练的 TPU V3 核心数 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 0 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 0 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于训练的 TPU V3 pod 核心数 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 不可用 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 不可用 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于训练的 TPU7x 芯片数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 不可用 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个地区训练期间的 HDD 用量 (GB) |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 180,000 |
| `us-west2` | 3,600 |
| `us-west3` | 180,000 |
| `us-west4` | 3,600 |
| `us-central1` | 180,000 |
| `us-east1` | 180,000 |
| `us-east4` | 3,600 |
| `us-east5` | 3,600 |
| `us-south1` | 180,000 |
| `northamerica-northeast1` | 180,000 |
| `northamerica-northeast2` | 3,600 |
| `southamerica-east1` | 3,600 |
| `southamerica-west1` | 3,600 |
| `europe-west2` | 180,000 |
| `europe-west1` | 180,000 |
| `europe-west4` | 180,000 |
| `europe-west6` | 3,600 |
| `europe-west3` | 180,000 |
| `europe-north1` | 3,600 |
| `europe-central2` | 180,000 |
| `europe-west8` | 3,600 |
| `europe-west9` | 180,000 |
| `europe-southwest1` | 3,600 |
| `asia-south1` | 180,000 |
| `asia-south2` | 3,600 |
| `asia-southeast1` | 180,000 |
| `asia-southeast2` | 180,000 |
| `asia-east2` | 180,000 |
| `asia-east1` | 180,000 |
| `asia-northeast1` | 180,000 |
| `asia-northeast2` | 3,600 |
| `australia-southeast1` | 180,000 |
| `australia-southeast2` | 3,600 |
| `asia-northeast3` | 180,000 |
| `me-west1` | 180,000 |
| `me-central1` | 3,600 |
| `me-central2` | 3,600 |
| `europe-west12` | 3,600 |
| `africa-south1` | 3,600 |

| 每个地区训练期间的 SSD 用量 (GB) |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 75,000 |
| `us-west2` | 450 |
| `us-west3` | 75,000 |
| `us-west4` | 450 |
| `us-central1` | 75,000 |
| `us-east1` | 75,000 |
| `us-east4` | 450 |
| `us-east5` | 450 |
| `us-south1` | 75,000 |
| `northamerica-northeast1` | 75,000 |
| `northamerica-northeast2` | 450 |
| `southamerica-east1` | 450 |
| `southamerica-west1` | 450 |
| `europe-west2` | 75,000 |
| `europe-west1` | 75,000 |
| `europe-west4` | 75,000 |
| `europe-west6` | 450 |
| `europe-west3` | 75,000 |
| `europe-north1` | 450 |
| `europe-central2` | 75,000 |
| `europe-west8` | 450 |
| `europe-west9` | 75,000 |
| `europe-southwest1` | 450 |
| `asia-south1` | 75,000 |
| `asia-south2` | 450 |
| `asia-southeast1` | 75,000 |
| `asia-southeast2` | 75,000 |
| `asia-east2` | 75,000 |
| `asia-east1` | 75,000 |
| `asia-northeast1` | 75,000 |
| `asia-northeast2` | 450 |
| `australia-southeast1` | 75,000 |
| `australia-southeast2` | 450 |
| `asia-northeast3` | 75,000 |
| `me-west1` | 75,000 |
| `me-central1` | 450 |
| `me-central2` | 450 |
| `europe-west12` | 450 |
| `africa-south1` | 450 |

| 每个区域训练期间的 Hyperdisk Balanced 用量 (GB) |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 75,000 |
| `us-west2` | 450 |
| `us-west3` | 450 |
| `us-west4` | 450 |
| `us-central1` | 75,000 |
| `us-east1` | 450 |
| `us-east4` | 75,000 |
| `us-east5` | 450 |
| `us-south1` | 75,000 |
| `northamerica-northeast1` | 450 |
| `northamerica-northeast2` | 450 |
| `southamerica-east1` | 450 |
| `southamerica-west1` | 450 |
| `europe-west2` | 450 |
| `europe-west1` | 75,000 |
| `europe-west4` | 75,000 |
| `europe-west6` | 450 |
| `europe-west3` | 450 |
| `europe-north1` | 450 |
| `europe-central2` | 450 |
| `europe-west8` | 450 |
| `europe-west9` | 450 |
| `europe-southwest1` | 450 |
| `asia-south1` | 75,000 |
| `asia-south2` | 450 |
| `asia-southeast1` | 450 |
| `asia-southeast2` | 450 |
| `asia-east2` | 450 |
| `asia-east1` | 450 |
| `asia-northeast1` | 450 |
| `asia-northeast2` | 450 |
| `australia-southeast1` | 450 |
| `australia-southeast2` | 450 |
| `asia-northeast3` | 450 |
| `me-west1` | 450 |
| `me-central1` | 450 |
| `me-central2` | 450 |
| `europe-west12` | 450 |
| `africa-south1` | 450 |

### 服务

| 配额 | 值 |
| --- | --- |
| 已部署的自定义模型副本数量 | 100 |

| 每个区域用于服务的 CPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 2,200 |
| `us-west2` | 2,200 |
| `us-west3` | 2,200 |
| `us-west4` | 16 |
| `us-central1` | 2,200 |
| `us-east1` | 2,200 |
| `us-east4` | 2,200 |
| `us-east5` | 16 |
| `us-south1` | 450 |
| `northamerica-northeast1` | 2,200 |
| `northamerica-northeast2` | 450 |
| `southamerica-east1` | 2,200 |
| `southamerica-west1` | 450 |
| `europe-west2` | 2,200 |
| `europe-west1` | 2,200 |
| `europe-west4` | 2,200 |
| `europe-west6` | 2,200 |
| `europe-west3` | 2,200 |
| `europe-north1` | 16 |
| `europe-central2` | 450 |
| `europe-west8` | 16 |
| `europe-west9` | 16 |
| `europe-southwest1` | 16 |
| `asia-south1` | 2,200 |
| `asia-south2` | 16 |
| `asia-southeast1` | 2,200 |
| `asia-southeast2` | 2,200 |
| `asia-east2` | 2,200 |
| `asia-east1` | 2,200 |
| `asia-northeast1` | 2,200 |
| `asia-northeast2` | 16 |
| `australia-southeast1` | 2,200 |
| `australia-southeast2` | 16 |
| `asia-northeast3` | 2,200 |
| `me-west1` | 450 |
| `me-central1` | 16 |
| `me-central2` | 16 |
| `europe-west12` | 16 |
| `africa-south1` | 16 |

| 每个区域用于服务的并发 H200 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 0 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 0 |
| `us-east5` | 不可用 |
| `us-south1` | 8 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 0 |
| `europe-west4` | 不可用 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 8 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

> **注意：**NVIDIA P100 GPU 将于 2026 年 9 月 15 日停止提供支持。如需了解详情，请参阅 [NVIDIA P100 停止提供支持](https://docs.cloud.google.com/compute/docs/eol/p100-eos?hl=zh-cn)。

| 每个地区用于服务的 P100 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 30 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 56 |
| `us-east1` | 30 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 30 |
| `europe-west4` | 不可用 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 30 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个地区用于服务的 P4 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 6 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 6 |
| `us-east1` | 不可用 |
| `us-east4` | 6 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 6 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 6 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 6 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 6 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个地区用于服务的 T4 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 12 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 12 |
| `us-east1` | 12 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 12 |
| `europe-west1` | 不可用 |
| `europe-west4` | 12 |
| `europe-west6` | 不可用 |
| `europe-west3` | 0 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 6 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 6 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 12 |
| `asia-east1` | 6 |
| `asia-northeast1` | 6 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 6 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于服务的 L4 GPU 的数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 28 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 28 |
| `us-east1` | 28 |
| `us-east4` | 28 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 28 |
| `europe-west1` | 28 |
| `europe-west4` | 28 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 28 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 28 |
| `asia-northeast1` | 28 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个地区用于服务的 V100 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 6 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 6 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 6 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于服务的 A100 GPU 的数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 14 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 14 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 14 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 14 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 14 |
| `me-west1` | 1 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于服务的 A100 80GB GPU 的数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 1 |
| `us-east1` | 不可用 |
| `us-east4` | 1 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 1 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 1 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于服务的并发 B200 GPU 的数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 不可用 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于服务的并发 GB200 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 不可用 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于服务的 H100 GPU 的数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 8 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 16 |
| `us-east1` | 不可用 |
| `us-east4` | 0 |
| `us-east5` | 16 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 16 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 16 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于服务的 H100 Mega GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 0 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 0 |
| `us-central1` | 0 |
| `us-east1` | 不可用 |
| `us-east4` | 0 |
| `us-east5` | 0 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 0 |
| `europe-west4` | 0 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 0 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 0 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于服务的 RTX Pro 6000 GPU 数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 0 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 8 |
| `us-east1` | 8 |
| `us-east4` | 0 |
| `us-east5` | 不可用 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 0 |
| `europe-west4` | 8 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 0 |
| `asia-southeast1` | 8 |
| `asia-southeast2` | 8 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于服务的 v5e TPU 芯片数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 4 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 0 |
| `us-central1` | 32 |
| `us-east1` | 不可用 |
| `us-east4` | 不可用 |
| `us-east5` | 不可用 |
| `us-south1` | 32 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 32 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 32 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 不可用 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

| 每个区域用于服务的 v6e TPU 芯片数量 |  |
| --- | --- |
| 区域 | 值 |
| `us-west1` | 不可用 |
| `us-west2` | 不可用 |
| `us-west3` | 不可用 |
| `us-west4` | 不可用 |
| `us-central1` | 不可用 |
| `us-east1` | 0 |
| `us-east4` | 不可用 |
| `us-east5` | 0 |
| `us-south1` | 不可用 |
| `northamerica-northeast1` | 不可用 |
| `northamerica-northeast2` | 不可用 |
| `southamerica-east1` | 不可用 |
| `southamerica-west1` | 不可用 |
| `europe-west2` | 不可用 |
| `europe-west1` | 不可用 |
| `europe-west4` | 8 |
| `europe-west6` | 不可用 |
| `europe-west3` | 不可用 |
| `europe-north1` | 不可用 |
| `europe-central2` | 不可用 |
| `europe-west8` | 不可用 |
| `europe-west9` | 不可用 |
| `europe-southwest1` | 不可用 |
| `asia-south1` | 不可用 |
| `asia-south2` | 不可用 |
| `asia-southeast1` | 不可用 |
| `asia-southeast2` | 不可用 |
| `asia-east2` | 不可用 |
| `asia-east1` | 不可用 |
| `asia-northeast1` | 0 |
| `asia-northeast2` | 不可用 |
| `australia-southeast1` | 不可用 |
| `australia-southeast2` | 不可用 |
| `asia-northeast3` | 不可用 |
| `me-west1` | 不可用 |
| `me-central1` | 不可用 |
| `me-central2` | 不可用 |
| `europe-west12` | 不可用 |
| `africa-south1` | 不可用 |

## 自定义训练模型限制

以下限制适用于给定项目和区域的 Gemini Enterprise Agent Platform 自定义训练模型。

### 服务

| 限制 | 值 |
| --- | --- |
| 每个项目的副本数量 | 200 |
| 每个集群的容器数量 | 25,000 |

## Vertex AI Feature Store

本部分列出了以下各项的配额和限制：

- [Vertex AI Feature Store](../index.md#feature_store)
- [Vertex AI Feature Store（旧版）](../index.md#featurestore_legacy)

### Vertex AI Feature Store

以下配额适用于给定项目和区域。例如，在单个项目中，您可以在 `us-central1` 中有 200 个在线传送节点，在 `us-east4` 中又有 50 个节点。

| 配额 | 值 |
| --- | --- |
| 每分钟的在线传送请求数 | 300,000 |
| `FeatureOnlineStore` 实例数上限 | 10 |
| 每分钟的搜索请求数上限 | 6,000,000 |
| 项目中所有优化的 `FeatureOnlineStore` 实例中的在线传送节点数上限 | 80 |
| 所有 `FeatureOnlineStore` 实例中的 `FeatureView` 实例数上限 | 30 |

Vertex AI Feature Store 还存在以下限制。您不能申请提高下表中的任何限额：

| 限制 | 值 |
| --- | --- |
| 项目和位置中的 `FeatureGroup` 资源数上限 | 250 |
| `FeatureGroup` 中的 `Feature` 资源数上限 | 10,000 |
| 每个实体的特征数据大小上限 | 5 MB |
| 每个在线传送请求的实体 ID 数(`FetchFeatureValues`) | 1 |
| 实体 ID 的长度上限 | 4,076 个字符 |
| 一个优化的在线传送（[已弃用](featurestore/latest/online-serving-types.md#optimized_serving)）节点的存储空间上限 | 200 GB |

### Vertex AI Feature Store（旧版）

以下配额适用于给定项目和区域。例如，在单个项目中，您可以在 `us-central1` 中有 75 个并发批量作业，在 `europe-west4` 中又有 75 个作业。

| 配额 | 值 |
| --- | --- |
| 每分钟的在线传送请求数 | 300,000 |
| 每分钟流式注入请求数 | 60000 |
| 每分钟流式注入写入吞吐量 | 1.2 GB |
| 每分钟的特征创建请求数 | 100 |
| 所有特征存储区的在线传送节点数 | 30 |
| 并发批量作业数（注入、服务和删除特征值的总和） | 75 |
| 删除特征值的并发请求 | 1 |
| 所有特征存储区的实体类型数 | 75 |

Vertex AI Feature Store（旧版）还存在以下限制。您不能申请提高下表中的任何限额：

| 限制 | 值 |
| --- | --- |
| 一个在线传送节点的存储空间上限 | 5 TB |
| 离线存储区中的数据总量 | 无限制 |
| 每个实体类型的特征数 | 5,000 |
| 每个区域每个项目每天创建、更新和删除的特征存储区请求数 | 500 |
| 对于流式注入，每个请求的大小 | 1 MB |
| 对于流式读取，每个请求可以包含的实体数 | 100 |
| 对于批量导入，每个请求可以包含的文件数 | 5,000（对于 Avro）或 500（对于 CSV） |
| 对于批量传送和导出，您可以请求的特征数量 | 5,000 |
| 对于批量注入和流式注入，可注入特征数据的最早时间戳 | 从当前日期算起 4,000 天 |

Vertex AI Feature Store（旧版）中的数据保留限制使用以下默认值（您可以替换该默认值）：

| 数据保留默认值 | 默认值 |
| --- | --- |
| 离线存储区中的数据保留（值被删除后的最早特征值时间戳） | 4,000 天，从当前日期算起 |
| 在线存储区中的数据保留（值被删除后的最早特征值时间戳） | 4,000 天，从当前日期算起 |

您可以通过以下方式替换数据保留限制：

- 如需替换在线存储区的数据保留限制，请在创建或更新特征存储区时设置 `online_storage_ttl_days` 参数。
- 如需替换离线存储区的数据保留限制，请在创建或更新实体类型时设置 `offline_storage_ttl_days` 参数。

> **注意**：Vertex AI Feature Store（旧版）使用 BigQuery 中的列分区表。您的项目每天最多可以对 BigQuery 中的列分区表进行 30,000 次分区修改。如果您超出此限制，Gemini Enterprise Agent Platform 会返回错误。如需详细了解此错误，请参阅[列分区表的分区修改次数配额错误](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas?hl=zh-cn#ts-number-column-partition-quota)。
> [详细了解 BigQuery 分区表的限制。](https://docs.cloud.google.com/bigquery/quotas?hl=zh-cn#partitioned_tables)

## Vector Search

以下配额适用于每个区域中给定项目的 Vector Search。

| 配额 | 值 |
| --- | --- |
| 并发索引创建操作数 | 5 |
| 并发索引更新操作数 | 5 |
| 已部署的索引节点的数量 | 50 |
| 已部署的索引 N2D 节点数 | 5 |
| 索引数 | 100 |
| 每分钟流式更新请求数 | 6000 |
| 每分钟流式更新吞吐量（以 KB 为单位） | 120,000 |

## Vertex ML Metadata

以下限制适用于每个区域中给定项目的 Vertex ML Metadata。

| 限制 | 值 |
| --- | --- |
| 资源中元数据字段的序列化大小上限 | 204,800 字节 |
| 元数据架构的序列化大小上限 | 204,800 字节 |

## Gemini Enterprise Agent Platform 流水线

以下配额和限制适用于每个区域中给定项目的 Gemini Enterprise Agent Platform 流水线。

| 配额 | 值 |
| --- | --- |
| 并行运行的流水线任务数* | 600 |
| 并发流水线运行数* | 300 |

* 超出此限制的流水线运行和任务请求会排入队列，直到资源可用。

智能体平台流水线具有以下限制。请注意，与配额不同，您不能申请提高上限。

| 限制 | 值 |
| --- | --- |
| 每个作业的流水线任务数 | 10,000 |
| 每个流水线任务的输入和输出工件数 | 100 |
| 每个流水线作业的输入和输出工件数 | 10,000 |
| 每个流水线任务的包含输出参数和工件的 JSON 载荷的大小上限 | 131,072 字节 |
| 流水线任务的最长运行时间** | 7 天 |

* 如果运行的流水线任务数超出此限制，系统会取消这些任务。

## Colab Enterprise 配额和限制

Colab Enterprise 配额和限制会单独列出。请参阅 [Colab Enterprise 配额和限制](https://docs.cloud.google.com/colab/docs/quotas?hl=zh-cn)。

## 按区域和模型的配额

### 在 Google Cloud 控制台中查看和修改配额

> **注意：**在开始之前，请确保您已为项目[启用 Agent Platform API](start/cloud-environment.md)。如果该 API 未启用，则不会显示 Agent Platform 配额。

如需在 Google Cloud 控制台中查看和修改配额，请执行以下操作：

1. 前往**配额和系统限制**页面。
2. 如需调整配额，请在**过滤条件**中复制和粘贴属性 `aiplatform.googleapis.com/generate_content_requests_per_minute_per_project_per_base_model`。按 **Enter** 键。
3. 点击行末的三个点，然后选择**修改配额**。
4. 在窗格中输入新的配额值，然后点击**提交请求**。

### 按区域和模型查看每分钟请求数 (RPM) 配额

默认情况下，2.0 及更高版本的 Gemini 模型使用[标准随用随付](../models/standard-paygo.md)。

下表列出了每种模型的每分钟请求数。除非另有说明，否则所有区域的配额都相同。

| 基本模型 | 每分钟请求数 |
| --- | --- |
| base_model : gemini-2.0-flash-001 | 请参阅[标准 PayGo](../models/standard-paygo.md)。 |
| base_model : gemini-2.0-flash-lite-001 | 请参阅[标准 PayGo](../models/standard-paygo.md)。 |
| base_model：imagegeneration | 100 |
| base_model：imagetext | 500 |
| base_model：multimodalembedding | 120 |
| base_model：textembedding-gecko | 1500 |
| base_model : gemini-embedding | 100000 |
| base_model：videotext | 爱荷华 (us-central1)：120 所有其他区域：不适用 |

### 增加配额

如果要增加 Agent Platform 的任何配额，您可以使用 Google Cloud 控制台申请增加配额。

## RAG 引擎配额

> **预览**
>
>
>
>
> 某些 RAG 功能是预览版，必须遵守 [Google Cloud 服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“非正式版产品使用条款”。正式发布前产品和功能“按原样”提供，可能支持有限，并且对正式发布前产品和功能的更改可能与其他正式发布前版本不兼容。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)。使用 Gemini Enterprise Agent Platform 上的 Gemini API 即表示您同意生成式 AI 预览版[条款及条件](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)（“预览版条款”）。

对于使用 RAG 引擎执行检索增强生成 (RAG) 的每项服务，以下配额适用，配额以每分钟请求数 (RPM) 为单位进行计量。

| 服务 | 配额 | 指标 |
| --- | --- | --- |
| RAG 引擎数据管理 API | 60 RPM | `VertexRagDataService requests per minute per region` |
| `RetrievalContexts` API | 600 RPM | `VertexRagService retrieve requests per minute per region` |
| `base_model: textembedding-gecko` | 1,500 RPM | `Online prediction requests per base model per minute per region per base_model` 您可以指定其他过滤条件，即 `base_model: textembedding-gecko` |

适用的限制如下：

| 服务 | 限制 | 指标 |
| --- | --- | --- |
| 并发 `ImportRagFiles` 请求数 | 3 RPM | `VertexRagService concurrent import requests per region` |
| 每个 `ImportRagFiles` 请求的文件数上限 | 10,000 | `VertexRagService import rag files requests per region` |

| 服务 | 配额 | 指标 |
| --- | --- | --- |
| `AsyncRetrieveContexts` API | 60 RPM | `VertexRagService async retrieval requests per minute per region` |
| `AskContexts` API | 60 RPM | `VertexRagService ask contexts requests per minute per region` |

## 批量请求

批量推理作业的配额和限制在所有区域中都是相同的。

### Gemini 模型的并发批量推理作业限制

Gemini 模型的批量推理没有预定义的配额限制。相反，批量服务提供对大型共享资源池的访问权限，并根据模型在所有客户中的实时可用性和需求动态分配资源。
当更多客户处于活跃状态并使模型容量达到饱和时，您的批量请求可能会因容量不足而排队。

### 非 Gemini 模型的并发批量推理作业配额

下表列出了并发批量推理作业数的配额，这些配额不适用于 Gemini 模型：

| **配额** | **值** |
| --- | --- |
| `aiplatform.googleapis.com/textembedding_gecko_concurrent_batch_prediction_jobs` | 4 |

如果提交的任务数量超过分配的配额，则会将任务放入队列中，并在配额容量可用时进行处理。

## 自定义训练模型配额

以下配额适用于给定项目和区域的 Agent Platform 调优模型：

| **配额** | **值** |
| --- | --- |
| 每个区域的受限图片训练 TPU V3 pod 核心数 *受支持的区域 - europe-west4 | 64 |
| 每个区域的受限图片训练 Nvidia A100 80GB GPU *受支持的区域 - us-central1 * 受支持的区域 - us-east4 | 8 2 |

* 在特定区域中，调优场景具有加速器预留。支持调优配额，并且必须在特定区域中申请。

## 嵌入限制

`gemini-embedding-001` 和 `gemini-embedding-2` 的请求受全球配额限制。

| 基本模型 | 配额 | 指标 |
| --- | --- | --- |
| base_model: gemini-embedding | 1 亿次 | `aiplatform.googleapis.com/global_embed_content_input_tokens_per_minute_per_base_model` |
| base_model: gemini-embedding | 10 万 | `aiplatform.googleapis.com/global_embed_content_requests_per_minute_per_base_model` |
| base_model: gemini-embedding-2 | 200,000,000 | `aiplatform.googleapis.com/global_embed_content_input_tokens_per_minute_per_base_model` |
| base_model: gemini-embedding-2 | 60000 | `aiplatform.googleapis.com/global_embed_content_requests_per_minute_per_base_model` |

使用 `predict` API 发出的 `gemini-embedding-001` 请求也受以下配额限制：

| 基本模型 | 配额 | 指标 |
| --- | --- | --- |
| base_model：不适用 | 30000 | `aiplatform.googleapis.com/online_prediction_requests` |

## Gen AI Evaluation Service 服务配额

Gen AI Evaluation Service 使用 Gemini 2.5 Flash 作为基于模型的指标的默认评判模型。

对基于模型的指标的单个评估请求可能会导致对 Gen AI Evaluation Service 发出多个底层请求。每个模型的用量在组织级层计算，这意味着定向到评判模型进行模型推理和基于模型的评估的任何请求都会计入模型的用量。下表显示了 Gen AI Evaluation Service 和底层评判模型的配额：

| **请求配额** | **默认配额** |
| --- | --- |
| 每分钟的 Gen AI Evaluation Service 请求数 | 每个区域中每个项目 1,000 个请求 |
| Gemini 吞吐量 | 取决于模型和[使用选项](../models/standard-paygo.md) |
| 并发评估运行作业 | 每个项目在每个区域中可以有 20 个并发评估运行作业 |

如果您在使用 Gen AI Evaluation Service 时收到与配额相关的错误，则可能需要提交配额增加请求。如需了解详情，请参阅[查看和管理配额](https://docs.cloud.google.com/docs/quotas/view-manage?hl=zh-cn)。

| **限制** | **值** |
| --- | --- |
| Gen AI Evaluation Service 请求超时 | 60 秒 |

在新项目中首次使用 Gen AI Evaluation Service 时，您可能会遇到初始设置延迟，最长可达两分钟。如果第一个请求失败，请等待几分钟，然后重试。后续评估请求通常会在 60 秒内完成。

基于模型的指标的输入和输出词元数上限取决于用作评判模型的模型。如需查看模型列表，请参阅 [Google 模型](../models.md)。

## 流水线评估配额

如果您在使用[评估流水线服务](../models/side-by-side-eval.md)时收到与配额相关的错误，则可能需要提交配额增加请求。如需了解详情，请参阅[查看和管理配额](https://docs.cloud.google.com/docs/quotas/view-manage?hl=zh-cn)。评估流水线服务使用 Gemini Enterprise Agent Platform 流水线来运行 `PipelineJobs`。查看 [Gemini Enterprise Agent Platform 流水线的相关配额](../index.md#vertex-pipelines)。以下是一般配额建议：

| **服务** | **配额** | **建议** |
| --- | --- | --- |
| Agent Platform API | 每个区域的并发 LLM 批量预测作业数 | 逐点：1 * num_concurrent_pipelines 成对：2 * num_concurrent_pipelines |
| Agent Platform API | 每个区域每分钟的评估请求数 | 1000 * num_concurrent_pipelines |

此外，基于模型的指标的相关配额取决于您使用的评判模型：

| **Tasks** | **配额** | **基本模型** | **建议** |
| --- | --- | --- | --- |
| `summarization` `question_answering` | 每个 base_model 每个区域每分钟每个基本模型的在线预测请求数 | `text-bison` | 60 * num_concurrent_pipelines |

## 排查错误代码 429 问题

如需排查 429 错误，请参阅[错误代码 429](../models/deploy/error-code-429.md)。

## 增加配额

如要增加 Gemini Enterprise Agent Platform 的任何配额，您可以使用 Google Cloud 控制台申请增加配额。

> **注意**：请参阅[可用位置](general/locations.md#available-regions)和[区域注意事项](general/locations.md#region_considerations)，并仅在受支持的位置申请增加配额。

如需详细了解如何提交配额增加请求，请参阅[查看和管理配额](https://docs.cloud.google.com/docs/quotas/view-manage?hl=zh-cn)中的以下部分：

- [申请配额调整](https://docs.cloud.google.com/docs/quotas/help/request_increase?hl=zh-cn)

## 相关资源

- 详细了解 [Agent Platform 中的代理](../resources/agent-quotas.md)的配额和限制。
