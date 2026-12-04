---
title: "使用交互式 shell 监控和调试训练"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/monitor-debug-interactive-shell?hl=zh-cn
---

本页面介绍如何使用交互式 shell 检查运行训练代码的容器。对于在 Gemini Enterprise Agent Platform 上运行的每个 [预构建 容器](pre-built-containers.md)或 [自定义 容器](containers-overview.md)，您都可以浏览文件系统
并运行调试实用程序。

使用交互式 shell 检查训练容器可帮助您调试训练代码或 Agent Platform
配置相关的问题。
例如，您可以使用交互式 shell 执行以下操作：

- 运行跟踪和剖析工具。
- 分析 GPU 使用情况。
- 检查 Google Cloud 容器可用的权限。

您还可以使用 Cloud Profiler 调试无服务器训练作业的模型训练性能。如需了解详情，请参阅
[使用 Profiler 分析模型训练性能](tensorboard-profiler.md)。

## 准备工作

使用 `CustomJob` 资源、`HyperparameterTuningJob` 资源或自定义 `TrainingPipeline` 资源执行无服务器训练时，您可以使用交互式 shell。[准备训练代码](code-requirements.md)和[配置无服务器训练资源](custom-training-methods.md)时，请务必满足以下要求：

- 确保训练容器已安装 [`bash`](https://www.gnu.org/software/bash/)。

  所有[预构建训练容器](pre-built-containers.md)都安装了 `bash`。如果您[创建自定义容器进行训练](create-custom-container.md)，请使用包含 `bash` 的基础容器或在 Dockerfile 中安装 `bash`。
- 在[支持互动式 shell 的区域](../general/locations.md#feature-availability)中执行无服务器训练。
- 确保想要访问交互式 Shell 的任何人都拥有正在运行无服务器训练的 Google Cloud 项目的以下权限：

  如果您自行启动无服务器训练，则您很可能已具有这些权限，并可以访问交互式 shell。但是，如果要使用交互式 shell
  检查组织中其他人创建的无服务器训练资源，则可能需要获取这些权限。

  获取这些权限的一种方法是要求组织管理员授予您
  [Agent Platform User 角色](../general/access-control.md#predefined-roles) (`roles/aiplatform.user`)。

  - `aiplatform.customJobs.create`
  - `aiplatform.customJobs.get`
  - `aiplatform.customJobs.cancel`

### 高级案例的要求

如果您使用的是特定高级功能，请满足以下额外要求：

- 如果您为无服务器训练资源[附加自定义服务账号](../general/custom-service-account.md#attach)，请确保任何想要访问交互式 Shell 的用户都具有所附加的服务账号的 `iam.serviceAccounts.actAs` 权限。

  自定义服务账号指南指明了您必须拥有此权限才能附加服务账号。此外，必须具有此权限才能在无服务器训练期间查看交互式 Shell。

  例如，如需使用附加的服务账号创建 `CustomJob`，必须具有该服务账号的 `iam.serviceAccounts.actAs` 权限。如果您的某个同事随后想要查看此 `CustomJob` 的交互式 Shell，则他们还必须具有相同的
  `iam.serviceAccounts.actAs` 权限。
- 如果您已将项目配置为[将 VPC Service Controls 与 Agent Platform](../general/vpc-service-controls.md)搭配使用，则需要考虑
  以下额外限制：

  - 您无法使用
    [专用 IP 进行无服务器训练](using-private-ip.md)。如果您需要使用 VPC-SC 和 VPC 对等互连，则需要进行额外的设置才能使用交互式 Shell。按照[使用 VPC-SC + VPC 对等互连的 Ray 信息中心和交互式 Shell](monitor-debug-interactive-shell.md#workaround) 中的说明，在您的用户项目中使用 VPC-SC 和 VPC 对等互连配置交互式 Shell 设置。
  - 在交互式 Shell 内部，您无法访问公共互联网或服务边界之外的Google Cloud 资源。
  - 如需保护对交互式 Shell 的访问，除了 `aiplatform.googleapis.com` 之外，您还必须在服务边界内添加 `notebooks.googleapis.com` 作为受限服务。如果您仅限制 `aiplatform.googleapis.com` 而不限制 `notebooks.googleapis.com`，则用户可以从服务边界外的机器访问交互式 Shell，从而降低使用 VPC Service Controls 时的安全优势。

    > **注意**：总体而言，我们建议您在创建服务边界时限制所有服务。请按照 [VPC Service Controls 指南创建服务边界](https://docs.cloud.google.com/vpc-service-controls/docs/create-service-perimeters?hl=zh-cn)。

## 启用交互式 shell

要为无服务器训练资源启用交互式 shell，请在创建 `CustomJob`、`HyperparameterTuningJob` 或自定义 `TrainingPipeline` 时将 [`enableWebAccess` API 字段](../../reference/rest/Shared.Types/CustomJobSpec.md#FIELDS.enable_web_access)设置为 `true`。

以下示例展示了如何使用多种不同的工具执行此操作：

### 控制台

按照指南[在 Google Cloud 控制台中创建自定义 `TrainingPipeline`](create-training-pipeline.md#custom-job-model-upload)。在**训练新模型**窗格中，当您到达**模型详情**步骤时，请执行以下操作：

1. 点击**高级选项**。
2. 选中**启用训练调试功能**复选框。

然后，完成**训练新模型**工作流的其余部分。

### gcloud

- 如果要创建 `CustomJob`，请运行 [`gcloud ai custom-jobs create` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create?hl=zh-cn)，并在此命令中指定 `--enable-web-access` 标志。
- 如果要创建 `HyperparameterTuningJob`，请运行 [`gcloud ai hp-tuning-jobs create` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/create?hl=zh-cn)，并在此命令中指定 `--enable-web-access` 标志。

如需了解如何使用这些命令，请参阅[创建 `CustomJob`](create-custom-job.md#create) 指南和[创建 `HyperparameterTuningJob`](using-hyperparameter-tuning.md#create) 指南。

### API

以下部分 REST 请求正文显示了如何为每种类型的无服务器训练资源指定 `enableWebAccess` 字段：

### CustomJob

以下示例是 [`projects.locations.customJobs.create` API 方法](../../reference/rest/v1/projects.locations.customJobs/create.md)的部分请求正文：

```json
{
  ...
  "jobSpec": {
    ...
    "enableWebAccess": true
  }
  ...
}
```

如需查看发送 API 请求以创建 `CustomJob` 的示例，请参阅[创建无服务器训练作业](create-custom-job.md)。

### HyperparameterTuningJob

以下示例是 [`projects.locations.hyperparameterTuningJobs.create` API 方法](../../reference/rest/v1/projects.locations.hyperparameterTuningJobs/create.md)的部分请求正文：

```json
{
  ...
  "trialJobSpec": {
    ...
    "enableWebAccess": true
  }
  ...
}
```

如需查看发送 API 请求以创建 `HyperparameterTuningJob` 的示例，请参阅[使用超参数调节](using-hyperparameter-tuning.md)。

### 自定义 TrainingPipeline

以下示例展示了 [`projects.locations.trainingPipelines.create` API 方法](../../reference/rest/v1/projects.locations.trainingPipelines/create.md)的部分请求正文。根据是否要使用超参数调节功能，选择以下标签页之一：

### 不使用超参数调节

```json
{
  ...
  "trainingTaskInputs": {
    ...
    "enableWebAccess": true
  }
  ...
}
```

### 使用超参数调节

```json
{
  ...
  "trainingTaskInputs": {
    ...
    "trialJobSpec": {
      ...
      "enableWebAccess": true
    }
  }
  ...
}
```

如需查看发送 API 请求以创建自定义 `TrainingPipeline` 的示例，请参阅[创建训练流水线](create-training-pipeline.md)。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

运行以下方法之一时，将 `enable_web_access` 参数设置为 `true`：

- 如果您要创建 `CustomJob`，请使用 [`CustomJob.run` 方法](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob?hl=zh-cn#google_cloud_aiplatform_CustomJob_run)。
- 如果您要创建 `HyperparameterTuningJob`，请使用 [`HyperparameterTuningJob.run` 方法](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob?hl=zh-cn#google_cloud_aiplatform_HyperparameterTuningJob_run)。
- 如果要创建自定义 `TrainingPipeline`，请使用以下方法之一：

  - [`CustomTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob?hl=zh-cn#google_cloud_aiplatform_CustomTrainingJob_run)
  - [`CustomContainerTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob?hl=zh-cn#google_cloud_aiplatform_CustomContainerTrainingJob_run)
  - [`CustomPythonPackageTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob?hl=zh-cn#google_cloud_aiplatform_CustomPythonPackageTrainingJob_run)

## 打开交互式 Shell

根据上一部分中的说明启动无服务器训练后，Agent Platform 会生成一个或多个 URI，您可以使用这些 URI
来访问交互式 shell。Agent Platform 会为作业中的每个 [训练节点](distributed-training.md)生成唯一的
URI。

您可以通过以下任一方式导航到交互式 shell：

- 点击 Google Cloud 控制台中的链接
- 使用 Agent Platform API 获取 shell 的网络访问 URI

### 从 Google Cloud 控制台打开

1. 在 Google Cloud 控制台的 **Agent Platform** 部分中，打开以下页面之一：

  - 如果您没有使用超参数调节，请转到**自定义作业** 页面：

    [打开“自定义作业”](https://console.cloud.google.com/agent-platform/training/custom-jobs?hl=zh-cn)
  - 如果您使用的是超参数微调，请转到**超参数微调作业**页面：

    [转到“超参数调节作业”](https://console.cloud.google.com/agent-platform/training/hyperparameter-tuning-jobs?hl=zh-cn)

2. 点击无服务器训练资源的名称。

   如果您为无服务器训练创建了 `TrainingPipeline`，请点击 `TrainingPipeline` 创建的 `CustomJob` 或
   `HyperparameterTuningJob` 的名称。例如，如果您的流水线名为 `PIPELINE_NAME`，则该名称可能为 `PIPELINE_NAME-custom-job` 或 `PIPELINE_NAME-hyperparameter-tuning-job`。
3. 在作业页面上，点击**启动网络终端**。如果您的作业使用多个节点，请点击要使用交互式 shell 的节点旁边的**启动网络终端**。

   请注意，您只能在作业运行时访问交互式 shell。
   如果您没有看到**启动网络终端**，这可能是因为
   Agent Platform 尚未开始运行您的作业，或者作业已完成或失败。如果作业的**状态** 是 `Queued` 或 `Pending`，请稍等片刻，然后尝试刷新页面。

   如果您使用的是超参数调节，则每个试验都有单独的**启动网络终端**链接。

### 从 API 获取 Web 访问 URI

使用 [`projects.locations.customJobs.get` API 方法](../../reference/rest/v1/projects.locations.customJobs/get.md)或 [`projects.locations.hyperparameterTuningJobs.get` API 方法](../../reference/rest/v1/projects.locations.hyperparameterTuningJobs/get.md)查看您可以用来访问 shell 的 URI。

> **注意**：如果您为无服务器训练创建了 `TrainingPipeline`，请在 `CustomJob`（由 `TrainingPipeline` 的 `trainingTaskMetadata.backingCustomJob` 字段标识）或 `HyperparameterTuningJob`（由 `TrainingPipeline` 的 `trainingTaskMetadata.backingHyperparameterTuningJob` 字段标识）上运行相应的 `get` 方法。

根据您使用的无服务器训练资源类型，选择以下标签页之一以查看有关如何查找 `webAccessUris` API 字段的示例，其中包含作业中每个节点的交互式 shell URI：

### CustomJob

以下标签页显示了发送 `projects.locations.customJobs.get` 请求的不同方式：

### gcloud

运行 [`gcloud ai custom-jobs describe` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/describe?hl=zh-cn)：

```bash
gcloud ai custom-jobs describe JOB_ID \
  --region=LOCATION \
  --format=json
```

替换以下内容：

- `JOB_ID`：作业的数字 ID。此 ID 是作业的 `name` 字段的最后一部分。您在创建作业时可能已看到该 ID。（如您不知道作业 ID，则可以运行 [`gcloud ai custom-jobs list` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/list?hl=zh-cn)并查找相应的作业。）
- `LOCATION`：您在其中创建作业的区域。

### REST

在使用任何请求数据之前，
请进行以下替换：

- `LOCATION`：您在其中创建作业的区域。
- `PROJECT_ID`：
  您的 [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `JOB_ID`：作业的数字 ID。此 ID 是作业的 `name` 字段的最后一部分。您在创建作业时可能已看到该 ID。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：
>
>           请确保已将
>           [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn#local-key)
>           环境变量设置为服务帐号私钥文件的路径。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID"
```

#### PowerShell (Windows)

> **注意**：
>
>           请确保已将
>           [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn#local-key)
>           环境变量设置为服务帐号私钥文件的路径。

执行以下命令：

```
$cred = gcloud auth application-default print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID" | Select-Object -Expand Content
```

在输出中，查找以下内容：

```json
{
  ...
  "state": "JOB_STATE_RUNNING",
  ...
  "webAccessUris": {
    "workerpool0-0": "INTERACTIVE_SHELL_URI"
  }
}
```

如果您没有看到 `webAccessUris` 字段，这可能是因为 Agent Platform 尚未开始运行您的作业。验证您是否在
`state` 字段中看到 `JOB_STATE_RUNNING`。如果状态为 `JOB_STATE_QUEUED` 或 `JOB_STATE_PENDING`，请稍等片刻，然后再次尝试获取项目信息。

### HyperparameterTuningJob

以下标签页显示了发送 `projects.locations.hyperparameterTuningJobs.get` 请求的不同方式：

### gcloud

运行 [`gcloud ai hp-tuning-jobs describe` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/describe?hl=zh-cn)：

```bash
gcloud ai hp-tuning-jobs describe JOB_ID \
  --region=LOCATION \
  --format=json
```

替换以下内容：

- `JOB_ID`：作业的数字 ID。此 ID 是作业的 `name` 字段的最后一部分。您在创建作业时可能已看到该 ID。（如您不知道作业 ID，则可以运行 [`gcloud ai hp-tuning-jobs list` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/list?hl=zh-cn)并查找相应的作业。）
- `LOCATION`：您在其中创建作业的区域。

### REST

在使用任何请求数据之前，
请进行以下替换：

- `LOCATION`：您在其中创建作业的区域。
- `PROJECT_ID`：
  您的 [项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `JOB_ID`：作业的数字 ID。此 ID 是作业的 `name` 字段的最后一部分。您在创建作业时可能已看到该 ID。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/hyperparameterTuningJobs/JOB_ID
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：
>
>           请确保已将
>           [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn#local-key)
>           环境变量设置为服务帐号私钥文件的路径。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/hyperparameterTuningJobs/JOB_ID"
```

#### PowerShell (Windows)

> **注意**：
>
>           请确保已将
>           [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn#local-key)
>           环境变量设置为服务帐号私钥文件的路径。

执行以下命令：

```
$cred = gcloud auth application-default print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/hyperparameterTuningJobs/JOB_ID" | Select-Object -Expand Content
```

在输出中，查找以下内容：

```json
{
  ...
  "state": "JOB_STATE_RUNNING",
  ...
  "trials": [
    ...
    {
      ...
      "state": "ACTIVE",
      ...
      "webAccessUris": {
        "workerpool0-0": "INTERACTIVE_SHELL_URI"
      }
    }
  ],
}
```

如果您没有看到 `webAccessUris` 字段，这可能是因为 Agent Platform 尚未开始运行您的作业。验证您是否在
`state` 字段中看到 `JOB_STATE_RUNNING`。如果状态为 `JOB_STATE_QUEUED` 或
`JOB_STATE_PENDING`，请稍等片刻，然后再次尝试获取项目信息。

当试验进入 `ACTIVE` 状态时，Agent Platform 会为每次
[超参数调节 试验](hyperparameter-tuning-overview.md#understanding-trials)提供一组交互式 Shell URI。如果您希望获取用于之后试验的交互式 shell URI，请在这些试验开始后再次获取作业信息。

上述示例显示了单副本训练的预期输出：主训练节点的一个 URI。如果您要执行分布式训练，则输出会为每个训练节点包含一个 URI（由工作器池标识）。

例如，如果作业拥有一个具有一个副本的主要工作器池和一个具有两个副本的辅助工作器池，则 `webAccessUris` 字段如下所示：

```json
{
  "workerpool0-0": "URI_FOR_PRIMARY",
  "workerpool1-0": "URI_FOR_FIRST_SECONDARY",
  "workerpool1-1": "URI_FOR_SECOND_SECONDARY"
}
```

## 使用交互式 shell

如需将交互式 shell 用于训练节点，请导航到您在上一部分中找到的其中一个 URI。Bash shell
显示在浏览器中，让您能够访问 Agent Platform 在其中运行训练代码的容器的文件系统。

以下部分介绍了您在使用 shell 时需要考虑的一些事项，并提供了一些可以在 shell 中使用的监控工具示例。

### 防止作业结束

当 Agent Platform 运行完您的作业或试验时，您将立即失去对交互式 shell
的访问权限。如果发生这种情况，您可能会看到消息 `command terminated with exit code 137`，或者
shell 可能会停止响应。如果您在容器的文件系统中创建了任何文件，则作业结束后，这些文件将不会保留。

在某些情况下，您可能希望故意延长作业运行时间，以便使用交互式 shell 进行调试。例如，您可以将如下所示的代码添加到训练代码中，以便让作业在异常发生后至少继续运行一小时：

```python
import time
import traceback

try:
    # Replace with a function that runs your training code
    train_model()
except Exception as e:
    traceback.print_exc()
    time.sleep(60 * 60)  # 1 hour
```

但请注意，只要作业继续运行，您就需要支付 [Vertex AI Training 费用](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn)。

### 检查权限问题

交互式 Shell 环境使用 [应用默认 凭据 (ADC)](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#adc) 进行身份验证，Agent Platform 使用这些凭据运行您的训练代码的服务帐号。如需了解详情，您可以在 shell 中运行 `gcloud auth list`。

在 Shell 中，您可以使用 [`bq`](https://docs.cloud.google.com/bigquery/docs/bq-command-line-tool?hl=zh-cn) 和其他支持 ADC 的工具。这可以帮助您验证作业是否能够访问训练代码所需的特定 Cloud Storage 存储桶、BigQuery 表或其他Google Cloud 资源。

### 使用 `py-spy` 直观呈现 Python 的执行

通过 [`py-spy`](https://github.com/benfred/py-spy)，您可以剖析正在执行的 Python 程序，而无需进行修改。如需在交互式 shell 中使用 `py-spy`，请执行以下操作：

1. 安装 `py-spy`：

   ```bash
   pip3 install py-spy
   ```
2. 在 shell 中运行 `ps aux`，并查找 Python 训练程序的 PID。
3. 使用您在上一步中找到的 PID 运行 [`py-spy` 文档](https://github.com/benfred/py-spy)中描述的任何子命令。
4. 如果您使用 `py-spy record` 创建 SVG 文件，请将此文件复制到 Cloud Storage 存储桶，以便稍后在本地计算机上查看。例如：

   ```bash
   gcloud storage cp profile.svg gs://BUCKET
   ```

   将 `BUCKET` 替换为您有权访问的存储桶的名称。

### 使用 `perf` 分析性能

[`perf`](https://perf.wiki.kernel.org/) 可让您分析训练节点的性能。如需安装适合节点 Linux 内核的 `perf` 版本，请运行以下命令：

```bash
apt-get update
apt-get install -y linux-tools-generic
rm /usr/bin/perf
LINUX_TOOLS_VERSION=$(ls /usr/lib/linux-tools | tail -n 1)
ln -s "/usr/lib/linux-tools/${LINUX_TOOLS_VERSION}/perf" /usr/bin/perf
```

之后，您可以运行 [`perf` 文档](https://perf.wiki.kernel.org/)中介绍的任意子命令。

### 检索有关 GPU 使用情况的信息

在具有 GPU 的节点上运行的支持 GPU 的容器通常预装了几个命令行工具，可以帮助您监控 GPU 使用情况。例如：

- 使用 [`nvidia-smi`](https://developer.nvidia.com/nvidia-system-management-interface) 监控各种进程的 GPU 利用率。
- 使用 [`nvprof`](https://docs.nvidia.com/cuda/profiler-users-guide/index.html) 收集各种 GPU 剖析信息。由于 `nvprof` 无法附加到现有进程，因此您可能需要使用该工具启动运行训练代码的其他进程。（这意味着您的训练代码将在节点上运行两次。）例如：

  ```bash
  nvprof -o prof.nvvp python3 -m MODULE_NAME
  ```

  将 `MODULE_NAME` 替换为[训练应用的入口点模块](create-python-pre-built-container.md#python-modules)的完全限定名称；例如 `trainer.task`。

  然后将输出文件转移到 Cloud Storage 存储桶，以便稍后在本地计算机上进行分析。例如：

  ```bash
  gcloud storage cp prof.nvvp gs://BUCKET
  ```

  将 `BUCKET` 替换为您有权访问的存储桶的名称。
- 如果您遇到 GPU 错误（不是配置或
  Agent Platform 的问题），请使用 [`nvidia-bug-report.sh`](https://forums.developer.nvidia.com/t/if-you-have-a-problem-please-read-this-first/27131) 创建 bug 报告。

  然后将报告转移到 Cloud Storage 存储桶，以便稍后在本地计算机上分析或将其发送到 NVIDIA。例如：

  ```bash
  gcloud storage cp nvidia-bug-report.log.gz gs://BUCKET
  ```

  将 `BUCKET` 替换为您有权访问的存储桶的名称。

如果 `bash` 找不到上述任何 NVIDIA 命令，请尝试将 `/usr/local/nvidia/bin` 和 `/usr/local/cuda/bin` 添加到 shell 的 `PATH`：

```bash
export PATH="/usr/local/nvidia/bin:/usr/local/cuda/bin:${PATH}"
```

## 使用 VPC-SC + VPC 对等互连的 Ray 信息中心和交互式 Shell

1. 配置 `peered-dns-domains`。

   ```bash
   {
     VPC_NAME=NETWORK_NAME
     REGION=LOCATION
     gcloud services peered-dns-domains create training-cloud \
     --network=$VPC_NAME \
     --dns-suffix=$REGION.aiplatform-training.cloud.google.com.

     # Verify
     gcloud beta services peered-dns-domains list --network $VPC_NAME;
   }

   ```

  - `NETWORK_NAME`：更改为对等互连的网络。
  - `LOCATION`：所需位置（例如 `us-central1`）。

2. 配置 `DNS managed zone`。

   ```bash
   {
     PROJECT_ID=PROJECT_ID
     ZONE_NAME=$PROJECT_ID-aiplatform-training-cloud-google-com
     DNS_NAME=aiplatform-training.cloud.google.com
     DESCRIPTION=aiplatform-training.cloud.google.com

     gcloud dns managed-zones create $ZONE_NAME  \
     --visibility=private  \
     --networks=https://www.googleapis.com/compute/v1/projects/$PROJECT_ID/global/networks/$VPC_NAME  \
     --dns-name=$DNS_NAME  \
     --description="Training $DESCRIPTION"
   }

   ```

  - `PROJECT_ID`：您的项目 ID。您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面中找到这些 ID。

3. 记录 DNS 事务。

   ```bash
   {
     gcloud dns record-sets transaction start --zone=$ZONE_NAME

     gcloud dns record-sets transaction add \
     --name=$DNS_NAME. \
     --type=A 199.36.153.4 199.36.153.5 199.36.153.6 199.36.153.7 \
     --zone=$ZONE_NAME \
     --ttl=300

     gcloud dns record-sets transaction add \
     --name=*.$DNS_NAME. \
     --type=CNAME $DNS_NAME. \
     --zone=$ZONE_NAME \
     --ttl=300

     gcloud dns record-sets transaction execute --zone=$ZONE_NAME
   }

   ```
4. 提交已启用交互式 Shell 和 VPC-SC 以及 VPC 对等互连的训练作业。

## 后续步骤

- 了解如何使用
  [Profiler](tensorboard-profiler.md)优化无服务器训练作业的性能。
- 详细了解 [Agent Platform 如何编排自定义 训练](understanding-training-service.md)。
- 了解[训练代码要求](code-requirements.md)。
