---
title: "教程：使用 Python SDK 执行评估"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-quickstart?hl=zh-cn
---

# 教程：使用 Python SDK 执行评估

> 如需查看 Agent Platform Python SDK for Gen AI Evaluation Service 使用入门示例，请在以下任一环境中运行“Agent Platform Python SDK for Gen AI Evaluation Service 使用入门”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaltask_approach%2Fintro_to_gen_ai_evaluation_service_sdk.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaltask_approach%2Fintro_to_gen_ai_evaluation_service_sdk.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb)

本页面介绍了如何使用 Agent Platform SDK for Python 通过 Gen AI Evaluation Service 执行基于模型的评估。

## 准备工作

1.
2. 安装包含 Gen AI Evaluation Service 依赖项的 Agent Platform SDK for Python：

   ```bash
   !pip install google-cloud-aiplatform[evaluation]
   ```
3. 设置凭据。如果您是在 Colaboratory 中运行本快速入门，请运行以下命令：

   ```python
   from google.colab import auth
   auth.authenticate_user()
   ```

   对于其他环境，请参阅[向 Agent Platform 进行身份验证](../machine-learning/authentication.md#client-libraries)。

## 导入库

导入您的库并设置项目和位置。

```python
import pandas as pd

import vertexai
from vertexai.evaluation import EvalTask, PointwiseMetric, PointwiseMetricPromptTemplate
from google.cloud import aiplatform

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"
EXPERIMENT_NAME = "EXPERIMENT_NAME"

vertexai.init(
    project=PROJECT_ID,
    location=LOCATION,
)
```

请注意，`EXPERIMENT_NAME` 只能包含小写字母数字字符和连字符（最多 127 个字符）。

## 根据您的条件设置评估指标

以下指标定义根据两个条件（`Fluency` 和 `Entertaining`）评估大型语言模型生成的文本质量。该代码使用以下两个条件定义名为 `custom_text_quality` 的指标：

```python
custom_text_quality = PointwiseMetric(
    metric="custom_text_quality",
    metric_prompt_template=PointwiseMetricPromptTemplate(
        criteria={
            "fluency": (
                "Sentences flow smoothly and are easy to read, avoiding awkward"
                " phrasing or run-on sentences. Ideas and sentences connect"
                " logically, using transitions effectively where needed."
            ),
            "entertaining": (
                "Short, amusing text that incorporates emojis, exclamations and"
                " questions to convey quick and spontaneous communication and"
                " diversion."
            ),
        },
        rating_rubric={
            "1": "The response performs well on both criteria.",
            "0": "The response is somewhat aligned with both criteria",
            "-1": "The response falls short on both criteria",
        },
    ),
)
```

## 准备数据集

添加以下代码以准备数据集：

```python
responses = [
    # An example of good custom_text_quality
    "Life is a rollercoaster, full of ups and downs, but it's the thrill that keeps us coming back for more!",
    # An example of medium custom_text_quality
    "The weather is nice today, not too hot, not too cold.",
    # An example of poor custom_text_quality
    "The weather is, you know, whatever.",
]

eval_dataset = pd.DataFrame({
    "response" : responses,
})
```

## 使用数据集运行评估

运行评估：

```python
eval_task = EvalTask(
    dataset=eval_dataset,
    metrics=[custom_text_quality],
    experiment=EXPERIMENT_NAME
)

pointwise_result = eval_task.evaluate()
```

在 `metrics_table` Pandas DataFrame 中查看每个回答的评估结果：

```python
pointwise_result.metrics_table
```

## 清理

为避免因本页中使用的资源导致您的 Google Cloud 账号产生费用，请按照以下步骤操作。

删除评估创建的 `ExperimentRun`：

```python
aiplatform.ExperimentRun(
    run_name=pointwise_result.metadata["experiment_run"],
    experiment=pointwise_result.metadata["experiment"],
).delete()
```

## 后续步骤

- [定义评估指标](determine-eval.md)。
- [准备评估数据集](evaluation-dataset.md)。
