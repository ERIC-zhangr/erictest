AgentKit 提供多种内置评估器模板，帮助您快速配置常见场景的评估规则，减少从零编写规则或代码的工作量。本文介绍如何查看内置模板，并基于模板创建符合业务需求的评估器。

## 什么是内置评估器模板

内置评估器模板是 AgentKit 提供的评估配置参考，包含评估器类型、评估方式、输出字段及相应的评估逻辑。您可以基于模板创建副本，确认并调整配置后保存为自己的评估器，再用于评估实验。

内置模板包含 **Agent 评估器模板**和 **Code 评估器模板**，覆盖任务完成度、工具选择合理性、回答忠实度、敏感信息检测、字符串匹配及 JSON 格式校验等场景。

|**模板类型** |**适用场景** |
|---|---|
|Agent 评估器模板 |适用于需要理解语义、分析执行过程或综合判断回答质量等场景。 |
|Code 评估器模板 |适用于判断规则明确，可以通过代码完成格式校验、内容匹配或关键词检测。 |

## 查看并**基于内置模板创建评估器**

### 步骤一：查看内置模板

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“评测 ** \>**  评估器中心”。

3. 在页面右上角，单击“内置模板”按钮，可查看当前内置的所有评估器模板。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dc5f1dfe94d2e59459d1f83a079341bf.png)

4. 单击目标模板名称，可查看该评估器详情，包括当前配置、评估规则或评估代码。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_72a4a3f109386829d7e2da92b902d0a4.png)

### 步骤二：基于内置模板创建评估器

当评测场景与系统内置评估方向匹配、希望减少评估规则开发工作量时，可以基于内置模板快速创建评估器。选定模板生成副本后，将继承模板的基础评测配置，支持**按需调整以适配业务**。

> **说明**

> 创建副本后，您可以根据业务要求进一步调整任意评估参数。

1. 选择符合评测目标的模板，并单击“创建副本”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_593daa0055f5bbd5949f266c59a2a068.png)

2. 按需调整相关参数，详情请参见 [创建评估器](https://docs.volcengine.com/docs/agentkit/self-builtevaluator)。

3. 确认参数配置无误后，选择保存方式：

   * **创建草稿评估器**：单击“创建草稿评估器”按钮，系统将仅生成该评估器的 **Latest（可编辑）** 。此方式适用于配置尚未最终确定，后续仍需继续完善或调试评估逻辑的场景。

   * **创建并发布评估器**：单击“创建并发布评估器”按钮，系统将同时生成 **Latest（可编辑）** 及首个正式版本 **V1.0.0（正式版本）** 。此方式适用于配置已经确认、可直接用于评估实验的场景。

   > **说明**

   > 创建完成后，您可以在 [查看评估器](https://docs.volcengine.com/docs/agentkit/view-evaluator?lang=zh) 中查看该评估器的版本信息。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0bc2f67268560651dcba14209548685b.png)

   * > Latest（可编辑） 为当前可继续修改的草稿版本，可按需通过编辑持续调整。

   * > 正式版本发布后为只读状态，不支持直接修改，但可直接在评估实验中引用。

### 后续步骤

评估器创建并发布完成后，您即可在评估实验、快速实验中选用该自定义评估器开展评测，具体操作，请参见 [创建评估实验](https://docs.volcengine.com/docs/agentkit/create-evaluation-experiment?lang=zh) 或 [快速实验](https://docs.volcengine.com/docs/agentkit/quick-experiment?lang=zh)。

## 使用内置评估器

对于 Agent 任务完成度、回答质量、字符串匹配和 JSON 格式校验等常见评测场景，您可以复用 AgentKit 提供的内置评估器模板，减少从零编写评估规则或代码的工作量，具体操作，请参见 [创建评估实验](https://docs.volcengine.com/docs/agentkit/create-evaluation-experiment?lang=zh) 或 [快速实验](https://docs.volcengine.com/docs/agentkit/quick-experiment?lang=zh)。
