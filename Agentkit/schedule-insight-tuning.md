定时洞察支持按固定周期自动分析技能各版本的运行轨迹，持续发现运行过程中的潜在问题，帮助您长期跟踪技能质量。

## 适用场景

* **开启定时洞察**：系统按照固定周期自动执行洞察分析，持续监控技能运行情况，无需每次手动发起。适用于需要长期跟踪技能质量的场景。

* **关闭定时洞察**：停止当前运行的定时洞察任务，并取消后续计划任务。已有洞察结果和执行历史会继续保留，且不影响单次洞察，您仍可按需手动发起分析。适用于技能正在调试或改版、想先逐次手动验证，或需要控制洞察消耗的场景。

## 开启定时洞察

> **注意**

* > 洞察任务需调用模型进行分析。开启定时洞察，系统每 **6** 小时自动执行一次分析，并产生相应的 Token 消耗。长期开启会持续产生模型调用费用，模型调用费用请参见 [模型服务计费说明](https://www.volcengine.com/docs/ark/model-service-pricing)。

* > 若仅需临时排查问题，建议关闭定时洞察，改用 [发起单次洞察](https://docs.volcengine.com/docs/agentkit/initiate-word-insight-tuning?lang=zh) 按需分析，以减少不必要的模型调用与费用。

### 前提条件

已准备可用的**模型来源**、**模型名称**及对应 **API Key，** 用于支撑洞察任务的分析推理。

> **说明**

> API Key 是访问模型服务的鉴权凭证，用于支撑技能和智能体在测试、调试及运行过程中的模型调用。

|模型来源 |前提条件 |说明 |
|---|---|---|
|方舟模型广场 |已完成方舟 API Key 创建 |若模型来源选择方舟模型广场，请先完成方舟 API Key 创建。API Key 用于访问方舟模型服务，详情请参见  [获取 API Key 并配置](https://docs.volcengine.com/docs/ark/api-key?lang=zh)。 |
|Coding Plan 个人版 |* 已开通或订阅 Coding Plan 个人版<br><br>* 已获取 Coding Plan 专属 API Key |若模型来源选择 **Coding Plan 个人版**，请完成以下准备：<br><br><br>* 已开通或订阅 Coding Plan 个人版套餐，关于套餐说明、适用范围和使用限制，请参见 [Coding Plan 个人版套餐概览](https://docs.volcengine.com/docs/ark/coding-plan-personal-plan-overview?lang=zh)。<br><br>* 已完成方舟 API Key 的创建，详情请参见 [获取 API Key 并配置](https://docs.volcengine.com/docs/ark/api-key?lang=zh)。 |
|Agent Plan 个人版 |* 已开通或订阅 Agent Plan 个人版<br><br>* 已获取 Agent Plan 专属 API Key |若模型来源选择 **Agent Plan 个人版**，请完成以下准备：<br><br><br>* 开通或订阅 Agent Plan 个人版套餐。套餐说明、适用范围和订阅入口请参见 [Agent Plan 个人版套餐概览](https://docs.volcengine.com/docs/ark/agent-plan-personal-plan-overview?lang=zh)。<br><br>* 获取方式 Agent Plan 专属 API Key，详情请参见 [Agent Plan 个人版常见问题](https://docs.volcengine.com/docs/ark/agent-plan-personal-faq?lang=zh)。 |
|AgentKit 模型网关 |已创建模型网关并获取对应 API Key |若模型来源选择 **AgentKit 模型网关**，请确保已在 AgentKit 中创建可用的 [模型服务](https://docs.volcengine.com/docs/agentkit/creating-model-service?lang=zh)，并获取模型网关的 **API Key。** <br><br>> **说明**<br><br><br>> **API Key**来源于已创建的模型服务对应的 **Proxy API Key**，不是上游模型供应商的原始 API Key。您需先在 AgentKit 中完成模型服务创建，并配置可用的 Proxy API Key。<br> |

### 操作说明

* **首次开启**

   首次开启定时洞察后，系统将立即安排一次洞察任务，完成后进入定时运行状态，**此后每 6 小时自动执行一次**。

* **再次开启**

   如果您关闭定时洞察后重新开启，系统不会立即执行洞察任务，而是从重新开启的时间开始计算，**6 小时后执行下一次定时洞察**，后续继续按照每 6 小时一次的周期运行。

* **定时分析规则**

   定时洞察默认每 6 小时执行一次，分析上次分析结束后至本次执行时间之间产生的运行轨迹（即最近 6 小时）。若期间已通过单次洞察分析了部分重叠时间段，系统会相应调整定时任务的分析起点，仅分析尚未覆盖的后续时间段，避免重复分析。

   **示例：**

   某次定时洞察原计划分析 12:00—18:00 的运行轨迹。若您在 17:00 手动发起单次洞察，并已完成 11:00—17:00 时间段的轨迹分析，则原定 18:00 执行的定时洞察将自动调整为仅分析 17:00—18:00 的轨迹。

### 操作步骤

> **说明**

> 定时洞察默认处于关闭状态。开启时配置的模型会用于后续**所有**定时洞察任务，如需更换模型，须先关闭定时洞察，再重新开启并配置。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 选择“技能”页签后，单击目标技能名称，进入详情页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1517143fa6bd85963183f9e2f1479bbe.png)

4. 在技能详情页面，选择“洞察调优  **\>**  洞察问题”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_15bfda82617f01ca860b7f50e991d1be.png)

5. 单击![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7003b480dd5970e6aa5cb3851409f635.png)图标，进入开启定时洞察任务页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8922fb72b28f6c6e219be677bd8b99d3.png)

6. 默认配置模型来源、模型名称和 API Key，可按需修改，详情请参见 [步骤二：发起单次洞察](https://docs.volcengine.com/docs/agentkit/initiate-word-insight-tuning?lang=zh#qTizyIHN)。

7. 确认信息无误后，单击“确定”按钮，完成操作。

## 关闭定时洞察

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 选择“技能”页签后，单击目标技能名称，进入详情页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1517143fa6bd85963183f9e2f1479bbe.png)

4. 在技能详情页面，选择“洞察调优  **\>**  洞察问题”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_15bfda82617f01ca860b7f50e991d1be.png)

5. 单击![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1d0097db067be63a8ef5bc93dc0e368a.png)图标，进入关闭定时洞察页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6a4483627f54ac3c0bc1235e5451ce2b.png)

6. 确认关闭定时洞察，单击“确定”按钮，关闭定时洞察。

## 后续步骤

* **查看洞察问题并调优**

   任务完成后，在**洞察问题**页签查看问题的优先级、所属技能版本、问题描述、修改建议、文件定位、出现次数及关联问题轨迹。建议优先处理高优先级问题，并通过关联轨迹核实问题的实际触发场景。具体操作，请参见 [定位洞察问题并调优](https://docs.volcengine.com/docs/agentkit/identify-insight-issues-smart-optimize?lang=zh)。

* **沉淀回归样本**

   如需将问题轨迹转化为长期可复用的回归样本，可单击**导出轨迹到评测集**，将关联轨迹导出至评测集，用于后续版本的回归验证。评测集的创建与使用，请参见 [创建数据集](https://docs.volcengine.com/docs/agentkit/create-dataset?lang=zh)‌。
