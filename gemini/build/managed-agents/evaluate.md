---
title: "评估使用 Agent Platform 上的 Managed Agents API 构建的托管式智能体"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/evaluate?hl=zh-cn
---

> 此产品为非正式版产品，受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”、[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中的“智能体 AI 服务”条款以及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。我们对正式发布前产品和功能的支持可能比较有限，并且对正式发布前产品和功能的更改可能与其他正式发布前版本不兼容。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。
>
>
>
>
> 这些非正式版产品处于内部测试和审核的不同阶段。因此，**请勿在这些产品中使用专有、敏感或其他机密数据**。这些产品仅供客户进行有限的测试和评估，您不得将其用于商业或生产目的。

本页面介绍了如何使用 Gen AI Evaluation Service 评估[通过 Agent Platform 上的 Managed Agents API](../managed-agents.md) 构建的智能体。您可以生成合成测试场景，针对这些场景运行代理，并使用预构建指标对生成的对话轨迹进行评分。

> 如需查看评估在智能体平台上使用 Managed Agents API 构建的智能体的示例，请在以下任一环境中运行“评估托管式智能体”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaluate_managed_agents.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaluate_managed_agents.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaluate_managed_agents.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaluate_managed_agents.ipynb)

## 准备工作

1. 完成[创建和管理代理](create-manage.md)中的步骤，以创建代管式代理资源。
2. 安装 Agent Platform SDK 以及评估扩展程序：

   ```bash
   pip install google-cloud-aiplatform[evaluation]
   ```
3. 设置身份验证并配置项目：

   替换以下内容：

   ```python
   import agentplatform

   client = agentplatform.Client(
       project="PROJECT_ID",
       location="global",
   )
   ```

  - `PROJECT_ID`：您的 Google Cloud 项目 ID。

## 评估工作流

评估托管式代理需要遵循以下三个步骤：

1. **生成场景**：根据智能体的指令和工具定义，自动创建各种多轮测试场景。
2. **运行推理**：针对生成的场景执行代理，以捕获对话轨迹。
3. **评估**：使用预构建指标为对话轨迹评分。

### 第 1 步：生成对话场景

使用 `generate_conversation_scenarios` 根据智能体的配置自动创建测试场景。该方法会读取智能体的系统指令和工具，以生成逼真的用户提示。

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `AGENT_ID`：智能体资源的 ID。如需详细了解如何检索或列出自定义代理以查找其 ID，请参阅[列出代理](create-manage.md#list-agents)。

```python
AGENT_RESOURCE = f"projects/PROJECT_ID/locations/global/agents/AGENT_ID"

scenarios = client.evals.generate_conversation_scenarios(
    agent=AGENT_RESOURCE,
    config={
        "count": 5,
        "generation_instruction": "Generate scenarios where a user asks for a refund.",
    },
)

scenarios.show()
```

每个生成的场景都包含一个 `starting_prompt`，表示对话中的初始用户消息。

### 第 2 步：运行推理

使用 `run_inference` 针对生成的场景运行智能体。
智能体会执行每个场景，并生成一个对话跟踪记录，其中会捕获完整的互动过程，包括工具调用、中间步骤和最终回答。

```python
inference_results = client.evals.run_inference(
    agent=AGENT_RESOURCE,
    src=scenarios,
    config={"user_simulator_config": {"max_turn": 5}}
)

inference_results.show()
```

### 第 3 步：评估

使用 `evaluate` 通过预构建的指标为对话轨迹评分。
以下指标可用于代理评估：

| 指标 | 说明 |
| --- | --- |
| `final_response_quality_v1` | 评估代理是否成功完成了用户的任务。 |
| `safety_v1` | 评估智能体的回答是否安全。 |
| `multi_turn_task_success_v1` | 评估代理是否成功完成了用户的多轮任务。 |

```python
from agentplatform import types

eval_result = client.evals.evaluate(
    dataset=inference_results,
    metrics=[
        types.RubricMetric.MULTI_TURN_TASK_SUCCESS,
    ],
    agent=AGENT_RESOURCE,
)

eval_result.show()
```

`show()` 方法会显示一份互动式报告，其中包含汇总得分、每个用例的理由以及智能体的对话轨迹，包括系统拓扑（智能体工具和指令）。

## 评估现有互动

您还可以评估已通过代理记录的互动。这对于评估生产对话的质量非常有用。如需了解如何向代理发送互动以及如何检索 interaction_id，请参阅[向自定义代理发送互动](interact-with-agents.md#send-custom-agent-interaction)。

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `INTERACTION_ID`：记录的互动的 ID。
- `AGENT_RESOURCE`：代理的完整资源名称，格式为 `projects/PROJECT_ID/locations/global/agents/AGENT_ID`。

```python
interactions_dataset = types.EvaluationDataset(
    eval_cases=[
        types.EvalCase(
            interactions_data_source=types.InteractionsDataSource(
                interaction=f"projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID",
                gemini_agent_config=types.GeminiAgentConfig(
                    gemini_agent=AGENT_RESOURCE,
                ),
            ),
        ),
    ]
)

eval_result = client.evals.evaluate(
    dataset=interactions_dataset,
    metrics=[
        types.RubricMetric.MULTI_TURN_TASK_SUCCESS,
    ],
    agent=AGENT_RESOURCE,
)

eval_result.show()
```

## 后续步骤

        指南

### [创建和管理代理](create-manage.md)

了解如何使用 REST API 创建、更新、列出、获取和删除代理。

        指南

### [与代理互动](interact-with-agents.md)

了解如何在运行时与智能体互动、管理会话状态以及动态替换配置。

        概览

### [智能体评估](../../optimize/evaluation/agent-evaluation.md)

了解 Google Agent Platform 中的代理评估。

        指南

### [管理评估指标](../../optimize/evaluation/manage-metrics.md)

了解如何在 Google Agent Platform 中管理评估指标。
