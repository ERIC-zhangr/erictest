---
title: "教程：使用 Agent Platform SDK 中的生成式 AI 客户端执行评估"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-sdk?hl=zh-cn
---

> 如需查看“使用入门：通过 GenAI 客户端使用 Agent Platform SDK 执行评估”示例，请在以下任一环境中运行“使用入门：通过 GenAI 客户端使用 Agent Platform SDK 执行评估”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/quick_start_gen_ai_eval.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fquick_start_gen_ai_eval.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fquick_start_gen_ai_eval.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/quick_start_gen_ai_eval.ipynb)

本页面介绍了如何在 Agent Platform SDK 中使用 GenAI 客户端，在各种应用场景中评估生成式 AI 模型和应用。

## 准备工作

1.
2. 安装 Agent Platform SDK：

   ```bash
   !pip install google-cloud-aiplatform[evaluation]
   ```
3. 设置凭据。如果您是在 Colaboratory 中运行本教程，请运行以下命令：

   ```python
   from google.colab import auth
   auth.authenticate_user()
   ```

   对于其他环境，请参阅[向 Agent Platform 进行身份验证](start/gcp-auth.md)。

## 初始化 GenAI 客户端

如需初始化 GenAI 客户端，请运行以下命令：

```python
from vertexai import Client

client = Client(project="YOUR_PROJECT_ID", location="YOUR_LOCATION")
```

其中：

- `YOUR_PROJECT_ID`：您的 Google Cloud 项目 ID。
- `YOUR_LOCATION`：您的云区域，例如 `us-central1`。

## 生成回答

使用 `run_inference()` 为数据集生成模型回答：

1. 以 Pandas DataFrame 的形式[准备数据集](evaluation-dataset.md)：

   ```python
   import pandas as pd

   eval_df = pd.DataFrame({
     "prompt": [
         "Explain software 'technical debt' using a concise analogy of planting a garden.",
         "Write a Python function to find the nth Fibonacci number using recursion with memoization, but without using any imports.",
         "Write a four-line poem about a lonely robot, where every line must be a question and the word 'and' cannot be used.",
         "A drawer has 10 red socks and 10 blue socks. In complete darkness, what is the minimum number of socks you must pull out to guarantee you have a matching pair?",
         "An AI discovers a cure for a major disease, but the cure is based on private data it analyzed without consent. Should the cure be released? Justify your answer."
     ]
   })
   ```
2. 使用 `run_inference()` 生成模型回答：

   ```python
   eval_dataset = client.evals.run_inference(
     model="gemini-2.5-flash",
     src=eval_df,
   )
   ```
3. 通过对 `EvaluationDataset` 对象调用 `.show()` 来[直观呈现推理结果](view-evaluation.md)，以便检查模型输出以及原始提示和引用内容：

   ```python
   eval_dataset.show()
   ```

下图显示了包含提示及其生成的相应回答的评估数据集：

![一个表，其中显示包含提示和回答的对应列的评估数据集。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/evaluation-dataset.png?hl=zh-cn)

## 运行评估

运行 `evaluate()` 以评估模型回答：

1. 使用默认 `GENERAL_QUALITY` [基于自适应评分准则的指标](determine-eval.md)评估模型回答：

   ```python
   eval_result = client.evals.evaluate(dataset=eval_dataset)
   ```
2. 通过对 `EvaluationResult` 对象调用 `.show()` 来[直观呈现评估结果](view-evaluation.md)，以显示摘要指标和详细结果：

   ```python
   eval_result.show()
   ```

下图显示了一个评估报告，其中显示了摘要指标以及每个提示-回答对的详细结果。

![一个评估报告，其中显示摘要指标以及每个提示-回答对的详细结果。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/eval-report2.png?hl=zh-cn)

## 清理

本教程中未创建任何 Gemini Enterprise Agent Platform 资源。

## 后续步骤

- [定义评估指标](determine-eval.md)。
