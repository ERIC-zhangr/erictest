当业务评估标准发生变化，或现有评估逻辑需要优化时，您可以编辑评估器，调整基础信息、评估方式、评估代码或评估规则等相关配置。

## 使用限制

* 仅支持编辑 ** Latest 草稿版本**，已发布的历史正式版本不允许修改。

* 评估器创建后，其类型即被固定，不支持在编辑过程中更换评估器类型。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“评测 ** \>**  评估器中心”。

3. 在目标评估器操作列，单击“编辑”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_700c1d6da849b026c0de11280b4c169e.png)

4. 修改相关参数，各配置项的详细说明，请参见 [创建评估器](https://docs.volcengine.com/docs/agentkit/self-builtevaluator)。

5. 修改完成后，单击“保存并发布”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_55806cc9202059bf8b20139be91f0734.png)

6. 在弹出的发布面板中，确认或修改版本号和版本说明。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f5cd1b9024b4df1cecb067814ec95147.png)

7. 单击“确定”按钮，系统将保存当前 **Latest（可编辑）**  配置，并基于本次修改发布对应的正式版本。

   > **说明**

   > 创建完成后，您可以在 [查看评估器](https://docs.volcengine.com/docs/agentkit/view-self-built-evaluator?lang=zh) 中查看该评估器的版本信息。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0bc2f67268560651dcba14209548685b.png)

   * > Latest（可编辑） 为当前可继续修改的草稿版本，可按需通过编辑持续调整。

   * > 正式版本发布后为只读状态，不支持直接修改，但可直接在评估实验中引用。

## 后续步骤

1. **调试评估器（可选）** ：通过手工输入或数据集样本验证修改后的评估逻辑和结果。具体操作，请参见 [调试评估器](https://docs.volcengine.com/docs/agentkit/debug-evaluator?lang=zh)。

2. **在评估实验中使用评估器**：在评估实验中选择评估器，对数据集中的 Case 或已有运行结果进行批量评测。具体操作，请参见 [创建评估实验](https://docs.volcengine.com/docs/agentkit/create-evaluation-experiment?lang=zh) 或 [快速实验](https://docs.volcengine.com/docs/agentkit/quick-experiment?lang=zh)。
