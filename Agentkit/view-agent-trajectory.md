Agent 轨迹用于记录并展示 AI Agent 从接收请求到生成响应的完整执行过程。通过该功能，您可以查看 Agent 在实际运行过程中的输入与输出信息、执行步骤、工具调用、模型响应，以及耗时和 Token 消耗等关键指标，从而分析 Agent 的决策逻辑，定位推理异常、工具调用失败或响应耗时过长等问题。

同时，Agent 轨迹页面还支持基于真实线上运行记录进行检索、筛选和深入查看，帮助您从线上问题案例中沉淀可复用的评测样本，为后续评测、回归验证和效果优化提供依据。

## 背景信息

**Step** 是 Agent 执行轨迹中的最小执行单元，按执行顺序从 1 开始递增编号。每个 Step 对应 Agent 在一次任务中的一项具体操作，例如接收用户输入、调用模型进行推理、执行工具调用，或生成中间结果与最终响应。

通过 Step 级别的轨迹拆解，您可以更细粒度地分析一次请求的执行路径，定位问题出现在哪一个环节，并结合耗时、Token 消耗、模型调用和工具调用信息，对 Agent 的效果与性能进行排查。

## 前提条件

在查看 Agent 轨迹前，请确保已将 LLM 相关应用接入 AI 应用监控，并能够正常上报观测数据。不同语言的接入方式有所不同，详情请参见 [接入方式](https://www.volcengine.com/docs/observability/overview-of-ai-application-monitoring)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“评测 ** \>**  数据中心”。

3. 单击“Agent 轨迹”页签。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8931a0fac96446f732353616f8c08f64.png)

4. 在“Agent 轨迹”页面中，查看指定时间范围内的 Agent 运行记录和统计信息，包括输入与输出内容、耗时和 Token 消耗等关键数据。您还可以结合页面提供的搜索、筛选等能力，快速定位目标轨迹，进一步查看单条轨迹的执行详情和各步骤信息，详情请参见 [Agent 轨迹](https://docs.volcengine.com/docs/observability/agent-trace-1?lang=zh)。

## 后续步骤

您还可以将在线运行过程中产生的 Agent 轨迹回流生成 [数据集](https://docs.volcengine.com/docs/agentkit/create-dataset?lang=zh)，并基于该数据集 [发起评估实验](https://docs.volcengine.com/docs/agentkit/create-evaluation-experiment?lang=zh)。

> **说明**

> 通过这种方式，可以将真实业务场景中的运行样本沉淀为标准化评测数据，用于后续评测内容配置和实验执行，从而持续验证 Agent 在实际场景下的效果、稳定性和性能表现。
