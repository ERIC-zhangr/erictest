---
title: "创建 Agent Platform Vizier 研究"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/vizier/using-vizier?hl=zh-cn
---

本页面介绍如何使用 Python 向 Agent Platform Vizier 发出 API 请求。如需了解 Agent Platform Vizier 的工作原理，请参阅 [Agent Platform Vizier 概览](overview.md)。

> 如需查看在更全面的工作流中优化多个目标的示例，请在以下任一环境中运行“优化多个目标”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/vizier/gapic-vizier-multi-objective-optimization.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fvizier%2Fgapic-vizier-multi-objective-optimization.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fvizier%2Fgapic-vizier-multi-objective-optimization.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/vizier/gapic-vizier-multi-objective-optimization.ipynb)

## 准备工作

1. 如果您使用的是本地 shell，请为您的用户账号创建本地身份验证凭证：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用的是 Cloud Shell，则无需执行此操作。

   如果系统返回身份验证错误，并且您使用的是外部身份提供方 (IdP)，请确认您已[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。
2. [安装 Agent Platform SDK for Python。](../start/client-libraries.md)

## 定义常量

如需定义常量，请运行以下命令，将 `REGION` 和 `PROJECT_ID` 替换为您的区域和项目 ID。创建您自己的研究名称或使用建议值。

```python
import json
import datetime
from google.cloud import aiplatform

REGION = "REGION"
PROJECT_ID = "PROJECT_ID"

# The following placeholder variables are automatically filled in.
STUDY_DISPLAY_NAME = '{}_study_{}'.format(PROJECT_ID.replace('-', ''), datetime.datetime.now().strftime('%Y%m%d_%H%M%S')) #@param {type: 'string'}
ENDPOINT = REGION + '-aiplatform.googleapis.com'
PARENT = 'projects/{}/locations/{}'.format(PROJECT_ID, REGION)
```

## 构建 API 请求

以下命令行 API 请求使用 Python 编写。

### 创建研究

研究是一系列实验或试验，可帮助您优化超参数或参数。

以下示例的目标是计算 `y = x^2` 的最大值，其中 `x` 的范围为 [-10. 10]。此示例只有一个参数，并使用一个计算函数来帮助演示如何使用 Agent Platform Vizier。

```python
param_x = {
    'parameter_id': 'x',
    'double_value_spec': {
        'min_value': -10.0,
        'max_value': 10.0
    }
}

metric_y = {
    'metric_id': 'y',
    'goal': 'MAXIMIZE'
}

study = {
    'display_name': STUDY_DISPLAY_NAME,
    'study_spec': {
      'algorithm': 'RANDOM_SEARCH',
      'parameters': [param_x],
      'metrics': [metric_y],
    }
}
```

如需使用研究配置创建研究，请通过 `VizierServiceClient` 发送以下请求。使用返回的 `STUDY_NAME` 来查询研究。

```python
vizier_client = aiplatform.gapic.VizierServiceClient(client_options=dict(api_endpoint=ENDPOINT))
study = vizier_client.create_study(parent=PARENT, study=study)
STUDY_NAME = study.name
```

### 查看您的研究

创建研究后，您可以在Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中的**实验**页面上找到该研究。

[转到“实验”页面](https://console.cloud.google.com/agent-platform/experiments?hl=zh-cn)

### 获取研究报告

如需获取研究，请发送以下请求。

```python
vizier_client.get_study({'name': STUDY_NAME})
```

### 列出研究

如需列出特定项目和区域中的研究，请发送以下请求：

```python
vizier_client.list_studies({'parent': PARENT})
```

### 获取建议的试验

如需从 Agent Platform Vizier 获得试验建议，请创建一个包含 `SUGGEST_COUNT` 和 `CLIENT_ID` 的请求。通过发送请求，将此信息传递给 Agent Platform Vizier。

使用以下命令创建请求。将 `SUGGEST_COUNT` 更改为您希望从每个请求中获得的建议数量。

```python
suggest_response = vizier_client.suggest_trials({
    'parent': STUDY_NAME,
    'suggestion_count': SUGGEST_COUNT,
    'client_id': CLIENT_ID
    })
```

`suggest_trials` 会启动长时间运行的操作来生成试验。通过其响应，您可以了解 Agent Platform Vizier 是否正在生成试验建议。

要等待返回的结果，请使用 `result()` 函数。

```python
suggest_response.result().trials
```

以下格式显示了示例试验。此试验建议为参数 `x` 使用值 `0.1`。

```bash
name: "TRIAL_ID"
state: ACTIVE
parameters {
  parameter_id: "x"
  value {
    number_value: 0.1
  }
}
start_time {
  seconds: 1618011215
}
```

使用上一个响应中的 `TRIAL_ID` 获取试验：

```python
vizier_client.get_trial({
        'name': TRIAL_ID
      })
```

### 评估效果

在收到试验建议后，您可以计算每个试验，并将每个结果记录为计算结果。

例如，如果您尝试优化的函数为 `y = x^2`，则使用试验提供的 `x` 的建议值来计算函数。
使用建议值 `0.1`，函数的计算结果为 `y = 0.1 * 0.1`，得数为 `0.01`。

### 添加计算结果

按照试验建议计算以获得计算结果后，将此计算结果添加到试验中。

使用以下命令存储测量结果并发送请求。在此示例中，将 `RESULT` 替换为测量值。如果您要优化的函数是 `y = x^2`，建议的 `x` 值为 `0.1`，则结果为 `0.01`。

```python
vizier_client.add_trial_measurement({
        'trial_name': TRIAL_ID,
        'measurement': {
            'metrics': [{'metric_id': 'y', 'value':RESULT }]
        }
    })
```

> **注意**：如果评估过程涉及多个步骤，且可以生成多个中间衡量结果，则可以使用不同的 `stepCount` 和 `metrics` 值对该方法进行多次调用。例如，如果您要训练机器学习模型，则可以针对每个[周期](https://developers.google.com/machine-learning/glossary?hl=zh-cn#epoch)报告中间计算结果。

### 完成试验

在为某个试验添加所有计算结果后，您必须通过发送命令完成试验。

完成试验后，您可以发送一个命令以仅完成试验，也可以发送命令来添加最终计算结果并完成试验。

### 不添加最终计算结果

如需完成试验且不添加最终计算结果，请发送以下请求。

```python
vizier_client.complete_trial({
      'name': TRIAL_ID
  })
```

### 添加最终计算结果

如需完成试验并添加最终计算结果，请使用以下命令，并将 `RESULT` 替换为最终计算结果。

```python
vizier_client.complete_trial({
      'name': TRIAL_ID
      'final_measurement': {
        'metrics': [{'metric_id': 'y', 'value': RESULT}]
      }
  })
```

### 列出试验

如需列出特定研究中的试验，请发送以下请求。

```python
vizier_client.list_trials({
    'parent': STUDY_NAME
})
```

完成所有待处理的试验后，您可以调用 `suggestTrials` 获得更多建议并重复试验计算过程。

### 列出最优试验

以下示例展示了 `list_optimal_trials`，它返回了多目标研究的最优试验，或单目标研究的最佳试验：

```python
vizier_client.list_optimal_trials({
    'parent': STUDY_NAME
})
```

## 后续步骤

- 查看相关[研究](../../reference/rest/v1/projects.locations.studies.md)的 REST 参考文档。
