Harness 是 AgentKit 提供的智能体（Agent）配置、调试与运行管理能力，帮助开发者基于模板快速创建智能体，并统一管理模型、提示词、能力和运行环境。本文介绍如何基于内置模板创建智能体，并完成模型、提示词、能力、运行配置和在线调试相关配置。

AgentKit Harness 将智能体配置抽象为一份声明式`harness.yaml`。模型、工具、技能、系统提示词、MCP、知识库、记忆和鉴权等配置可统一收敛到同一份配置文件中，便于部署到运行时。调用智能体时，您还可以在单次请求维度临时覆盖 system prompt、Agent Loop、skills、tools、MCP 和模型等配置，该覆盖仅对本次请求生效，不会修改已部署配置，适用于在线试验和快速迭代。

## 使用说明

当前仅支持基于通用模板创建智能体。该模板提供标准 Agent Loop、模型调用和工具编排能力。创建成功后，您可以继续配置模型、能力和运行配置。

## 前提条件

* [已创建智能体运行时专属网关实例](https://docs.volcengine.com/docs/agentkit/creating-gateway-instances?lang=zh)。

* 若需为智能体（Agent）配置 [技能](https://docs.volcengine.com/docs/agentkit/create-skills?lang=zh)、[沙箱工具](https://docs.volcengine.com/docs/agentkit/creating-tools?lang=zh)、[MCP](https://docs.volcengine.com/docs/agentkit/mcp-services?lang=zh)、[知识库](https://docs.volcengine.com/docs/agentkit/managing-knowledge-bases?lang=zh)、[会话管理](https://docs.volcengine.com/docs/agentkit/creating-session-resources?lang=zh) 或 [记忆库](https://docs.volcengine.com/docs/agentkit/creating-memories?lang=zh)，请确保对应的资源已提前创建。

* 如需使用火山引擎方舟模型服务提供的预置模型，请确认已 [开通火山方舟模型服务](https://console.volcengine.com/ark/openManagement)。

## 基于模板创建 Agent

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“Harness”。

3. 单击“创建 Harness”按钮。

4. 在**选择模板创建 Agent ** 页面，单击“使用此模板”按钮。

   > **说明**

   * > 基础 Harness 模板默认提供以下运行配置：单实例规格为 **2 vCPU、4 GiB**，最小实例数为 **1**，最大实例数为 **4**，单实例请求并发上限为 **10**。创建时不支持调整这些配置；创建成功后，您可以在 Harness 编辑页面的**运行配置**页签中进行更新，详见 [更新 Harness 配置或运行资源](https://docs.volcengine.com/docs/agentkit/update-harness-config-runtime-resources)。

   * > 计费提示：在上述默认配置下，即使没有请求负载，平台也会持续保留至少 1 个运行实例，并产生相应的资源费用。实例规格的各参数的详细说明请参见下文 [运行配置](https://docs.volcengine.com/docs/86681/2803298#V1usRHoW)。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c775761858fe0c2ce844e65855df1b73.png)

5. 在弹出的对话框中，确认创建 Harness ** ** 可能产生的费用后，单击“我已知悉，确认创建”按钮。

   创建过程大约需要 1～2 分钟，请耐心等待。创建成功后即可开始使用。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1fc5a8f98e98364985702568f53caf99.png)

## 配置 Harness

基础 Harness Agent 创建成功后，您可以在右侧调试区域体验基础 Harness 能力，也可以根据业务需要更新 [基本信息](https://docs.volcengine.com/docs/86681/2803298#qEwzAKBC) 、[能力](https://docs.volcengine.com/docs/86681/2803298#ueF7JtdD)、[运行配置](https://docs.volcengine.com/docs/86681/2803298#V1usRHoW)。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3246cf9f400a497528f0cc797bcf90ca.png)

### **基本信息**

|参数 |说明 |
|---|---|
|描述 |用于描述当前 Harness 智能体的用途、适用场景或其他备注信息。 |
|模型选择 |选择 Harness 智能体运行时调用的大语言模型。不同模型在**响应速度、推理能力和调用成本**上可能存在差异。请根据是否需要统一管理调用凭证，选择 **模型服务** 或 **火山方舟**。<br><br><br>* **模型来源**<br><br>   * **模型服务**：使用已在 AgentKit 中创建的模型服务，在**模型服务**页签，选择对应的 Proxy API Key 名称，再选择所需模型。若暂无可选项，可前往 [模型服务控制台](https://console.volcengine.com/agentkit/region:agentkit+cn-beijing/gateway/modelgateway) 创建，详情请参见 [创建模型服务](https://docs.volcengine.com/docs/agentkit/Creating_model_service)。<br><br>   * **火山方舟**：使用火山方舟中的模型，请求不经过 AgentKit 网关。选择后可直接从模型列表中选择目标模型。<br><br>* **如何选择**<br><br>   * 如果您希望通过 AgentKit 统一管理模型调用和访问凭证，选择**模型服务**。<br><br>   * 如果您已经有火山方舟模型和 API Key，并希望直接调用模型，选择 **火山方舟。** <br><br>* **费用说明**<br><br>   * 使用模型服务的模型时，将收取与其关联的网关实例费用，详情请参见 [计费说明](https://docs.volcengine.com/docs/86681/2480915)。模型调用产生的相关费用由实际模型提供商收取。<br><br>   * 使用火山方舟的模型时，由火山方舟模型服务收取 Token 费用，灵活按需使用，详情请参见 [模型计费](https://www.volcengine.com/docs/82379/1544681)。 |
|API Key |选择调用 Harness 智能体模型时使用的 API Key，作为模型调用的鉴权凭证。仅当所选模型为**火山方舟**模型时，才需要下拉选择 API Key。若所选模型为模型服务中的模型时，则无需手动配置，系统会自动显示为模型选择时对应的 Proxy API Key 名称。 |
|Prompt |系统提示词，用于定义 Harness 智能体的角色设定、任务背景、回复风格和行为约束。建议根据业务场景明确智能体需要扮演的角色、需要完成的任务、回答要求以及禁止事项，以提升模型回复的稳定性和一致性。 |

### **能力**

在**能力**页签中，为 Harness 智能体选择所需的知识库、技能、MCP 或沙箱工具。基础 Harness 已预置相关集成代码，配置后系统会自动注入对应的环境变量，帮助智能体快速接入所选能力。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9a0e33cf39e82f3794cc6e0fad973d60.png)

|**参数** |**说明** |
|---|---|
|知识库 |选择 Harness 智能体需要关联的知识库，用于为智能体提供业务知识、产品资料或其他上下文信息。 |
|技能 |选择 Harness 智能体需要使用的技能，用于扩展智能体在特定任务中的处理能力。 |
|MCP |选择 Harness 智能体需要接入的 MCP 能力，用于扩展模型可访问的工具或上下文。MCP 的具体概念和使用方式详见 [MCP 接入](https://docs.volcengine.com/docs/agentkit/mcp-3)。 |
|沙箱工具 |选择 Harness 智能体需要使用的沙箱工具，用于支持隔离环境中的工具调用或任务执行。 |

### **运行配置**

|参数 |说明 |
|---|---|
|**权限** ||
|执行角色 | Harness 智能体运行时执行任务所使用的角色。该角色在创建时由系统自动配置，不支持更换。您可以单击“编辑角色权限”按钮，跳转查看或调整该角色的权限。 |
|入站身份认证 |配置访问  Harness 智能体时使用的身份认证方式，用于控制外部请求如何访问该 Harness。当前页面支持 **API Key** 和 **OAuth JWT** 两种方式。<br><br><br>* **API Key**： Harness 智能体的默认认证方式。输入新的 API Key 名称后，系统将为 Harness 更新绑定的 API Key；更新后的 API Key 可在 Harness 详情页查看。若留空，则保留原鉴权配置。<br><br>* **OAuth JWT**：使用 OAuth 授权模式完成访问令牌申请和 API 调用，提升安全性，同时简化配置。配置前，请确认已 [创建用户池](https://www.volcengine.com/docs/86681/1873447#zL1cxFcx) 和 [客户端](https://www.volcengine.com/docs/86681/1873447#zL1cxFcx)。<br><br>   > **说明**<br>   <br><br>   * > API Key 与 OAuth JWT 为互斥的认证方式，仅可启用其中一种。若需在控制台进行在线调试，请使用 API Key 认证方式。<br>   <br><br>   * > API Key 模式仅支持配置 1 个，OAuth JWT 模式最多可绑定 5 个客户端。<br>    |
|**运行规格** ||
|实例规格 |更新承载 Harness 智能体 运行的计算资源的实例规格。更新成功后，平台会按此规格计费，详见 [计费说明](https://docs.volcengine.com/docs/86681/2480915)。<br><br><br>* vCPU：0.5 ～16 核。<br><br>* 内存：1 ～ 128 GiB。<br><br><br>> **说明**<br><br><br>> 配置实例规格时，vCPU 和内存需满足以下比值要求：<br><br><br><br>* > vCPU 值为整数时，比值为1:2、1:4、1:8。<br><br><br>* > vCPU 值为非整数时，比值为 1:2、1:4。<br> |
|最小实例数 |更新 Harness 智能体需要保留的最小运行实例数。系统会持续保留不少于该数量的实例，用于降低冷启动影响。设置后，无论是否存在请求负载，平台均会持续保留该数量的实例并按此计费。<br><br><br>* 取值：0～最大实例数。<br><br>* 默认值为 1。<br><br><br>> **说明**<br><br><br><br>* > **设置为大于 0 的值**：即使没有请求负载，平台也会持续保留至少该数量的实例，并产生相应的资源费用。<br><br><br>* > **设置为 0**：不保留常驻实例，可减少空闲期间的实例资源费用，但请求到来时可能需要等待实例冷启动。<br> |
|最大实例数 |更新 Harness 智能体可扩容到的最大实例数。系统会在不超过该上限的范围内，根据请求负载自动扩缩容。<br><br><br>* 取值：1～100。<br><br>* 默认值为 4。 |
|单实例请求并发数 |更新单个实例可同时处理的请求数量上限。控制台提示的并发数范围为 10～1000 个。该值会影响单实例承载能力和扩缩容触发效果。<br><br><br>* 默认为 10。<br><br>* 取值：10～1000。 |
|**环境变量** ||
|环境变量 |查看或更新 Harness 智能体运行时可读取的环境变量，用于将模型、提示词、技能等配置注入运行环境。页面默认以 Key / Value 列表展示已注入的环境变量，并支持复制单个 KV。若需修改环境变量，请单击 “编辑”按钮进行调整。<br><br>支持两种配置方式：<br><br><br>* **使用表单编辑**：通过键值对方式，配置环境变量。<br><br>   单击**添加环境变量**，根据控制台界面提示的变量输入要求，设置**键**和**值**。<br><br>* **使用 JSON 格式编辑**：通过 JSON 文件方式配置环境变量。<br><br>   JSON 文件需满足如下格式：<br><br><br>```Bash```<br>```{```<br>```  "envKey1": "envValue1",```<br>```  "envKey2": "envValue2"```<br>```}```<br><br><br> |
|**会话存储** ||
|会话资源 |选择用于Harness 智能体会话持久化的会话资源，用于保存会话上下文和历史记录。<br><br>基础 Harness 已预置相关集成代码，配置后系统会自动注入对应的环境变量，帮助智能体快速接入会话持久化能力。 |

## 验证与发布

配置更新完成后，若当前入站身份认证方式为 **API Key**，您可以在右侧调试区域立即验证智能体效果，并综合回复效果、响应速度和使用成本判断是否继续调试。确认配置符合预期后，单击“创建Harness”按钮，将智能体发布至线上环境。

若当前入站身份认证方式为 **OAuth JWT**，由于不支持在线调试，请在确认配置无误后，直接单击“创建Harness”按钮，将智能体发布至线上环境。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6e004b66b0bcc1f7cb5c645ae57ce785.png)
