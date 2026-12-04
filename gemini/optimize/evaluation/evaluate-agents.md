---
title: "评估智能体"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents?hl=zh-cn
---

借助此功能，您可以评估 AI 智能体。您可以使用 [Gen AI Evaluation Service](../../models/evaluation-overview.md) 来衡量和改进智能体的性能、安全性和质量。

## 评估类型

| 评估类型 | 使用场景 | 频率 |
| --- | --- | --- |
| **快速评估** | 测试新的代理逻辑或模型更改。 | 频繁（开发） |
| **测试用例评估** | 针对特定数据集的回归测试。 | 已安排（CI/CD） |
| **在线监控** | 跟踪生产代理部署的质量。 | 持续（生产环境） |

## 评估工作流

您可以使用 **Google Cloud 控制台**或 **Agent Platform SDK** 评估智能体。

### Google Cloud 控制台

如需针对代理部署运行基本评估，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 **Agent Platform > 智能体**页面。
2. 在左侧导航菜单中，选择**部署**，然后选择您的代理。

   [转到部署](https://console.cloud.google.com/agent-platform/runtimes?hl=zh-cn)
3. 选择**信息中心**标签页，然后选择**评估**子部分。
4. 点击**新评估**。
5. 按照提示定义测试用例并选择指标。
6. 点击**运行评估**。

如需查看更详细的指南，请参阅[运行离线评估](evaluate-offline.md)或[使用在线监控器进行持续评估](evaluate-online.md)。

### Agent Platform SDK

智能体改进工作流基于**质量飞轮**构建，这是一个持续的评估、分析和优化循环。您可以评估代理的性能，分析结果以找出失败的集群，然后优化提示或配置以解决这些问题。此迭代流程有助于您主动检测并解决性能差距。

#### 准备工作

1. 安装 **Agent Platform SDK** 以及所需的扩展程序：

   ```bash
   pip install google-cloud-aiplatform[adk,evaluation]
   ```
2. 初始化 **Agent Platform SDK** 客户端：

   ```python
   import vertexai
   from vertexai import Client

   client = Client(project="YOUR_PROJECT_ID", location="YOUR_LOCATION")
   ```

   其中：

  - `YOUR_PROJECT_ID`：您的 Google Cloud 项目 ID。
  - `YOUR_LOCATION`：您的云区域，例如 `us-central1`。

#### 1. 定义评估案例（用户模拟）

您可以使用**用户模拟**功能，根据智能体的指令生成合成的多轮对话方案，而无需手动编写测试用例。

```python
# Generate scenarios from agent info
eval_dataset = client.evals.generate_conversation_scenarios(
    agent_info=my_agent_info,
    config={
        "count": 5,
        "generation_instruction": "Generate scenarios where a user asks for a refund.",
    },
)
```

如需了解详情，请参阅 [**Agent Platform SDK** 参考文档](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai._genai.evals.Evals?hl=zh-cn#vertexai__genai_evals_Evals_generate_conversation_scenarios)。

#### 2. 运行推理

针对您的代理执行评估测试用例，以捕获**轨迹**。

```python
# Generate behavior traces using a multi-turn user simulator
traces = client.evals.run_inference(
    agent=my_agent,
    src=eval_dataset,
    config={"user_simulator_config": {"max_turn": 5}}
)
```

#### 3. 计算指标（自动评分器）

使用**多轮自动评估器**对捕获的轨迹进行评分。这些评估人员会分析完整的对话历史记录，以验证指令遵循情况和工具使用情况。

```python
# Evaluate the traces using multi-turn metrics
eval_result = client.evals.evaluate(
    traces=traces,
    metrics=[
        "MULTI_TURN_TASK_SUCCESS",
        "MULTI_TURN_TOOL_USE_QUALITY"
    ]
)
```

#### 4. 进行分析（故障集群）

系统会自动将失败的评估分组到**损失集群**中，以识别关键的代理问题。

```python
# Identify the top failure patterns in the results
loss_clusters = client.evals.generate_loss_clusters(eval_result=eval_result)
```

#### 5. 优化智能体

最后，使用 **Optimizer** 服务根据失败数据以编程方式优化智能体的系统指令或工具说明。

```python
# Automatically refine the system prompt to fix identified issues
optimize_result = client.optimizer.optimize(
    targets=["system_prompt"],
    benchmark=eval_result,
    tests=eval_dataset
)
```

## 后续步骤

- [运行离线评估](evaluate-offline.md)
- [查看评估结果](view-results.md)
- 详细了解 [Gen AI Evaluation Service](../../models/evaluation-overview.md)
