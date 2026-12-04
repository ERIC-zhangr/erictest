单次洞察由您手动触发，按需指定 Agent ** ** 运行轨迹的分析时间范围，对选定时间段内的一批运行轨迹进行集中分析，帮助您快速了解技能运行情况，发现执行过程中的异常、问题及潜在优化点。

适用于技能版本更新后的效果验证、近期异常排查，以及特定时段或问题场景的专项分析。按需灵活发起分析，无需持续运行或长期占用分析资源，实现**手动触发一次、批量分析一批轨迹**，让技能问题排查更加灵活、高效。

> **说明**

> 若希望按**固定周期自动分析**新增运行轨迹，可使用定时洞察，无需每次手动发起。[了解更多](https://docs.volcengine.com/docs/agentkit/schedule-insight-tuning?lang=zh)

## 前提条件

* 目标技能已产生运行轨迹。洞察基于实际运行记录进行分析，若技能尚未运行过，将无数据可供分析，运行轨迹的查看方式，请参见 [LLM Trace 分析](https://docs.volcengine.com/docs/observability/llm-trace-analysis?lang=zh)。

* 已准备可用的**模型来源**、**模型名称**及对应 **API Key，** 用于支撑洞察任务的分析推理。

   > **说明**

   > API Key 是访问模型服务的鉴权凭证，用于支撑技能和智能体在测试、调试及运行过程中的模型调用。

   |模型来源 |前提条件 |说明 |
   |---|---|---|
   |方舟模型广场 |已完成方舟 API Key 创建 |若模型来源选择方舟模型广场，请先完成方舟 API Key 创建。API Key 用于访问方舟模型服务，详情请参见  [获取 API Key 并配置](https://docs.volcengine.com/docs/ark/api-key?lang=zh)。 |
   |Coding Plan 个人版 |* 已开通或订阅 Coding Plan 个人版<br><br>* 已获取 Coding Plan 专属 API Key |若模型来源选择 **Coding Plan 个人版**，请完成以下准备：<br><br><br>* 已开通或订阅 Coding Plan 个人版套餐，关于套餐说明、适用范围和使用限制，请参见 [Coding Plan 个人版套餐概览](https://docs.volcengine.com/docs/ark/coding-plan-personal-plan-overview?lang=zh)。<br><br>* 已完成方舟 API Key 的创建，详情请参见 [获取 API Key 并配置](https://docs.volcengine.com/docs/ark/api-key?lang=zh)。 |
   |Agent Plan 个人版 |* 已开通或订阅 Agent Plan 个人版<br><br>* 已获取 Agent Plan 专属 API Key |若模型来源选择 **Agent Plan 个人版**，请完成以下准备：<br><br><br>* 开通或订阅 Agent Plan 个人版套餐。套餐说明、适用范围和订阅入口请参见 [Agent Plan 个人版套餐概览](https://docs.volcengine.com/docs/ark/agent-plan-personal-plan-overview?lang=zh)。<br><br>* 获取方式 Agent Plan 专属 API Key，详情请参见 [Agent Plan 个人版常见问题](https://docs.volcengine.com/docs/ark/agent-plan-personal-faq?lang=zh)。 |
   |AgentKit 模型网关 |已创建模型网关并获取对应 API Key |若模型来源选择 **AgentKit 模型网关**，请确保已在 AgentKit 中创建可用的 [模型服务](https://docs.volcengine.com/docs/agentkit/creating-model-service?lang=zh)，并获取模型网关的 **API Key。** <br><br>> **说明**<br><br><br>> **API Key**来源于已创建的模型服务对应的 **Proxy API Key**，不是上游模型供应商的原始 API Key。您需先在 AgentKit 中完成模型服务创建，并配置可用的 Proxy API Key。<br> |

## 操作说明

* **分析范围：** 单次洞察会分析该技能**所有版本**在所选时间范围内的运行记录，不区分版本来源。

* **时间范围：** 轨迹时间范围仅支持选择**最近 30 天**，超出该区间的运行记录不参与分析。

* **任务性质**：单次洞察为**一次性手动任务**，发起后即按当前配置执行，技能后续发布的新版本不会自动调整已发起任务的执行时间或分析范围。

## 操作步骤

### 步骤一：进入目标技能详情页

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 选择“技能”页签后，单击目标技能名称，进入详情页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1517143fa6bd85963183f9e2f1479bbe.png)

### 步骤二：发起单次洞察

1. 在技能详情页面，选择“洞察调优 \> 洞察问题”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_15bfda82617f01ca860b7f50e991d1be.png)

2. 在页面右上角，单击“发起单次洞察”按钮，参考下表，完成相关参数配置。

   |参数 |说明 |
   |---|---|
   |轨迹时间范围 |选择待分析运行记录的起止时间，系统将分析该技能所有版本在所选时间范围内的运行记录，最多持选择最近 30 天。 |
   |模型来源 |系统默认选用方舟模型广场内的模型，您可根据洞察任务的分析需求，单击**模型来源**下拉列表切换来源，以适配不同的推理能力需求。<br><br><br>> * 可根据任务复杂度、响应速度、输出风格等业务诉求选择合适模型，模型和选型推荐请参见 [模型广场](https://console.volcengine.com/ark/region:ark+cn-beijing/model?groupType=ModelGroups&vendor=Bytedance&view=DEFAULT_VIEW)。<br><br>> * 模型来源用于确定当前可选模型的展示范围以及对应的鉴权方式。切换模型来源后，系统会按新来源刷新**模型**下拉列表中的可选项。建议您在切换模型来源后，重新确认模型和凭据配置是否符合当前使用需求。<br><br><br>> **说明**<br><br><br>> 模型将**按 Token 用量计费**，费用详情请参见 [模型服务计费说明](https://www.volcengine.com/docs/ark/model-service-pricing)。<br><br><br>支持的模型来源：<br><br><br>* **方舟模型广场**<br><br>   适用于调用标准模型能力的场景。选择该来源后，您可以使用模型广场中当前账号已开通或已授权的模型，便于快速使用通用模型开展测试、调试或验证。<br><br>   > 模型选择范围由当前账号已开通或已授权的模型决定，详情请参见 [模型列表](https://docs.volcengine.com/docs/ark/model-list?lang=zh)。   <br>   <br><br>* **Coding Plan 个人版**<br><br>   适用于调用 Coding Plan 个人版套餐模型，主打代码生成、编程辅助等研发场景。选择该来源后，您可以使用 Coding Plan 个人版提供的模型能力。若当前技能主要用于代码理解、研发辅助等场景，建议优先选用。<br><br>   > 其适用范围和使用限制，请参见 [套餐概览](https://docs.volcengine.com/docs/ark/coding-plan-personal-plan-overview?_vtm_=0.0.c854860.d562002.0&lang=zh)。   <br>   <br><br>* **Agent Plan 个人版**<br><br>   适用于 Agent Plan 个人版套餐，擅长多步骤任务、智能体推理、任务规划等复杂 Agent 应用场景。选择该来源后，即可使用 Agent Plan 个人版提供的模型能力。若当前技能需要更强的任务拆解、长链路执行等，推荐选用。<br><br>   > Agent Plan 当前支持的模型范围，请参见 [查询 Agent Plan 支持的模型列表](https://docs.volcengine.com/docs/ark/list-ark-agent-plan-model-api?lang=zh)。   <br>   <br><br>* **AgentKit 模型网关**<br><br>   适用于通过统一网关管理模型调用、鉴权和流量治理的场景。选择该来源后，您可以通过 AgentKit 模型网关访问已接入的模型能力。若您希望统一管理上游模型供应商、隔离真实凭据、复用网关侧配置，或在团队/生产环境中以统一方式接入模型服务，推荐选用。 |
   |模型名称 |单击**模型名称**下拉列表，选择用于洞察分析的具体模型。<br><br>> **说明**<br><br><br>> 模型列表会**随所选模型来源动态变化**，仅展示当前来源下可用的模型。选择模型后，技能将在调试或运行时基于该模型发起请求。<br> |
   |  <br><br>API Key |系统默认已选择一个 API Key。单击 **API Key 下拉列表**按需切换为其他可用的火山方舟 API Key。<br><br>> API Key 是访问火山方舟模型服务的鉴权凭证，切换后技能将使用所选凭证发起模型请求。 |

3. 单击“确定”按钮，发起单次洞察。

## 后续步骤

* **查看洞察问题并调优**

   任务完成后，在**洞察问题**页签查看问题的优先级、所属技能版本、问题描述、修改建议、文件定位、出现次数及关联问题轨迹。建议优先处理高优先级问题，并通过关联轨迹核实问题的实际触发场景。具体操作，请参见 [定位洞察问题并调优](https://docs.volcengine.com/docs/agentkit/identify-insight-issues-smart-optimize?lang=zh)。

* **沉淀回归样本**

   如需将问题轨迹转化为长期可复用的回归样本，可单击**导出轨迹到评测集**，将关联轨迹导出至评测集，用于后续版本的回归验证。评测集的创建与使用，请参见 [创建数据集](https://docs.volcengine.com/docs/agentkit/create-dataset?lang=zh)‌。
