模型服务用于统一管理模型供应商、供应商 API Key、模型 ID、Proxy API Key、模型访问范围、失败重试和备用模型等配置。当您需要统一管理多个模型供应商、隔离业务调用凭证，或为不同业务分配不同模型访问范围时，您可创建模型服务，使业务应用通过统一访问地址和 Proxy API Key 调用已授权模型，避免在业务侧直接维护多个供应商的真实凭证。本文介绍如何创建并管理模型服务，包括创建模型服务、添加供应商与模型、配置 Proxy API Key、设置模型访问范围和限流等操作。

## 操作说明

在多模型、多供应商的使用场景中，业务应用通常需要分别维护不同供应商的访问地址、模型 ID 和 API Key。随着接入模型数量增加，凭证管理、访问控制、限流配置和调用日志排查都会变得复杂。

* **模型服务**提供统一的模型调用入口，您可以在控制台接入模型供应商、托管供应商 API Key、创建 Proxy API Key，并为不同业务或场景配置模型访问范围和限流策略。

* **模型服务**会使用供应商 API Key 调用上游模型服务，业务应用调用模型服务时，仅需使用模型服务提供的访问地址和 Proxy API Key，不需要直接保存供应商 API Key。

## 前提条件

管理模型服务前，请先完成账号、网关、供应商和模型信息准备。缺少以下任一条件时，可能无法完成创建。

* 已 [创建网关实例](https://docs.volcengine.com/docs/agentkit/creating-gateway-instances?lang=zh)。创建模型服务时需要指定网关实例，作为模型请求的流量入口。**模型服务自身不收取费用，但模型服务关联的网关实例会收取相应费用**，详见 [计费说明](https://docs.volcengine.com/docs/agentkit/billing-items)。

* （可选）已确认 Proxy API Key 授权策略。为不同业务或场景创建不同的 Proxy API Key，控制不同调用方可访问的模型范围，实现访问隔离。

* （可选）已提前获取模型相关信息。如果接入非火山方舟的模型服务（如 OpenAI、Anthropic 或自建模型）需准备如下信息。

   * **供应商信息**：平台已预置的模型，需准备 API Key 与模型 ID；自定义模型需准备供应商名称、Base URL 和协议类型、模型 ID和供应商 API Key。

   * **模型 ID**：供应商提供的标准模型 ID。模型服务会根据该 ID 将请求路由到上游模型，填写非标准 ID，可能导致模型调用失败。

## 创建模型服务

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> 模型接入”，单击“创建模型服务”按钮。

   > **说明**

   > 接入概览为您介绍模型服务的功能特性、在实际业务中的位置，您可在首次创建模型服务前了解、阅读。如果不需要查看，可单击右上角“收起概览”按钮收起。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_92b021990f46fc1b5307f8ab0b3a4bde.png)

3. 在创建模型服务页面，完成网关配置、模型配置和 Proxy API Key 配置。

   > **说明**

   > 添加模型时供应商分为 2 大类：**平台预置模型供应商**和**自定义模型供应商**。

   * > **平台预置模型供应商**：

      * > 当前平台预置了部分模型供应商，选中后系统会自动带入对应协议和 Base URL，您只需填写 API Key 并选择所需模型。

      * > 预置列表随接入进度更新，比如：**火山方舟\-模型广场**、**火山方舟\-Agent Plan**、**火山方舟\-Coding Plan、OpenAI、Anthropic、Tencent**等，具体以控制台实际展示为准。

   * > **自定义模型供应商**：

      * > 如果预置模型模型供应商无法满足您的需求，或者您需要接入私有化、专属集群或自定义代理地址的模型，可通过自定义方式接入。

      * > 自定义类型需手动填写供应商名称、Base URL、协议及 API Key，配置项与平台预置模型供应商有所不同，请参考下方对应表格进行配置。

   |参数 |说明 |
   |---|---|
   |**网关配置** ||
   |网关实例 |选择模型服务关联的网关实例，模型服务创建成功后不支持修改。 |
   |**模型配置** ||
   |供应商 |选择模型供应商。<br><br><br>* **如何选择**：<br><br>   * 如需接入豆包、DeepSeek 等火山方舟已集成的模型，优先选择**火山方舟\-模型广场**。<br><br>   * 如已购买 AgentPlan / Coding Plan 资源包，可选择**火山方舟\-Agent Plan/火山方舟\-Coding Plan**。<br><br>   * 接入其他平台已预置的第三方模型供应商，选择对应的供应商名称，如 **OpenAI、Anthropic、Gemini ** 等。<br><br>   * 如果预置供应商无法满足需求，选择**自定义**，此方式需您手动填写供应商名称、Base URL、协议和 API Key。<br><br>* **已预置供应商**：**火山方舟\-模型广场**、**OpenAI、Anthropic、Gemini、DashScopeCompatible**（百炼 \- 兼容模式） **、DashScopeMultimodal**（百炼 \- 多模态） **、DeepSeek、Tencent、ZAI、MiniMax、Kimi、StepFun、Xiaomi、Kling、火山方舟\-Coding Plan、火山方舟\-Agent Plan、DoubaoVoice ** 等。当前支持的模型较多，请以实际控制台展示为准。 |
   |名称 |模型名称。<br><br><br>* **平台预置供应商**：默认为已选的模型供应商名称，如**火山方舟\-模型广场**。<br><br>* **自定义**：请输入自定义模型的名称。 |
   |具体模型配置 |选择需要接入 AgentKit 模型服务的具体模型。可在此时为模型配置能力元数据、Credit 倍率和 TPM，也可在创建成功后操作，创建后操作详见 [管理模型网关用量](https://docs.volcengine.com/docs/agentkit/managing-model-gateway-usage)。<br><br><br>* **模型范围**：平台默认勾选已选择模型供应商全部模型，选择接入的模型后系统会带入该模型的参考配置，参考值只作为填写建议，您可按实际需要修改。<br><br>* **添加新模型**：如果预置模型无法满足要求，您可在模型列表下方输入框中，输入当前该供应商对外提供的标准模型 ID （即调用 API 时传入的`model`参数值），例如`deepseek-flash`，然后单击“添加”按钮。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4cf6bb12ab78391a1f73dc7587697b29.png)<br><br>* **模型配置**：您可以为已勾选的每个模型设置**能力元数据**、**Credit 倍率**和 **TPM**。<br><br>   * **配置方式**：支持单个配置和批量配置。<br><br>      * 单个配置：您可单击目标模型“操作”列的“配置”按钮，为单个模型配置。<br><br>         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_280044ddbfedcfa653a74b6fb391ee9f.png)<br><br>      * 批量配置：单击模型列表上方“批量配置”按钮，在批量配置页面选择需要批量配置的模块。<br><br>         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1f659cb3ea42ae6f941832a9c46c9790.png)<br><br>   * **配置说明**：<br><br>      * **能力元数据**：用于声明模型的模态、Token 限制与核心能力，供模型组选模时按请求硬约束筛选。不配置视为能力无明确限制、不参与能力过滤；配置后该模型仅在满足条件的请求中作为候选。字段包括：<br><br>         * **模态与运行限制**：<br><br>            * **输入模态**：表示模型可接收的内容类型，请求包含对应输入时，未声明支持的模型不进入候选范围。<br><br>            * **输出模态**：表示模型可生成的内容类型，用于路由筛选。<br><br>            * **上下文窗口**：单次请求输入与输出合计允许使用的最大 Token 数。<br><br>            * **最大输入**：单次请求允许发送给模型的最大输入 Token 数。<br><br>            * **最大输出**：单次请求允许模型生成的最大输出 Token 数。<br><br>         * **核心能力**：<br><br>            * **流式输出**：声明模型是否支持流式响应。<br><br>            * **工具调用**：声明模型是否支持工具/函数调用。<br><br>            * **深度思考**：声明模型是否支持深度思考或推理模式。开启后可多选“思考档位”，其中 **none** 不能成为唯一勾选的档位，不填写表示支持深度思考但档位不可配置。请求中显式传入思考档位时，仅匹配支持该档位的模型。<br><br>            * **结构化输出**：声明模型是否支持按指定 JSON 格式或 Schema 约束返回结果。<br><br>            * **GUI 任务处理**：声明模型是否支持理解界面截图或页面状态，并生成点击、输入等界面操作指令。<br><br>      * **Credit 倍率**：作为模型资源价值的统一度量，用于消费者用量统计、Proxy Key 额度限制和模型组的成本优先路由。此处配置的是 Credits 而非货币价格，不单独计费。<br><br>         > **注意**<br>         <br><br>         > 模型网关暂无法获取 Seedance 等异步视频生成任务的 Token 用量信息，日志和 Credits 统计均不包含这部分用量，Credits 限额也暂不覆盖此类任务。<br>         <br><br>         * **换算模式**：分为**统一倍率**与**峰谷倍率**，支持按系数批量调整 Credit 倍率。峰谷模式时区固定 UTC+8，默认峰时为周一至周五 09:00–12:00、14:00–18:00，默认节假日全天按闲时，时段可增删改，未覆盖时段按闲时。<br><br>         * **参数说明**：<br><br>            * **输入 Token**（Credits / 1M Tokens）：模型处理输入 Token 的换算倍率，每消耗 1M 入 Tokens 对应的 Credits 数。不配置默认视为 0，即该模型输入不计入 Credits 用量。<br><br>            * **输出 Token**（Credits / 1M Tokens）：模型生成输出 Token 的换算倍率，每消耗 1M 输出 Tokens 对应的 Credits 数。不配置默认为 0，即该模型输出不计入 Credits 用量。<br><br>            * **缓存命中**（Credits / 1M Tokens）：命中缓存 Token 的换算倍率，每消耗 1M 缓存命中 Tokens 对应的 Credits。<br><br>               * **不配置**：缓存倍率按输入倍率计算。<br><br>               * **配置**：缓存部分从输入倍率中扣除，按缓存倍率计算。<br><br>         * **输入限制**：每项倍率均为选填，单项取值范围均为 0 ~ 5000，最多可保留 2 位小数。空白表示该用量不扣减 Credits。**模型完全没有配置倍率时，不参与后续成本打分，将按模型添加顺序排在已配置 Credit 倍率的模型之后。** <br><br>      * **每分钟 Token 上限（TPM）** ：限制该模型每分钟可处理的 Token 数量，单位为百万 Token / 分钟，设置为 0 或留空表示不限制。 |
   |网络 |在输入 Base URL 前，需选择网络类型。<br><br><br>* **公网**：模型网关通过公网出口访问供应商。 <br><br>* **私网**：模型网关通过关联网关实例的私网出口访问供应商。如需使用私网方式，需确保关联的网关实例已配置私网出口。<br><br>   * **2026年11月6日（包含）** 之后创建的网关：私网出口配置详见 [配置网关私网出口](https://docs.volcengine.com/docs/agentkit/configure-gateway-private-network-egress)。<br><br>   * **2026年11月6日（不包含）** 之前创建的网关：私网出口配置详见 [配置网关私网出口（旧版）](https://docs.volcengine.com/docs/agentkit/configure-volcengine-private-network-outlet)。 |
   |供应商 Base URL |配置供应商模型服务的基础访问地址，地址需与所选协议和供应商要求一致。此地址是模型服务的 API 访问地址前缀，系统将通过该地址向供应商发起模型调用请求。<br><br><br>* **平台预置供应商**：火山方舟\-模型广场、OpenAI、Anthropic、Gemini 等）时，系统会自动带入对应的默认地址，**通常无需修改**。以下情况需要手动调整：<br><br>   * 您的账号已接入**私有化部署**或**专属集群**的服务，访问地址与公有云不同。<br><br>   * 您希望将请求路由到特定的**地域节点**或**自定义代理**。<br><br>* **自定义供应商**：输入供应商模型服务的基础访问地址，**Base URL** **必须与所选协议匹配**，填写第三方模型服务或私有化模型的完整 API Base URL，如`https://api.openai.com/v1`。<br><br>   > **说明**<br>   <br><br>   > Base URL 与协议的对应关系，详见下方 “协议” 字段行。<br>    |
   |协议 |选择供应商接口协议。仅供应商选择**自定义**时需要配置此参数，平台预置供应商系统会自动带入与 Base URL 匹配的协议。<br><br><br>* **配置说明**:<br><br>   * **供应商 Base URL 必须与所选协议匹配**，OpenAI 系一般以`/v1`结尾，Anthropic 系不带版本后缀。<br><br>   * 模型 ID 需填供应商 API 的标准 model 值，自定义模式不会自动拉取模型列表，配置后建议先做测试连通性。<br><br>* **配置示例**:<br><br>   * **火山方舟**：适用于方舟私有化、专属集群或自定义代理地址，接口遵循 OpenAI 兼容规范，Base URL 例如`https://ark.cn-beijing.volces.com/api/v3 `。标准公有云接入建议直接选预置的火山方舟供应商。<br><br>   * **DoubaoVoice**（豆包语音）：语音合成类模型，接口为` /tts/create`、`/tts/submit`、`/tts/query`等语音端点，Base URL 如 `https://openspeech.bytedance.com/api/v3`。此协议用量不按 Token，按字符数或音频时长统计。<br><br>   * **兼容 OpenAI**：适用于兼容 OpenAI 接口协议的模型服务，要求模型访问地址为 OpenAI 兼容协议的 Base URL，如 `https://<your-provider-domain>/v1`。<br><br>   * **兼容 Anthropic**：适用于兼容 Anthropic 接口协议的模型服务，要求模型访问地址为 Anthropic 协议的 Base URL，如 `https://<your-provider-domain>`。<br><br>   * **MiniMax**：接入 MiniMax 开放平台，提供 OpenAI 兼容端点，国内 Base URL 为 `https://api.minimax.cn/v1` ，国际站为`https://api.minimax.io/v1`。<br><br>   * **百炼**：接入阿里云百炼（Model Studio）通义千问等模型的 OpenAI 兼容模式，Base URL（北京）为 `https://dashscope.aliyuncs.com/compatible-mode/v1`。<br><br>   * **Gemini**：接入 Google Gemini，由预设完成原生格式转换，OpenAI 兼容端点 Base URL 为 `https://generativelanguage.googleapis.com/v1beta/openai/`。<br><br>   * **Grok**：接入 xAI Grok，OpenAI 兼容、Bearer Token 鉴权，Base URL 为`https://api.x.ai/v1`。<br><br>   * **可灵**：接入快手可灵视频 / 图像生成，属异步任务式接口（提交任务后轮询结果），非对话补全协议，不能用于普通文本对话，Base URL 国内和国外不同，国内站`https://api-beijing.klingai.com` ，国际站为`https://api.klingai.com </your-domain> </your-domain>`。 |
   |API Key |请填写与当前供应商一致的 API Key，Key 与供应商不匹配会导致调用鉴权失败。<br><br><br>* **配置说明**:<br><br>   * API Key 是调用所选**供应商模型**时用于身份认证的密钥，**由对应供应商签发非 AgentKit 生成**。<br><br>   * API Key 仅与所选供应商配套使用，例如供应商为 OpenAI 时只能填 OpenAI 签发的 Key，不能用 Anthropic 或其他厂商的 Key 替代。<br><br>   * Key 由 AgentKit 平台加密托管，业务侧和 Agent 后续只使用系统生成的 Proxy API Key，无需也无法读取该真实密钥。<br><br>   * 若调用时报`401`或鉴权失败，请优先检查 Key 是否填错、已过期或被供应商侧禁用。<br><br>* **获取示例**:<br><br>   * **OpenAI**：登录[ OpenAI 平台](https://platform.openai.com/login) 在 API Keys 页面创建并复制，并在输入框填写API Key 名称和 API Key 值。<br><br>   * **Anthropic**：登录 [Anthropic 控制台](https://platform.claude.com/)，在 API Keys 页面创建并复制，并在输入框填写API Key 名称和 API Key 值。<br><br>   * **Tencent**：登录腾讯云大模型服务平台 TokenHub 的 API Key 管理页面创建并复制，详见 [API Key 管理](https://cloud.tencent.com/document/product/1823/130090)。<br><br>   * **火山方舟**：支持以下两种方式：<br><br>      * **选择已有**:从当前账号下已托管的 API Key 列表中选择，推荐使用此方式，便于统一管理和轮换密钥。<br><br>      * **自定义输入**:手动填写火山方舟（Ark）的 API Key 名称和 API Key 值，适用于首次录入或临时使用的密钥。 |
   |备用模型 |配置当前模型不可用时的备用模型，当前模型访问异常/额度用尽时，将自动切换至备用模型。**备用模型此时无需关注，请在模型服务创建成功后配置**。 |
   |**Proxy API Key 配置** ||
   |名称 |输入 Proxy API Key 的标识名称，用于在「Proxy API Key 管理」页中区分和管理不同的 Key。<br><br><br>* Proxy API Key 是模型服务对外暴露的统一访问凭证。调用方（如 Agent 或第三方应用）使用该 Key 向模型服务发起请求，由模型服务代理转发至实际的供应商模型，调用方无需直接持有供应商的原始 API Key，实现密钥隔离与统一管控。<br><br>* 输入名称后，系统将自动生成对应的 Key 值，模型服务创建成功后可在“Proxy API Key 管理”页签中查看并管理。 |
   |可用模型 |设置 Proxy API Key 允许调用的模型范围。默认为**全部模型**和**全部模型组，** 即该模型服务下所有已配置的模型均可调用。如需修改 Proxy API Key 用量，请在模型服务创建成功后操作，详见 [管理模型网关用量](https://docs.volcengine.com/docs/agentkit/managing-model-gateway-usage)。 |
   |**其他** ||
   |失败重试次数 |配置模型调用失败后的重试次数。模型调用失败后，模型服务将按照该次数自动重试。 |

4. 配置完成后，单击“确定”按钮，完成操作。

   创建成功后，如需将多个上游模型以统一调用名称对外提供，并按权重、成本优先或按任务场景等规则路由，详见 [创建和管理模型组](https://docs.volcengine.com/docs/agentkit/create-and-manage-model-group)。

> **说明**

> 模型服务创建成功后，如果提示模型无法使用，请优先检查网关实例、供应商 API Key、供应商模型 ID 是否填写正确，如有问题可在“供应商与模型管理”页签单击目标模型供应商卡片右上角“**…**\>编辑”，修改配置模型信息。

> ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9d0fe64d776349458e9845de756eaab3.png)
