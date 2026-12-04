模型网关支持从 Proxy API Key 和模型两个维度控制模型调用用量。您可以为 Proxy API Key 设置速率限制、Token 日/周/月额度和 Credits 日/周/月额度，也可以为 Provider 下的模型设置每分钟 Token 上限和 Credits 倍率，避免单个 Key 或模型消耗过多资源。本文为您介绍如何设置模型网关用量。

## 使用限制

* 配置了模型限流，将限制值设置为 **0** 后，对应 Proxy API Key 或模型不再接受新请求。

* 未配置 Token 限流或 Token 额度时，系统不限制对应周期或模型的 Token 用量；未配置 Credits 额度时，系统不限制对应周期的 Credits 用量。

* 配置了 Token 限流、Token 额度或 Credits 额度后，请求需要同时满足所有已配置的限制。任一限制触发后，系统将拒绝新的请求，并返回 HTTP 429。

* Credits 额度必须大于 0，最多支持两位小数；不配置表示不限制对应周期的 Credits 用量，本地 Credits 额度拒绝不触发 Retry 或 Fallback。

* 并发请求已经被系统受理后会继续执行，因此最终统计用量可能略高于配置值。

## 管理 Proxy API Key 用量

您可以为单个 Proxy API Key 设置每分钟速率限制、日/周/月 Token 额度，以及日/周/月 Credits 额度。请求需要同时满足所有已配置的限制，任一限制触发后，系统将拒绝新的请求。

> **注意**

> **Tokens 与 Credits 额度独立生效，任一额度用尽均可拒绝请求**。

* > **Token 额度**用于控制 Proxy API Key 在指定周期内可消耗的 Token 总量。

* > **Credits 额度**用于按统一 Credits 口径控制 Proxy API Key 在指定周期内可消耗的模型调用额度。

### 前提条件

已创建模型服务及 Proxy API Key。详细操作请参见 [创建模型服务](https://docs.volcengine.com/docs/agentkit/creating-model-service)、[管理模型服务](https://docs.volcengine.com/docs/agentkit/managing-model-service)。

### 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> 模型接入”，在模型服务列表中，单击目标模型服务名称。

3. 在“Proxy API Key 管理”页签，单击待配置的 Proxy API Key 的“编辑”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4d957c7c79e2f08a2ecc77037d294c59.png)

4. 在编辑页面，参考下表配置 Proxy API Key 模型限流。

   |参数 |说明 |
   |---|---|
   |名称 |当前 Proxy API Key 的名称，仅展示，不可修改。 |
   |供应商模型权限 |选择控制 Proxy API Key 可调用的供应商模型范围。<br><br><br>* **全部供应商模型**：不做限制，该 Key 可调用当前模型服务下、全部类型供应商的所有模型。<br><br>* **自定义范围**：可精确限制该 Key 仅可调用指定模型供应商下的具体模型。<br><br>   * **供应商**：在“供应商模型权限”为**自定义范围**时，选择 Proxy API Key 可调用模型所属的供应商。<br><br>   * **具体模型配置**：在“供应商模型权限”为**自定义范围**时，在已选择供应商下，选择允许该 Key 调用的具体模型列表。<br><br>      * 可全选或手动勾选部分目标模型。<br><br>      * 开启自动授权新增模型后，当此供应商下新增模型时，该 Proxy API Key 自动获得调用权限；关闭则新增模型不会自动授权，需手动勾选。<br><br>         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_75c8fdbeefe2c3ab7e9fef4afe7f2388.png) |
   |模型组权限 |配置能够使用此 Key 的模型组。此权限允许通过所选模型组调用其组内及备用模型，访问范围随模型组配置更新。<br><br><br>* **全部模型组**：允许该 Key 调用当前模型服务下的全部模型组中配置的模型。<br><br>* **自定义范围**：选择指定的模型组，可精确限制该 Key 仅可调用指定模型组中配置的模型。 |
   |模型限流 |是否为当前 Proxy API Key 可调用的每个模型单独设置速率上限，以防止某一模型被过度调用。<br><br>开启模型限流后需配置**速率限制**，即模型限流的具体阈值。<br><br><br>*  **0** ：表示每分钟可使用的 Token 上限为 0，该 Proxy API Key 不再接受新请求。<br><br>* **不配置**：表示不限制每分钟可使用的 Token 上限。<br><br>* **其他配置**：表示每分钟实际可使用的 Token 上限值，单位：百万 TPM（每分钟 Token 数，单位 ×10⁶）。例如填 100 表示该 Key 每分钟最多消耗 1 亿 Token。 |
   | <br><br>模型限额 |是否为当前 Proxy API Key 可调用的模型设置用量额度，各周期独立生效，任一额度用尽即停止服务。<br><br><br>* **Token 额度**（单位：百万 Token）：设置该 Proxy API Key 在**自然日** / **自然周** / **自然月**内可消耗的 Token 总量上限，分别于每日 00:00、每周一 00:00、每月 1 日 00:00（UTC+8）自动重置。<br><br>   * **具体数值**：当期累计消耗达到上限即停止服务。<br><br>   * **0**：当期额度为 0，不再接受新请求。<br><br>   * **不填**：对应周期不限制 Token 用量。<br><br>* **Credits 额度**（单位：Credits）：设置该 Proxy API Key 在**自然日** / **自然周** / **自然月**内可消耗的 Credits 总量上限，分别于每日 00:00、每周一 00:00、每月 1 日 00:00（UTC+8）自动重置。Credits 为内部治理单位，使用前请在供应商模型配置中设置 Credits 倍率。<br><br>   * **大于 0 的数值**：启用对应周期的 Credits 额度控制，最多可保留两位小数。<br><br>   * **不填**：不限制对应周期的 Credits 用量。<br><br>   > **说明**<br>   <br><br>   * > **Credits 额度规则**：每日、每周、每月额度相互独立，任一周期用尽后，系统会拒绝新的请求。当开启模型限额，但三个 Credits 额度配置全部为空时，Proxy API Key 不执行 Credits 额度控制，已产生的当前周期计数仍会保留。<br>   <br><br>   * > **授权模型倍率：**启用 Credits 额度控制时，系统会校验 Proxy API Key 授权范围内的模型是否已配置有效的 Credits 换算倍率。**仅当授权模型具备有效倍率时，Proxy API Key 才能保存 Credits 额度配置**。<br>    |

5. 单击“确定”按钮，在 Proxy API Key 列表中可查看当前 Key 的额度使用情况。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9b9218ce983e06d5a5b8f919d48899bf.png)

6. （可选）重置额度。如果 Key 的周期额度（日/周/月）使用率使用已达 100%，管理员可重置此周期额度。

   1. 在 Proxy API Key 列表中单击目标 Key 操作列的“重置额度”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1523472465a60121e60078df3c33edf4.png)

   2. 选择需要重置 **Token 额度/ Credits 额度**，然后勾选待重置的周期，单击“确定”按钮完成操作，重置后对应周期剩余额度将恢复至 100%。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c2e2fa1b87c9d6d399d28bb37567a175.png)

## 管理模型速率限制和 Credits 倍率

多个 Proxy API Key 调用同一 Provider 下的同一模型时，可以为该模型设置统一的每分钟 Token 上限，该上限由调用该模型的全部 Proxy API Key 共享。如需使用 Credits 额度控制或 Credits 用量统计，还需要为 Provider 下的模型配置 Credits 换算倍率，配置后系统会基于每次实际上游 Attempt 的 Tokens Usage 和模型倍率信息，计算对应的 Credits 用量。

### 前提条件

已在模型服务中添加 Provider，并完成模型配置。详细操作请参见 [管理模型服务](https://docs.volcengine.com/docs/agentkit/managing-model-service)。

### 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> 模型接入”，在模型服务列表中，单击目标模型服务名称。

3. 在“供应商与模型管理”页签，单击待配置模型供应商卡片右上角的“… \> 编辑”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_5e2e476ff59f6678c8c8a4789159c79b.png)

4. 在编辑页面，参考下表配置模型信息。

   |参数 |说明 |
   |---|---|
   |供应商 |当前 Proxy API Key 的名称，仅展示，不可修改。 |
   |名称 |仅**自定义类型**的模型供应商需配置此参数。输入自定义模型供应商的展示名称，如：DeepSeek。<br><br>> **说明**<br><br><br>> 自定义类型供应商是指除平台预置的**火山方舟\-模型广场**、**火山方舟\-AgentPlan**、**火山方舟\-CodingPlan**之外的其他供应商。<br> |
   |具体模型配置 |配置当前供应商下可调用的模型，可分别为模型设置**能力元数据**、**Credit 倍率**和**每分钟 Token 上限（TPM）** 。<br><br>> **说明**<br><br><br><br>* > **Credits 换算**用于企业内部用量管控的统一计量单位，**不等于账单金额、账户余额或模型定价**。由于不同模型的单价不同，管理员需要为每个模型配置**换算倍率**，把模型实际消耗的 Token，方便跨模型统一管理。<br><br><br>* > **倍率**表示每 1M Tokens 对应的 Credits。可参考模型每百万 Tokens 单价，按企业统一比例配置，即：倍率 = 每百万 Tokens 单价 × 企业自定义换算系数。<br><br><br>* **添加模型**：输入当前该供应商对外提供的标准模型 ID （即调用 API 时传入的`model`参数值），例如**`deepseek-v4-pro`**，然后单击“添加”按钮。系统不会自动拉取自定义模型列表，如需添加多个自定义模型，请重复操作。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d3abf3292803afc729e3706354733c31.png)<br><br>* **配置说明**：<br><br>   * **能力元数据**：用于声明模型的模态、Token 限制与核心能力，供模型组选模时按请求硬约束筛选。不配置视为能力无明确限制、不参与能力过滤；配置后该模型仅在满足条件的请求中作为候选。字段包括：<br><br>      * **模态与运行限制**：<br><br>         * **输入模态**：表示模型可接收的内容类型，请求包含对应输入时，未声明支持的模型不进入候选范围。<br><br>         * **输出模态**：表示模型可生成的内容类型，用于路由筛选。<br><br>         * **上下文窗口**：单次请求输入与输出合计允许使用的最大 Token 数。<br><br>         * **最大输入**：单次请求允许发送给模型的最大输入 Token 数。<br><br>         * **最大输出**：单次请求允许模型生成的最大输出 Token 数。<br><br>      * **核心能力**：<br><br>         * **流式输出**：声明模型是否支持流式响应。<br><br>         * **工具调用**：声明模型是否支持工具/函数调用。<br><br>         * **深度思考**：声明模型是否支持深度思考或推理模式。开启后可多选“思考档位”，其中 **none** 不能成为唯一勾选的档位，不填写表示支持深度思考但档位不可配置。请求中显式传入思考档位时，仅匹配支持该档位的模型。<br><br>         * **结构化输出**：声明模型是否支持按指定 JSON 格式或 Schema 约束返回结果。<br><br>         * **GUI 任务处理**：声明模型是否支持理解界面截图或页面状态，并生成点击、输入等界面操作指令。<br><br>   * **Credit 倍率**：作为模型资源价值的统一度量，用于消费者用量统计、Proxy Key 额度限制和模型组的成本优先路由。此处配置的是 Credits 而非货币价格，不单独计费。<br><br>      > **注意**<br>      <br><br>      > 模型网关暂无法获取 Seedance 等异步视频生成任务的 Token 用量信息，日志和 Credits 统计均不包含这部分用量，Credits 限额也暂不覆盖此类任务。<br>      <br><br>      * **换算模式**：分为**统一倍率**与**峰谷倍率**，支持按系数批量调整 Credit 倍率。峰谷模式时区固定 UTC+8，默认峰时为周一至周五 09:00–12:00、14:00–18:00，默认节假日全天按闲时，时段可增删改，未覆盖时段按闲时。<br><br>      * **参数说明**：<br><br>         * **输入 Token**（Credits / 1M Tokens）：模型处理输入 Token 的换算倍率，每消耗 1M 入 Tokens 对应的 Credits 数。不配置默认视为 0，即该模型输入不计入 Credits 用量。<br><br>         * **输出 Token**（Credits / 1M Tokens）：模型生成输出 Token 的换算倍率，每消耗 1M 输出 Tokens 对应的 Credits 数。不配置默认为 0，即该模型输出不计入 Credits 用量。<br><br>         * **缓存命中**（Credits / 1M Tokens）：命中缓存 Token 的换算倍率，每消耗 1M 缓存命中 Tokens 对应的 Credits。<br><br>            * **不配置**：缓存倍率按输入倍率计算。<br><br>            * **配置**：缓存部分从输入倍率中扣除，按缓存倍率计算。<br><br>      * **输入限制**：每项倍率均为选填，单项取值范围均为 0 ~ 5000，最多可保留 2 位小数。空白表示该用量不扣减 Credits。**模型完全没有配置倍率时，不参与后续成本打分，将按模型添加顺序排在已配置 Credit 倍率的模型之后。** <br><br>   * **每分钟 Token 上限（TPM）** ：限制该模型每分钟可处理的 Token 数量，单位为百万 Token / 分钟，设置为 0 或留空表示不限制。 |
   |供应商 Base URL |配置供应商模型服务的基础访问地址，地址需与所选协议和供应商要求一致。此地址是模型服务的 API 访问地址前缀，系统将通过该地址向供应商发起模型调用请求。<br><br><br>* **平台预置供应商**：火山方舟\-模型广场、OpenAI、Anthropic、Gemini 等）时，系统会自动带入对应的默认地址，**通常无需修改**。以下情况需要手动调整：<br><br>   * 您的账号已接入**私有化部署**或**专属集群**的服务，访问地址与公有云不同。<br><br>   * 您希望将请求路由到特定的**地域节点**或**自定义代理**。<br><br>* **自定义供应商**：输入供应商模型服务的基础访问地址，**Base URL** **必须与所选协议匹配**，填写第三方模型服务或私有化模型的完整 API Base URL，如`https://api.openai.com/v1`。<br><br>   > **说明**<br>   <br><br>   > Base URL 与协议的对应关系，详见下方 “协议” 字段行。<br>    |
   |协议 |选择供应商接口协议。仅为**自定义**供应商时需要配置此参数，平台预置供应商系统会自动带入与 Base URL 匹配的协议。<br><br><br>* **配置说明**:<br><br>   * **供应商 Base URL 必须与所选协议匹配**，OpenAI 系一般以`/v1`结尾，Anthropic 系不带版本后缀。<br><br>   * 模型 ID 需填供应商 API 的标准 model 值，自定义模式不会自动拉取模型列表，配置后建议先做测试连通性。<br><br>* **配置示例**:<br><br>   * **火山方舟**：适用于方舟私有化、专属集群或自定义代理地址，接口遵循 OpenAI 兼容规范，Base URL 例如`https://ark.cn-beijing.volces.com/api/v3 `。标准公有云接入建议直接选预置的火山方舟供应商。<br><br>   * **DoubaoVoice**（豆包语音）：语音合成类模型，接口为` /tts/create`、`/tts/submit`、`/tts/query`等语音端点，Base URL 如 `https://openspeech.bytedance.com/api/v3`。此协议用量不按 Token，按字符数或音频时长统计。<br><br>   * **兼容 OpenAI**：适用于兼容 OpenAI 接口协议的模型服务，要求模型访问地址为 OpenAI 兼容协议的 Base URL，如 `https://<your-provider-domain>/v1`。<br><br>   * **兼容 Anthropic**：适用于兼容 Anthropic 接口协议的模型服务，要求模型访问地址为 Anthropic 协议的 Base URL，如 `https://<your-provider-domain>`。<br><br>   * **MiniMax**：接入 MiniMax 开放平台，提供 OpenAI 兼容端点，国内 Base URL 为 `https://api.minimax.cn/v1` ，国际站为`https://api.minimax.io/v1`。<br><br>   * **百炼**：接入阿里云百炼（Model Studio）通义千问等模型的 OpenAI 兼容模式，Base URL（北京）为 `https://dashscope.aliyuncs.com/compatible-mode/v1`。<br><br>   * **Gemini**：接入 Google Gemini，由预设完成原生格式转换，OpenAI 兼容端点 Base URL 为 `https://generativelanguage.googleapis.com/v1beta/openai/`。<br><br>   * **Grok**：接入 xAI Grok，OpenAI 兼容、Bearer Token 鉴权，Base URL 为`https://api.x.ai/v1`。<br><br>   * **可灵**：接入快手可灵视频 / 图像生成，属异步任务式接口（提交任务后轮询结果），非对话补全协议，不能用于普通文本对话，Base URL 国内和国外不同，国内站`https://api-beijing.klingai.com` ，国际站为`https://api.klingai.com </your-domain> </your-domain>`。 |
   |API Key |请填写与当前供应商一致的 API Key，Key 与供应商不匹配会导致调用鉴权失败。<br><br><br>* **配置说明**:<br><br>   * API Key 是调用所选**供应商模型**时用于身份认证的密钥，**由对应供应商签发非 AgentKit 生成**。<br><br>   * API Key 仅与所选供应商配套使用，例如供应商为 OpenAI 时只能填 OpenAI 签发的 Key，不能用 Anthropic 或其他厂商的 Key 替代。<br><br>   * Key 由 AgentKit 平台加密托管，业务侧和 Agent 后续只使用系统生成的 Proxy API Key，无需也无法读取该真实密钥。<br><br>   * 若调用时报`401`或鉴权失败，请优先检查 Key 是否填错、已过期或被供应商侧禁用。<br><br>* **获取示例**:<br><br>   * **OpenAI**：登录[ OpenAI 平台](https://platform.openai.com/login) 在 API Keys 页面创建并复制，并在输入框填写API Key 名称和 API Key 值。<br><br>   * **Anthropic**：登录 [Anthropic 控制台](https://platform.claude.com/)，在 API Keys 页面创建并复制，并在输入框填写API Key 名称和 API Key 值。<br><br>   * **Tencent**：登录腾讯云大模型服务平台 TokenHub 的 API Key 管理页面创建并复制，详见 [API Key 管理](https://cloud.tencent.com/document/product/1823/130090)。<br><br>   * **火山方舟**：支持以下两种方式：<br><br>      * **选择已有**:从当前账号下已托管的 API Key 列表中选择，推荐使用此方式，便于统一管理和轮换密钥。<br><br>      * **自定义输入**:手动填写火山方舟（Ark）的 API Key 名称和 API Key 值，适用于首次录入或临时使用的密钥。 |
   |备用模型 |配置当前模型不可用时的备用模型，当前模型访问异常/额度用尽时，将自动切换至备用模型。 |

5. 单击“确定”按钮，配置完成后在“供应商与模型管理”页签单击目标模型供应商卡片，在详情信息中可查看模型配置信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_59f6eaf4a61f700d253e2eb1fc9ac1b0.png)
