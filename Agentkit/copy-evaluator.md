当您需要复用已有评估配置，或基于现有评估器调整业务规则时，可以通过复制快速创建新的评估器，减少重复配置工作。

## 适用场景

* **复用评估配置**：已有评估器与新场景的评测要求相近，希望在现有配置基础上进行少量调整。

* **验证不同评估方案**：基于已有评估器创建副本，调整评估规则、评分标准或模型配置，用于对比不同方案的评估效果。

* **适配新的业务要求**：保留原评估器，通过副本补充新的业务判断条件，避免直接修改原有配置。

## 操作说明

复制评估器时，系统会根据原评估器的发布情况确定复制来源：

* **已发布过正式版本**：仅复制**最近一次发布的正式版本配置**，Latest（可编辑）中尚未发布的修改不会包含在副本中。如需复制这些修改，请先发布新版本，再执行复制。

* **从未发布正式版本**：复制当前 Latest（可编辑）版本的配置。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“评测 ** \>**  评估器中心”。

3. 在目标评估器操作列，单击“复制”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1181574a87d9e368924d169805df85b5.png)

4. 检查评估器各项配置是否匹配您的业务评测要求，按需调整修改，各配置项的详细说明，请参见 [创建评估器](https://docs.volcengine.com/docs/agentkit/self-builtevaluator)。

5. 确认参数配置无误后，选择保存方式：

   * **创建草稿评估器**：单击“创建草稿评估器”按钮，系统将仅生成该评估器的 **Latest（可编辑）** 。此方式适用于配置尚未最终确定，后续仍需继续完善或调试评估逻辑的场景。

   * **创建并发布评估器**：单击“创建并发布评估器”按钮， 系统将保存当前 **Latest（可编辑）**  配置的同时发布对应的正式版本。此方式适用于配置已经确认、可直接用于评估实验的场景。

   > **说明**

   > 创建完成后，您可以在 [查看评估器](https://docs.volcengine.com/docs/agentkit/view-evaluator?lang=zh) 中查看该评估器的版本信息。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0bc2f67268560651dcba14209548685b.png)

   * > Latest（可编辑） 为当前可继续修改的草稿版本，可按需通过编辑持续调整。

   * > 正式版本发布后为只读状态，不支持直接修改，但可直接在评估实验中引用。

## 后续步骤

1. **调试评估器（可选）** ：通过手工输入或数据集样本验证评估逻辑和结果，按需调整配置。具体操作，请参见 [调试评估器](https://docs.volcengine.com/docs/agentkit/debug-evaluator?lang=zh)。

2. **在评估实验中使用评估器**：在评估实验中选择评估器，对数据集中的 Case 或已有运行结果进行批量评测。具体操作，请参见 [创建评估实验](https://docs.volcengine.com/docs/agentkit/create-evaluation-experiment?lang=zh) 或 [快速实验](https://docs.volcengine.com/docs/agentkit/quick-experiment?lang=zh)。
