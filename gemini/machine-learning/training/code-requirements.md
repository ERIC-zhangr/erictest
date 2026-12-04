---
title: "准备训练代码"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements?hl=zh-cn
---

在 Gemini Enterprise Agent Platform 上执行无服务器训练，以在云端运行您自己的机器学习 (ML) 训练代码，而不是使用 AutoML。本文档介绍了在编写训练代码时可考虑的最佳实践。

> **注意**：本文档介绍特定于 Agent Platform 的训练代码最佳实践，但并未全面说明如何设计机器学习模型或编写机器学习训练代码。这些详细信息因模型的用途和用于训练的机器学习框架而异。如果您不熟悉如何创建自定义机器学习模型，建议您学习一下[使用 TensorFlow API 的 Google 机器学习速成课程](https://developers.google.com/machine-learning/crash-course?hl=zh-cn)。

## 选择训练代码结构

首先，确定您希望机器学习训练代码采用的结构。您可以通过以下某种形式向 Agent Platform 提供训练代码：

- **用于预构建容器的 Python 脚本。** 使用 [Agent Platform SDK](../python-sdk/use-python-sdk.md) [创建自定义作业](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob?hl=zh-cn#google_cloud_aiplatform_CustomJob_from_local_script)。此方法可让您以单个 Python 脚本的形式提供训练应用。
- **与预建容器一起使用的 Python 训练应用。**使用用于训练机器学习模型的代码创建 [Python 源分发](https://packaging.python.org/en/latest/overview/#python-source-distributions)并将其导出到 Cloud Storage。此训练应用可以使用您打算与预编译容器一起包含的任何预构建容器中包含的依赖项。

  > **注意：**如果使用 [Agent Platform SDK for Python](../start/client-libraries.md) [创建 `TrainingPipeline` 资源](create-training-pipeline.md#custom-job-model-upload)，则可以将训练应用作为单个 Python 脚本而不是 Python 源分发来提供。

  如果其中一个 Agent Platform [预构建容器](pre-built-containers.md)包含训练所需的全部依赖项，请使用此选项。例如，如果您要使用 PyTorch、scikit-learn、TensorFlow 或 XGBoost 进行训练，则此选项可能是更好的选择。

  如需了解特定于此选项的最佳实践，请参阅[创建 Python 训练应用](create-python-pre-built-container.md)指南。
- **自定义容器映像。**创建[Docker 容器映像](https://docs.docker.com/get-started/overview/#docker-objects)使用代码来训练机器学习模型并将其导出到 Cloud Storage。在容器映像中包含您的代码需要的任何依赖项。

  如果您想使用某个 Agent Platform [预构建容器](pre-built-containers.md)中未包含的依赖项，请使用此选项。例如，如果您想要使用预建容器中未提供的 Python ML 框架进行训练，或者要使用 Python 以外的编程语言进行训练，则此字段为更好的选择。

  如需了解特定于此选项的最佳实践，请参阅[创建自定义容器映像](create-custom-container.md)指南。

本文档的其余部分介绍了与这两种训练代码结构相关的最佳做法。

## 适用于所有无服务器训练代码的最佳实践

为 Agent Platform 编写无服务器训练代码时，请注意代码将在由Google Cloud管理的一个或多个虚拟机 (VM) 实例上运行。本部分介绍了适用于所有自定义训练代码的最佳实践。

### 在代码中访问 Google Cloud 服务

以下部分介绍了如何通过代码访问其他 Google Cloud服务。
如需访问 Google Cloud 服务，请编写训练代码以使用[应用默认凭证 (ADC)](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#adc)。默认情况下，许多 Google Cloud 客户端库会通过 ADC 进行身份验证。您无需配置任何环境变量；Agent Platform 会自动配置 ADC，以作为您的项目的 [Gemini Enterprise Agent Platform Custom Code Service Agent](../general/access-control.md#service-agents)（默认）或以[自定义服务账号](../general/custom-service-account.md)身份（如果您配置有该账号）进行身份验证。

> **注意：**如果要在 Agent Platform 上运行训练代码，请先在本地环境中运行训练代码，则可能需要为本地环境配置 ADC。为此，您可以[下载服务账号密钥](https://docs.cloud.google.com/docs/authentication/production?hl=zh-cn#manually)或使用 [`gcloud auth application-default login` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login?hl=zh-cn)。

但是，当您在代码中使用 Google Cloud 客户端库时，默认情况下，Agent Platform 可能无法始终连接到正确的Google Cloud 项目。如果遇到权限错误，则连接错误的项目可能是问题所在。

出现此问题的原因是 Agent Platform 不直接在您的 Google Cloud 项目中运行代码。Agent Platform 会在由 Google 管理的多个单独项目中运行您的代码。Agent Platform 仅针对您的项目执行这些项目。因此，请勿尝试从训练或推理代码的环境中推断项目 ID；明确指定项目 ID。

如果您不想对训练代码中的项目 ID 进行硬编码，则可以引用 `CLOUD_ML_PROJECT_ID` 环境变量：Agent Platform 会在每个无服务器训练容器中设置此环境变量，以包含启动无服务器训练的项目的[项目编号](https://docs.cloud.google.com/docs/overview?hl=zh-cn#projects)。许多能够接受项目 ID 的 Google Cloud 工具也都可以接受项目编号。

例如，如果您要使用[适用于 BigQuery 的 Python 客户端](https://github.com/googleapis/python-bigquery)访问同一项目中的 BigQuery 表，请勿尝试在训练代码中推理项目：

隐式选择项目

```python
from google.cloud import bigquery

client = bigquery.Client()
```

请改为使用明确选择项目的代码：

明确项目选择

```python
import os

from google.cloud import bigquery

project_number = os.environ["CLOUD_ML_PROJECT_ID"]

client = bigquery.Client(project=project_number)
```

如果您在以这种方式配置代码后遇到权限错误，请阅读以下部分，了解[您的代码可以访问哪些资源](../../index.md#which-resources)以调整训练代码可用的权限。

#### 您的代码可以访问哪些资源

默认情况下，您的训练应用可以访问您的项目的 [Gemini Enterprise Agent Platform Custom Code Service Agent (CCSA)](../general/access-control.md#service-agents) 可用的任何 Google Cloud 资源。您可以按照[授予 Gemini Enterprise Agent Platform 服务代理对其他资源的访问权限](../general/access-control.md#grant_service_agents_access_to_other_resources)中的说明，向 CCSA 和您的训练应用授予对有限数量的其他资源的访问权限。
如果您的训练应用所需的权限不仅仅是对该页面中未列出的 Google Cloud资源的读取级别的访问权限，则需要获取具有 [https://www.googleapis.com/auth/cloud-platform](https://www.googleapis.com/auth/cloud-platform) 范围的 OAuth 2.0 访问令牌，而这只能通过[自定义服务账号](../general/custom-service-account.md)完成。

例如，请考虑训练代码对 Cloud Storage 资源的访问权限：

默认情况下，Agent Platform 可以访问要在其中执行无服务器训练的 Google Cloud 项目中的任何 Cloud Storage 存储桶。您还可以[向 Agent Platform 授予其他项目中的 Cloud Storage 存储桶访问权限](../general/access-control.md#different-project)，也可以[使用自定义服务账号](../general/custom-service-account.md)精确地自定义特定作业可以访问的存储桶。

#### 使用 Cloud Storage FUSE 读取和写入 Cloud Storage 文件

在所有无服务器训练作业中，Agent Platform 会在每个训练节点文件系统的 `/gcs/` 目录中装载您有权访问的 Cloud Storage 存储桶。作为使用 Cloud Storage 的 Python 客户端或其他库访问 Cloud Storage 的便捷替代方案，您可以直接在本地文件系统读写数据，以便从 Cloud Storage 读取数据或向 Cloud Storage 写入数据。例如，如需从 `gs://BUCKET/data.csv` 加载数据，您可以使用以下 Python 代码：

```python
file = open('/gcs/BUCKET/data.csv', 'r')
```

Agent Platform 会使用 [Cloud Storage FUSE](https://docs.cloud.google.com/storage/docs/gcs-fuse?hl=zh-cn) 来装载存储桶。请注意，[通过 Cloud Storage FUSE 装载的目录不符合 POSIX 标准](https://docs.cloud.google.com/storage/docs/gcs-fuse?hl=zh-cn#notes)。

您用于无服务器训练的凭证决定了您可以通过这种方式访问哪些存储桶。上文中的[代码可以访问哪些资源](../../index.md#which-resources)部分确切地介绍了默认情况下您可以访问哪些存储桶以及如何自定义此访问权限。

### 加载输入数据

机器学习模型通常利用训练数据来训练模型。无论是创建 Python 训练应用还是自定义容器映像，请勿将训练数据与代码一起存储。将代码存储在一起可能会导致精心组织的项目，因此很难在不同数据集上重复使用代码，以及为大型数据集导致错误。

您可以从 [Agent Platform 代管式数据集](using-managed-datasets.md)加载数据，也可以编写自己的代码以从 Agent Platform 外部的来源（如 BigQuery 或 Cloud Storage）加载数据。

为了在从 Cloud Storage 加载数据时获得最佳性能，请使用[执行无服务器训练的区域](../general/locations.md)中的存储桶。如需了解如何在 Cloud Storage 中存储数据，请参阅[创建存储桶](https://docs.cloud.google.com/storage/docs/creating-buckets?hl=zh-cn)和[上传对象](https://docs.cloud.google.com/storage/docs/uploading-objects?hl=zh-cn)。

如需了解您可以从哪些 Cloud Storage 存储桶加载数据，请参阅上一部分中有关[代码可以访问哪些资源](../../index.md#which-resources)的内容。

如需通过训练代码从 Cloud Storage 加载数据，请使用[上一部分介绍的 Cloud Storage FUSE 功能](../../index.md#fuse)，或使用任何支持 ADC 的库。您无需在代码中明确提供任何身份验证凭证。

例如，您可以使用 Cloud Storage [下载对象](https://docs.cloud.google.com/storage/docs/downloading-objects?hl=zh-cn#storage-download-object-python)指南中所示的任一客户端库。[适用于 Cloud Storage 的 Python 客户端](https://docs.cloud.google.com/python/docs/reference/storage/latest?hl=zh-cn)（尤其是）包含在预构建容器中。TensorFlow 的 [`tf.io.gfile.GFile` 类](https://www.tensorflow.org/api_docs/python/tf/io/gfile/GFile?hl=zh-cn)也支持 ADC。

#### 加载大型数据集

根据您计划在无服务器训练期间使用的[机器类型](configure-compute.md#specifying_machine_types)，您的虚拟机可能无法将大型数据集的完整加载到内存中。

如果需要读取太大而不适合内存的数据，请为数据流式插入或增量读取数据。不同的机器学习框架有不同的最佳做法。例如，TensorFlow 的 [`tf.data.Dataset` 类](https://www.tensorflow.org/api_docs/python/tf/data/Dataset?hl=zh-cn)可从 Cloud Storage 流式传输 TFRecord 或文本数据。

使用数据并行对多个虚拟机执行无服务器训练，可降低每个虚拟机加载到内存的数据量。请参阅本文档的[编写分布式训练代码](../../index.md#distributed)部分。

### 导出经过训练的机器学习模型

机器学习代码通常在训练结束时以一个或多个模型工件的形式导出经过训练的模型。然后，您可以使用模型制品来获取推理结果。

无服务器训练完成后，您将无法再访问运行训练代码的虚拟机。因此，您的训练代码必须将模型工件导出到 Agent Platform 之外的位置。

我们建议您将模型工件导出到 Cloud Storage 存储桶。如上一部分（关于[您的代码可以访问哪些资源](../../index.md#which-resources)）所述，Agent Platform 可以访问您要执行无服务器训练的 Google Cloud 项目中的任何 Cloud Storage 存储桶。使用支持 ADC 的库导出模型工件。例如，[用于保存 Keras 模型的 TensorFlow API](https://www.tensorflow.org/guide/keras/serialization_and_saving?hl=zh-cn) 可以将制品直接导出到 Cloud Storage 路径。

> **注意**：您无法以直接创建 [`Model` 资源](../../reference/rest/v1/projects.locations.models.md)的方式从训练代码中导出模型工件。但是，如果通过创建 [`TrainingPipeline` 资源](../../reference/rest/v1/projects.locations.trainingPipelines.md)来执行无服务器训练，则 `TrainingPipeline` 可以将模型工件导出到 Cloud Storage。然后，`TrainingPipeline` 可以立即以 `Model` 形式将这些相同的模型工件导入 Agent Platform。如需了解详情，请参阅[创建训练流水线指南](create-training-pipeline.md)。

如果要使用经过训练的模型在 Agent Platform 上提供推理结果，则代码必须以与[用于推理的预建容器](../predictions/pre-built-containers.md)兼容的格式导出模型制品。如需了解详情，请参阅[导出用于推理和说明的模型制品的相关指南](exporting-model-artifacts.md)。

### 特殊 Cloud Storage 目录的环境变量

> 如需查看在更全面的工作流中使用 `AIP_MODEL_DIR` 导出模型工件的示例，请在以下环境之一中运行“自定义训练和在线预测”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fcustom%2Fsdk-custom-image-classification-online.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fcustom%2Fsdk-custom-image-classification-online.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)

如果指定 [`baseOutputDirectory` API 字段](../../reference/rest/Shared.Types/CustomJobSpec.md#FIELDS.base_output_directory)，则 Agent Platform 会在运行训练代码时设置以下环境变量：

- `AIP_MODEL_DIR`：用于[保存模型工件](../../index.md#export)的目录的 Cloud Storage URI。
- `AIP_CHECKPOINT_DIR`：用于[保存检查点](../../index.md#resilience)的目录的 Cloud Storage URI。
- `AIP_TENSORBOARD_LOG_DIR`：用于保存 [TensorBoard](https://www.tensorflow.org/tensorboard?hl=zh-cn) 日志的目录的 Cloud Storage URI。查看[将 Vertex AI TensorBoard 与自定义训练搭配使用](../experiments/tensorboard-training.md)。

这些环境变量的值略有不同，具体取决于您使用的是超参数调节。如需了解详情，请参阅 [`baseOutputDirectory` 的 API 参考文档](../../reference/rest/Shared.Types/CustomJobSpec.md#FIELDS.base_output_directory)。

使用这些环境变量时，仅通过更改 `baseOutputDirectory` API 字段即可更轻松地多次重复使用同一训练代码（例如，使用不同数据或配置选项），并将模型工件和检查点保存到不同位置。但是，如果您不想使用环境变量，则无需在代码中使用环境变量。例如，您可以通过其他硬编码位置保存检查点和导出模型工件。

此外，如果您[使用 `TrainingPipeline` 进行自定义训练](create-training-pipeline.md)并且未指定 [`modelToUpload.artifactUri` 字段](../../reference/rest/v1/projects.locations.models.md#Model.FIELDS.artifact_uri)，则 Agent Platform 会将 `AIP_MODEL_DIR` 环境变量的值用于 `modelToUpload.artifactUri`。（对于超参数调节，Agent Platform 使用最佳试验中 `AIP_MODEL_DIR` 环境变量的值。）

### 确保对重启具有恢复能力

运行训练代码的虚拟机偶尔会重启。例如，Google Cloud 可能需要出于维护原因重启虚拟机。虚拟机重启后，Agent Platform 会重新开始运行您的代码。

如果您预计训练代码运行的时间会超过 4 小时，请向代码添加几项行为，使其能够灵活地重启：

- 经常将训练进度导出到 Cloud Storage（至少每四小时一次），以免在虚拟机重启时丢失进度。
- 在训练代码开始时，检查导出位置是否已存在训练进度。如果是，请加载已保存的训练状态，而不是从头开始启动训练。

4 小时是一项准则，而不是硬性限制。如果需要优先确保弹性，那么即使您预计代码不会长时间运行，也请考虑向代码添加这些行为。

如何完成这些行为取决于您使用的机器学习框架。 例如，如果您使用 TensorFlow Keras，请[了解如何将 `ModelCheckpoint` 回调用于此用途](https://www.tensorflow.org/guide/keras/writing_your_own_callbacks?hl=zh-cn)。

如需详细了解 Agent Platform 如何管理虚拟机，请参阅[了解自定义训练服务](understanding-training-service.md)。

## 适用于可选无服务器训练功能的最佳实践

如果您想使用某些可选的无服务器训练功能，则可能需要对训练代码进行其他更改。本部分介绍适用于超参数调优、GPU、分布式训练和 Vertex AI TensorBoard 的代码最佳实践。

### 编写代码以启用自动日志记录

您可以使用 Agent Platform SDK for Python 启用自动日志记录功能，以在提交自定义作业时自动捕获参数和效果指标。如需了解详情，请参阅[使用实验跟踪运行训练作业](../experiments/run-training-job-experiments.md)。

> 如需查看示例，了解如何创建启用了自动日志记录的自定义作业，请在以下任一环境中运行“ Experiments: Autologging”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments_autologging.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_vertex_experiments_autologging.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_vertex_experiments_autologging.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments_autologging.ipynb)

### 编写代码以返回容器日志

从服务或作业中写入日志时，只要将日志写入以下任何位置，Cloud Logging 就会自动获取这些日志：

- [标准输出 (`stdout`) 或标准错误 (`stderr`) 流](https://en.wikipedia.org/wiki/Standard_streams)
- `/var/log-storage/` 中的日志文件，遵循 `output*.log` 命名惯例。
- syslog (`/dev/log`)
- 使用适用于众多主流语言的 [Cloud Logging 客户端库](https://docs.cloud.google.com/logging/docs/reference/libraries?hl=zh-cn)编写的日志

大多数开发者都应该使用标准输出和标准错误来写入日志。

写入这些受支持位置的容器日志会自动与 Gemini Enterprise Agent Platform 无服务器训练服务、修订版本和位置，或与无服务器训练作业相关联。[Error Reporting](https://docs.cloud.google.com/run/docs/error-reporting?hl=zh-cn) 会捕获并报告这些日志中包含的异常。

#### 在日志中使用纯文本与结构化 JSON

写入日志时，您可以发送一个纯文本字符串，也可以发送一行序列化 JSON（也称为“结构化”数据）。它由 Cloud Logging 获取并解析，并放入 `jsonPayload` 中。相反，纯文本消息会放在 `textPayload` 中。

#### 写入结构化日志

您可以通过多种方法传递结构化 JSON 日志。最常见的方法是使用 [Python 日志记录库](https://docs.python.org/3/library/logging.html)或是使用 `print` 传递原始 JSON。

### Python Logging 库

```python
import json
import logging
from pythonjsonlogger import jsonlogger

class CustomJsonFormatter(jsonlogger.JsonFormatter):
 """Formats log lines in JSON."""
  def process_log_record(self, log_record):
    """Modifies fields in the log_record to match Cloud Logging's expectations."""
    log_record['severity'] = log_record['levelname']
    log_record['timestampSeconds'] = int(log_record['created'])
    log_record['timestampNanos'] = int(
        (log_record['created'] % 1) * 1000 * 1000 * 1000)

    return log_record

def configure_logger():
  """Configures python logger to format logs as JSON."""
  formatter = CustomJsonFormatter(
        '%(name)s|%(levelname)s|%(message)s|%(created)f'
        '|%(lineno)d|%(pathname)s', '%Y-%m-%dT%H:%M:%S')
  root_logger = logging.getLogger()
  handler = logging.StreamHandler()
  handler.setFormatter(formatter)
  root_logger.addHandler(handler)
  root_logger.setLevel(logging.WARNING)

logging.warning("This is a warning log")
```

### 原始 JSON

```python
import json

def log(severity, message):
  global_extras = {"debug_key": "debug_value"}
  structured_log = {"severity": severity, "message": message, **global_extras}
  print(json.dumps(structured_log))

def main(args):
  log("DEBUG", "Debugging the application.")
  log("INFO", "Info.")
  log("WARNING", "Warning.")
  log("ERROR", "Error.")
  log("CRITICAL", "Critical.")
```

#### 消息中的特殊 JSON 字段

如果您以 JSON 字典形式提供结构化日志，则系统会从 `jsonPayload` 中删除某些特殊字段，并将这些字段写入所生成 [LogEntry](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry?hl=zh-cn) 中的相应字段（具体说明请参阅[特殊字段](https://docs.cloud.google.com/logging/docs/agent/configuration?hl=zh-cn#special-fields)文档）。

例如，如果您的 JSON 包含 `severity` 属性，则系统会将该属性从 `jsonPayload` 中移除，并将其显示为日志条目的 `severity`。`message` 属性用作日志条目的主显示文本（如果存在）。

#### 将容器日志与请求日志相关联（仅限服务）

在 Logs Explorer 中，以“父级-子级”格式可以查看由相同 `trace` 关联的日志：当您点击请求日志条目左侧的三角形图标时，与该请求相关的容器日志即会嵌套显示在请求日志下方。

如果不使用 [Cloud Logging 客户端库](https://docs.cloud.google.com/logging/docs/reference/libraries?hl=zh-cn)，容器日志不会自动关联至请求日志。如需在不使用客户端库的情况下将容器日志与请求日志相关联，您可以使用结构化 JSON 日志行，其包含 `logging.googleapis.com/trace` 字段，该字段具有从 `X-Cloud-Trace-Context` 标头中提取的跟踪记录标识符。

#### 查看日志

如需在 Google Cloud 控制台中查看容器日志，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 **Gemini Enterprise Agent Platform 自定义作业**页面。

   [打开“自定义作业”](https://console.cloud.google.com/vertex-ai/training/custom-jobs?hl=zh-cn)
2. 点击您要查看其日志的自定义作业的名称。
3. 点击**查看日志**。

### 编写超参数调节代码

Agent Platform 可以对机器学习训练代码执行超参数调节。详细了解 [Agent Platform 上的超参数调节的工作原理](hyperparameter-tuning-overview.md)以及[如何配置 `HyperparameterTuningJob` 资源](using-hyperparameter-tuning.md)。

如果您想要使用超参数调优，您的训练代码必须执行以下操作：

- 解析命令行参数（表示要调节的超参数），并使用解析值来设置训练的超参数。
- 向 Agent Platform 间接报告超参数调优指标。

#### 解析命令行参数

对于超参数调节，Agent Platform 多次运行训练代码，每次都使用不同的命令行参数。您的训练代码必须解析这些命令行参数，并将其用作超参数以进行训练。例如，要调整优化工具的[学习速率](https://developers.google.com/machine-learning/glossary?hl=zh-cn#learning-rate)，您可能需要解析名为 `--learning_rate` 的命令行参数。了解[如何配置 Agent Platform 提供的命令行参数](using-hyperparameter-tuning.md#command-line-arguments)。

我们建议您使用 Python 的 [`argparse` 库](https://docs.python.org/3/library/argparse.html)来解析命令行参数。

#### 报告超参数调节指标

您的训练代码必须间歇性地向 Agent Platform 报告您尝试优化的超参数指标。例如，如果您想要最大限度地提高模型的准确率，则可能需要在每个训练周期结束时报告此指标。Agent Platform 会使用这些信息来决定在下一个训练试验中使用哪些超参数。详细了解如何[选择和指定超参数调节指标](hyperparameter-tuning-overview.md#what_hyperparameter_tuning_optimizes)。

使用 `cloudml-hypertune` Python 库报告超参数调节指标。此库包含在所有[预构建的容器](pre-built-containers.md)中，您可以使用 `pip` 将其安装在自定义容器中。

如需了解如何安装和使用此库，请参阅 [`cloudml-hypertune` GitHub 代码库](https://github.com/GoogleCloudPlatform/cloudml-hypertune)，或者参阅 [Agent Platform：超参数调优 Codelab](https://codelabs.developers.google.com/vertex_hyperparameter_tuning?hl=zh-cn#0)。

### 为 GPU 编写代码

您可以选择带图形处理单元 (GPU) 的虚拟机来运行自定义训练代码。详细了解如何[配置无服务器训练以使用支持 GPU 的虚拟机](configure-compute.md#specifying_gpus)。

如果您想使用 GPU 进行训练，请确保您的训练代码能够利用它们。根据您使用的机器学习框架，这可能需要更改代码。例如，如果您使用的是 TensorFlow Keras，则只有在要使用多个 GPU 时才需要调整代码。[https://www.tensorflow.org/guide/gpu?hl=zh-cn](https://www.tensorflow.org/guide/gpu?hl=zh-cn)某些机器学习框架根本不会使用 GPU。

此外，请确保您的容器支持 GPU：选择支持 GPU 的[预构建容器](pre-built-containers.md)，或安装 [NVIDIA CUDA 工具包](https://developer.nvidia.com/cuda-toolkit) 和 [NVIDIA cuDNN](https://developer.nvidia.com/cudnn)。一种方法是使用 [`nvidia/cuda` Docker 代码库](https://hub.docker.com/r/nvidia/cuda/)中的基础映像；另一种方法是[将 Deep Learning Containers 实例用作基础映像](https://docs.cloud.google.com/deep-learning-containers/docs/derivative-container?hl=zh-cn)。

### 编写分布式训练代码

如需训练大型数据集，您可以在由 Agent Platform 管理的分布式集群中的多个虚拟机上运行代码。了解如何[配置用于训练的多个虚拟机](distributed-training.md)。

某些机器学习框架（如 [TensorFlow](https://www.tensorflow.org/guide/distributed_training?hl=zh-cn#multiworkermirroredstrategy) 和 [PyTorch](https://pytorch.org/tutorials/intermediate/ddp_tutorial.html)）允许您在多台机器上运行相同的训练代码，这些代码会根据每台机器上设置的环境变量来自动划分工作。了解 Agent Platform [是否将环境变量设置为适用于您的机器学习框架](distributed-training.md#cluster-variables)。

或者，您也可以在多个*工作器池*上运行不同的容器。工作器池是您配置使用同一计算选项和容器的一组虚拟机。在这种情况下，您可能仍希望依靠 Agent Platform 设置的环境变量来协调虚拟机之间的通信。您可以自定义每个工作器池的训练代码，以执行所需的任何任务；具体如何操作取决于您的目标以及您使用的机器学习框架。

### 使用 Vertex AI TensorBoard 跟踪并直观呈现无服务器训练实验

[Vertex AI TensorBoard](../experiments/tensorboard-introduction.md) 是 [TensorBoard](https://www.tensorflow.org/tensorboard/get_started?hl=zh-cn) 的代管式版本，它是用于直观呈现机器学习实验的 Google 开源项目。借助 Vertex AI TensorBoard，您可以跟踪、直观呈现和比较机器学习实验，然后分享给您的团队。您还可以使用 [Cloud Profiler](tensorboard-profiler.md) 找出并修复性能瓶颈，以更快的速度、更低的费用训练模型。

如需将 Vertex AI TensorBoard 与无服务器训练搭配使用，您必须执行以下操作：

- 在项目中创建 Vertex AI TensorBoard 实例以存储实验（请参阅[创建 TensorBoard 实例](../experiments/tensorboard-setup.md#create-tensorboard-instance)）。
- 配置服务账号以使用适当的权限运行无服务器训练作业。
- 调整无服务器训练代码，以便将与 TensorBoard 兼容的日志写入 Cloud Storage（请参阅[对训练脚本的更改](../experiments/tensorboard-training.md#script_changes)）

如需查看分步指南，请参阅[将 Vertex AI TensorBoard 与无服务器训练搭配使用](../experiments/tensorboard-training.md)。

## 后续步骤

- 详细了解[创建 Python 训练应用以与预构建的容器搭配使用](create-python-pre-built-container.md)或[创建自定义容器映像](create-custom-container.md)。
- 如果您不确定是否要执行无服务器训练，请参阅[无服务器训练和 AutoML 的比较](../start/training-methods.md)。
