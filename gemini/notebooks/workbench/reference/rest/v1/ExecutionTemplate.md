---
title: "ExecutionTemplate"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate?hl=zh-cn
---

笔记本执行工作负载的说明。

| JSON 表示法 |
| --- |
| ``` ScaleTier ``` |

| 字段 |  |
| --- | --- |
| `scaleTier(deprecated)` | `enum (ScaleTier)` > 此项已弃用！ 必需。用于执行笔记本的硬件的规模层级。已弃用，即将停用。因为目前仅支持 CUSTOM。 |
| `masterType` | `string` 指定用于训练作业的主工作器的虚拟机类型。如果 `scaleTier` 设置为 `CUSTOM`，您必须指定此字段。 您可以直接在此字段中使用特定的 Compute Engine 机器类型。系统支持以下类型： - `n1-standard-4` - `n1-standard-8` - `n1-standard-16` - `n1-standard-32` - `n1-standard-64` - `n1-standard-96` - `n1-highmem-2` - `n1-highmem-4` - `n1-highmem-8` - `n1-highmem-16` - `n1-highmem-32` - `n1-highmem-64` - `n1-highmem-96` - `n1-highcpu-16` - `n1-highcpu-32` - `n1-highcpu-64` - `n1-highcpu-96` 或者，您也可以使用以下旧版机器类型： - `standard` - `large_model` - `complex_model_s` - `complex_model_m` - `complex_model_l` - `standard_gpu` - `complex_model_m_gpu` - `complex_model_l_gpu` - `standard_p100` - `complex_model_m_p100` - `standard_v100` - `large_model_v100` - `complex_model_m_v100` - `complex_model_l_v100` 最后，如果您想要使用 TPU 进行训练，请在此字段中指定 `cloud_tpu`。详细了解 [使用 TPU 进行训练的特殊配置选项](https://cloud.google.com/ai-platform/training/docs/using-tpus?hl=zh-cn#configuring_a_custom_tpu_machine)。 |
| `acceleratorConfig` | `object (SchedulerAcceleratorConfig)` 运行笔记本执行的硬件的配置（数量和加速器类型）。 |
| `labels` | `map (key: string, value: string)` 执行的标签。如果执行已安排，则会包含“nbs-scheduled”字段。否则，它将立即执行，并且包含的字段将为“nbs-immediate”。使用字段可高效地在各种类型的执行之间建立索引。 包含一系列 `"key": value` 对的对象。示例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `inputNotebookFile` | `string` 要执行的笔记本文件的路径。必须位于 Google Cloud Storage 存储桶中。格式：`gs://{bucket_name}/{folder}/{notebook_file_name}` 示例：`gs://notebook_user/scheduled_notebooks/sentiment_notebook.ipynb` |
| `containerImageUri` | `string` DLVM 的容器映像 URI 示例：'gcr.io/deeplearning-platform-release/base-cu100' 您可以在以下网址找到更多示例：[https://cloud.google.com/ai-platform/deep-learning-containers/docs/choosing-container](https://cloud.google.com/ai-platform/deep-learning-containers/docs/choosing-container?hl=zh-cn) |
| `outputNotebookFolder` | `string` 要写入的笔记本文件夹的路径。必须位于 Google Cloud Storage 存储桶路径中。格式：`gs://{bucket_name}/{folder}` 示例：`gs://notebook_user/scheduled_notebooks` |
| `paramsYamlFile` | `string` 在笔记本执行期间要替换的参数。有关如何在输入笔记本中指定参数并以 YAML 文件形式在此处传递这些参数的说明，请参阅 [https://papermill.readthedocs.io/en/latest/usage-parameterize.html](https://papermill.readthedocs.io/en/latest/usage-parameterize.html)。例如：`gs://notebook_user/scheduled_notebooks/sentiment_notebook_params.yaml` |
| `parameters` | `string` 在“inputNotebookFile”笔记本中使用的参数。 |
| `serviceAccount` | `string` 执行时要使用的服务账号的电子邮件地址。您必须拥有指定服务账号的 `iam.serviceAccounts.actAs` 权限。 |
| `jobType` | `enum (JobType)` 相应执行中要使用的作业类型。 |
| `kernelSpec` | `string` 要使用的内核规范的名称。如果执行目标上的内核规范名称与输入笔记本文件中的名称不一致，则必须指定此参数。 |
| `tensorboard` | `string` Vertex AI [Tensorboard] 资源的名称，相应执行将向该资源上传 Tensorboard 日志。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}` |
| 执行类型的参数。注意：目前，VertexAI 作业没有额外的参数。以下是互斥字段的列表。在响应中，最多只能设置以下字段之一： |  |
| `dataprocParameters` | `object (DataprocParameters)` Dataproc JobType 执行中使用的参数。 |
| `vertexAiParameters` | `object (VertexAIParameters)` Vertex AI JobType 执行中使用的参数。 |
| 互斥字段的结束。 |  |

## ScaleTier

必需。指定机器类型、工作器和参数服务器的副本数。

| 枚举 |  |
| --- | --- |
| `SCALE_TIER_UNSPECIFIED` | 未指定规模层级。 |
| `BASIC` | 单一工作器实例。该层级适合用于学习如何使用 Cloud ML 以及如何使用小数据集来试验新模型。 |
| `STANDARD_1` | 许多工作器和一些参数服务器。 |
| `PREMIUM_1` | 大量工作器和许多参数服务器。 |
| `BASIC_GPU` | 具有 K80 GPU 的单个工作器实例。 |
| `BASIC_TPU` | 具有 Cloud TPU 的单个工作器实例。 |
| `CUSTOM` | CUSTOM 层级不是预设层级，但允许您使用自定义集群规范。使用该层级时，请根据以下准则设置值，以配置处理集群： - 您必须设置 `ExecutionTemplate.masterType` 以指定主节点使用的机器类型。这是唯一的必需设置。 |

## SchedulerAcceleratorConfig

硬件加速器的定义。请注意，并非所有 `type` 和 `coreCount` 的组合都是有效的。如需查找有效组合，请参阅 [Compute Engine 上的 GPU](https://cloud.google.com/compute/docs/gpus?hl=zh-cn)。不支持 TPU。

| JSON 表示法 |
| --- |
| ``` SchedulerAcceleratorType ``` |

| 字段 |  |
| --- | --- |
| `type` | `enum (SchedulerAcceleratorType)` 相应加速器的类型。 |
| `coreCount` | `string (int64 format)` 相应加速器的核心数。 |

## SchedulerAcceleratorType

AI Platform Training 作业的硬件加速器类型。

| 枚举 |  |
| --- | --- |
| `SCHEDULER_ACCELERATOR_TYPE_UNSPECIFIED` | 未指定的加速器类型。默认为不带 GPU。 |
| `NVIDIA_TESLA_K80` | Nvidia Tesla K80 GPU。 |
| `NVIDIA_TESLA_P100` | Nvidia Tesla P100 GPU。 |
| `NVIDIA_TESLA_V100` | Nvidia Tesla V100 GPU。 |
| `NVIDIA_TESLA_P4` | Nvidia Tesla P4 GPU。 |
| `NVIDIA_TESLA_T4` | Nvidia Tesla T4 GPU。 |
| `NVIDIA_TESLA_A100` | Nvidia Tesla A100 GPU。 |
| `TPU_V2` | TPU v2。 |
| `TPU_V3` | TPU v3。 |

## JobType

相应执行所用的后端。

| 枚举 |  |
| --- | --- |
| `JOB_TYPE_UNSPECIFIED` | 未指定类型。 |
| `VERTEX_AI` | `aiplatform.googleapis.com` 中的自定义作业。执行的默认值。 |
| `DATAPROC` | 以作业形式在 Dataproc 集群上运行执行。[https://cloud.google.com/dataproc/docs/reference/rest/v1/projects.regions.jobs](https://cloud.google.com/dataproc/docs/reference/rest/v1/projects.regions.jobs?hl=zh-cn) |

## DataprocParameters

Dataproc JobType 执行中使用的参数。

| JSON 表示法 |
| --- |
| ``` { "cluster": string } ``` |

| 字段 |  |
| --- | --- |
| `cluster` | `string` 用于运行 Dataproc 执行的集群的 URI。格式：`projects/{PROJECT_ID}/regions/{REGION}/clusters/{CLUSTER_NAME}` |

## VertexAIParameters

Vertex AI JobType 执行中使用的参数。

| JSON 表示法 |
| --- |
| ``` { "network": string, "env": { string: string, ... } } ``` |

| 字段 |  |
| --- | --- |
| `network` | `string` 作业应与之对等互连的 Compute Engine [网络](https://cloud.google.com/compute/docs/networks-and-firewalls?hl=zh-cn#networks)的全名。例如 `projects/12345/global/networks/myVPC`。[格式](https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert?hl=zh-cn)为 `projects/{project}/global/networks/{network}`。其中，`{project}` 是项目编号（例如 `12345`），`{network}` 是网络名称。 该网络必须已配置专用服务访问通道。如果未指定，则作业不与任何网络对等互连。 |
| `env` | `map (key: string, value: string)` 环境变量。最多可以指定 100 个环境变量，且这些变量必须是唯一的。示例：`GCP_BUCKET=gs://my-bucket/samples/` 包含一系列 `"key": value` 对的对象。示例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
