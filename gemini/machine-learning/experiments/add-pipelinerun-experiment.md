---
title: "将流水线运行作业添加到实验"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/add-pipelinerun-experiment?hl=zh-cn
---

您可以使用 Google Cloud 控制台或 Agent Platform SDK for Python 将流水线运行作业添加到实验或实验运行作业中。

### Google Cloud 控制台

    按照以下说明运行机器学习流水线，并使用 Google Cloud 控制台将该流水线与实验关联，此外还可以选择与实验运行作业关联。实验运行只能通过 Agent Platform SDK for Python 创建（请参阅[创建和管理实验运行](create-manage-exp-run.md#vertex-ai-sdk-for-python)）。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**流水线**页面。

   [前往“流水线”页面](https://console.cloud.google.com/agent-platform/pipelines?hl=zh-cn)
2. 在**区域**下拉列表中，选择要在其中创建流水线的区域。
3. 点击 **add_box 创建运行**以打开**创建流水线运行**窗格。
4. 指定以下**运行详情**。

  - 在**文件**字段中，点击**选择**打开文件选择器。
                导航到要运行的已编译流水线 JSON 文件，选择流水线，然后点击**打开**。
  - **流水线名称**默认为您在流水线定义中指定的名称。您也可以指定其他**流水线名称**。
  - 指定**运行名称**以唯一标识此流水线运行。

5. 如需指定此流水线运行使用自定义服务账号、客户管理的加密密钥或对等互连 VPC 网络，请点击**高级选项**（可选）。
   按照以下说明配置高级选项，例如自定义服务账号。

  - 如需指定服务账号，请从**服务账号**下拉列表中选择一个服务账号。

                如果您未指定服务账号，Agent Platform Pipelines 将使用默认 Compute Engine 服务账号运行流水线。

                详细了解[配置用于 Agent Platform Pipelines 的服务账号](../pipelines/configure-project.md#service-account)。
  - 如需使用客户管理的加密密钥 (CMEK)，请选择**使用客户管理的加密密钥**。此时会显示**选择客户管理的密钥**下拉列表。在**选择客户管理的密钥**下拉列表中，选择要使用的密钥。
  - 如需在此流水线运行中使用对等互连的 VPC 网络，请在**对等互连的 VPC 网络**框中输入 VPC 网络名称。

6. 点击**继续**。

         此时会显示 **Cloud Storage** 位置和**流水线参数**窗格。
7. 点击**提交**以创建流水线运行。
8. 提交流水线后，它将显示在流水线的 Google Cloud 控制台表中。
9. 在与流水线关联的行中，点击 more_vert **查看更多 > 添加到实验**
10. 点击**保存**。

#### 使用 Google Cloud 控制台将流水线运行作业与实验运行作业进行比较

1. 在 Google Cloud 控制台中，前往**实验**页面。

   [前往“实验”页面](https://console.cloud.google.com/agent-platform/experiments?hl=zh-cn)。

           实验列表会显示在**实验**页面中。
2. 选择要在其中添加流水线运行作业的实验。
   此时会显示运行作业列表。
3. 选择要比较的运行，然后点击**比较**
4. 点击**添加运行作业**按钮。此时会显示运行作业列表。
5. 选择要添加的流水线运行作业。系统会添加运行作业。

### Agent Platform SDK for Python {:#sdk-add-pipeline-run}

以下示例使用 [PipelineJob](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob?hl=zh-cn) API。

### 将流水线运行作业与实验关联

此示例展示了如何将流水线运行与实验关联。如果要比较流水线运行，您应将流水线运行与实验关联。请参阅 Agent Platform SDK for Python 参考文档中的 [`init`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform?hl=zh-cn#google_cloud_aiplatform_init)。

### Python

```python
from typing import Any, Dict, Optional

from google.cloud import aiplatform

def log_pipeline_job_to_experiment_sample(
    experiment_name: str,
    pipeline_job_display_name: str,
    template_path: str,
    pipeline_root: str,
    project: str,
    location: str,
    parameter_values: Optional[Dict[str, Any]] = None,
):
    aiplatform.init(project=project, location=location)

    pipeline_job = aiplatform.PipelineJob(
        display_name=pipeline_job_display_name,
        template_path=template_path,
        pipeline_root=pipeline_root,
        parameter_values=parameter_values,
    )

    pipeline_job.submit(experiment=experiment_name)
```

- `experiment_name`：提供实验的名称。
          如要找到实验列表，您可以在 Google Cloud 控制台的侧边导航栏中选择**实验**。
- `pipeline_job_display_name`：此流水线的用户定义名称。
- `template_path`：PipelineJob 或 PipelineSpec JSON 或 YAML 文件的路径。此路径可以是本地路径或 Cloud Storage URI。示例：“gs://project.name”
- `pipeline_root`：流水线输出的根。默认为暂存存储桶。
- `parameter_values`：从运行时参数名称到控制流水线运行作业的值的映射。
- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面中找到这些 ID。
- `location`：请参阅[可用位置列表](../general/locations.md)。

### 将流水线运行作业与实验运行作业关联

提供的示例包括将流水线运行作业与实验运行作业关联。

使用场景：

- 进行本地模型训练，然后对该模型运行评估（评估通过使用流水线完成）。在这种情况下，您需要将流水线运行中的评估指标写入 experimentRun
- 多次重新运行同一流水线。例如，如果您更改输入参数，或者一个组件发生故障并且您需要再次运行它。

将流水线运行与实验运行关联时，参数和指标不会自动提供，需要使用 [Logging API](log-data.md) 手动记录。

注意：将可选的 `resume` 参数指定为 `TRUE` 时，先前启动的运行会继续。如果未指定，则 `resume` 默认为 `FALSE`，并创建一个新的运行。

请参阅 Agent Platform SDK for Python 参考文档中的 [`init`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform?hl=zh-cn#google_cloud_aiplatform_init)、[`start_run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatformm?hl=zh-cn#google_cloud_aiplatform_start_run) 和 [`log`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform?hl=zh-cn#google_cloud_aiplatform_log)。

### Python

```python
from google.cloud import aiplatform

def log_pipeline_job_sample(
    experiment_name: str,
    run_name: str,
    pipeline_job: aiplatform.PipelineJob,
    project: str,
    location: str,
):
    aiplatform.init(experiment=experiment_name, project=project, location=location)

    aiplatform.start_run(run=run_name, resume=True)

    aiplatform.log(pipeline_job=pipeline_job)
```

- `experiment_name`：提供实验的名称。
          如要找到实验列表，您可以在 Google Cloud 控制台的侧边导航栏中选择**实验**。
- `run_name`：指定运行作业名称。
- `pipeline_job`：Agent Platform PipelineJob
- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面找到这些信息。
- `location`：请参阅[可用位置列表](../general/locations.md)。

## 在 Google Cloud 控制台中查看流水线运行作业列表

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**流水线**页面。

   [前往“流水线”页面](https://console.cloud.google.com/agent-platform/pipelines?hl=zh-cn)
2. 确保您位于正确的项目中。
3. 与项目的流水线运行作业关联的实验和运行作业列表分别显示在**实验**和**实验运行作业**列中。

![Agent Platform 实验列表](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/pipeline-exp-run.png?hl=zh-cn)

## Codelab

- [充分利用实验：使用 Agent Platform 管理机器学习实验](https://codelabs.developers.google.com/vertex_experiments_pipelines_intro?hl=zh-cn#0)

  此 Codelab 涉及使用 Gemini Enterprise Agent Platform 构建一个在 TensorFlow 中训练自定义 Keras 模型的流水线。Vertex AI Experiments 用于跟踪和比较实验运行，以确定哪种超参数组合可获得较佳性能。

## 后续步骤

- [将数据记录到实验运行作业中](log-data.md)

## 相关笔记本示例

- [比较流水线运行作业](user-journey/uj-compare-pipeline-runs.md)
