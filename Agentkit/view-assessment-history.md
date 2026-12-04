评估历史记录用于查看当前实验的历次运行情况。每次 [开始实验](https://docs.volcengine.com/docs/agentkit/start-stop-evaluation-experiment?lang=zh) 后，系统都会生成一条独立的运行记录，便于您回溯实验执行结果、对比不同时间点的评估表现，并进一步查看对应的评估报告。

通过历史记录，您可以快速了解某次实验的运行时间、执行状态、Case 数量和报告入口。如需深入分析，还可以进入评估报告页面查看汇总结果和逐条评估详情。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“评测 ** \>**  评估实验”。

3. 在评估实验列表中，单击“查看历史记录”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d4d10f4fd8b9529777e79c1d3b1979b5.png)

4. 在历史记录列表页，可查看该评估实验所有历史记录，包括 **成功 ** 和 **运行中 ** 的实验。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_42a664d82d197852a228b8e8268a0395.png)

5. **查看报告**：在目标运行记录所在行，单击“查看报告”按钮，可查看该条记录报告，包括评估结果汇总、逐条评估结果等。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e476a24c8ce33ce266ff1ac78d91f123.png)

   * 本次运行的基础信息：包括运行 ID、开始/结束时间、Case 数等。

   * 评估结果汇总：包括平均得分、耗时、失败率等。

   * 评估器结果汇总：包括评估方式、结果分布等。

   * 逐条评估结果：按 Case 展示评估结果与原因，单击目标 Case ID 可查看 Case 详情，包括评测结果、Agent 轨迹等。
