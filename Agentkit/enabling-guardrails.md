本文介绍开启安全围栏服务的操作步骤。

## 使用限制

单个安全围栏服务资产最多支持被100个智能体运行时绑定。

## 费用说明

在 AgentKit 中开启安全围栏后，系统会通过大模型应用防火墙检测 Agent 的输入和输出。相关费用由大模型应用防火墙独立收取，AgentKit 不统一收取或代收。

费用主要包括**文本与图片检测费、安全代答费和日志存储费**，具体以实际用量及大模型应用防火墙账单为准。详情请参见[计费模式与价格详情](https://docs.volcengine.com/docs/LLM_Shield/Billingmodelandpricingdetails?lang=zh)。

## 前提条件

已[开启大模型防火墙服务](https://console.volcengine.com/omni-shield/llm-shield)。

## 开启安全围栏服务

**创建智能体运行时开启**

1. 登录[AgentKit控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“智能体运行时”。

3. 单击“创建智能体”按钮。

4. 在“高级配置”的“安全围栏服务”模块中，勾选“启用”。

   > * 如果是首次绑定，可选择自动创建，并输入名称，输入名称后，系统将自动为智能体运行时创建和绑定安全围栏服务。

   > * 如果需要更多防护策略，可单击“**自定义创建”按钮，** 前往[大模型防火墙资产管理](https://console.volcengine.com/omni-shield/llm-shield/region:llm-shield+cn-beijing/asset)进行自定义配置后进行切换。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b8ab116700af99c06d0d7bec4940a70f.png)

5. 配置其余参数完成智能体运行时创建操作，具体请参见[创建运行时（控制台）](https://www.volcengine.com/docs/86681/1844831)。

**为已有智能体运行时开启**

1. 登录[AgentKit控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“智能体运行时”。

3. 在智能体运行时列表中，单击目标智能体运行时的名称。

4. 选择“安全围栏”页签，并单击“启用”按钮。

   > **注意**

   > 预览模式下，仅 Latest 版本支持更新配置。请先将版本切换为 Latest，再进行操作。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_36be3c56f10674d6996b7fe17036410c.png)

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0503a549e7b37eead90dc5272e00a63b.png)

5. 在系统弹出的对话框中，勾选**启用**，并选择安全围栏服务的绑定方式：

   * **自动创建**：适用于暂无可用安全围栏服务的场景。选择该方式后，输入服务名称，并单击“确定”按钮，系统将自动创建安全围栏服务，并将其绑定到当前智能体运行时。

   * **选择已有**：适用于已创建安全围栏服务的场景。选择该方式后，从列表中选择需要绑定的服务。

   > 如需预先配置安全围栏服务，可单击“自定义创建”按钮；创建完成后，返回当前对话框并选择对应服务。配置完成后，单击“确定”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_5d1cca1de0e535101556af6f611de5e8.png)

6. 发布智能体运行时，使新配置生效：

   * 预览模式：单击“保存”按钮，保存配置。保存后，您可以基于 Latest 版本调试或[发布正式版本](https://www.volcengine.com/docs/86681/2173218)。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_79a8d2f15bc6f08432feeb6e4a97f717.png)

   * 非预览模式：更新配置后，还需要单击“立即发布”按钮，重新发布才能使新配置生效。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e83044746b0682e12d7762a1299a502b.png)

## 后续操作

启用后，您还需要在 Agent 中集成安全围栏服务，否则，提示词攻击防护、模型滥用防护、敏感数据防护、算力消耗防护等防护策略均不生效。详情请参见[在 Agent 中集成安全围栏](https://www.volcengine.com/docs/86681/2178840)。
