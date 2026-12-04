通过 Vibe 创建技能是**一种对话式技能创建方式**。您可以使用自然语言描述业务需求、上传参考资料，结合多轮对话持续调整，逐步完成技能的创建、调试。该方式适合快速产出技能初始版本，依托后续调试验证降低开发门槛，提升交付效率。

## 背景信息

**Vibe** 指通过自然语言驱动、多轮对话逐步完善结果的 AI 辅助创建方式。相较于手动编写 SKILL.md、目录结构和脚本文件的传统方式，通过 Vibe 创建技能可用于将需求描述、参考材料和迭代反馈直接转化为可运行的技能初始结果。

**Vibe 技能**通过 **Skill\-creator** 解析创建需求并生成对应的技能。如有业务文件、会议记录、代码或其他参考材料，可随需求一并上传，帮助系统理解业务背景、处理规则和预期输出。

## 功能优势

* **零代码智能创建，0 基础也能搭建专属 AI 能力**

   无需编写代码，仅通过自然语言描述需求，AI 即可自动解析、调试并生成可执行技能，快速将业务流程与经验转化为标准化 AI 能力，大幅降低 AI 技能开发门槛。

* **一键发布资产沉淀，团队共享告别重复造轮子**

   通过的技能可一键注册至技能空间，成为共享 AI 资产，供成员与 Agent 便捷调用，实现经验复用，避免重复开发，提升协作效率。

* **沙箱隔离安全执行，全链路可溯稳定可靠**

   技能在隔离沙箱安全运行，不影响生产环境，执行日志完整可查，全流程可追溯、可管控，为企业AI规模化落地提供安全稳定保障。

## 前提条件

* **已准备模型来源相关配置：** 通过 Vibe 创建技能时，支持配置多种模型来源。为确保后续调试、测试和运行过程能够正常调用模型，请根据所选模型来源，提前完成对应的权限开通、套餐订阅及 API Key 准备工作。

   > **说明**

   > API Key 是访问模型服务的鉴权凭证，用于支撑技能和智能体在测试、调试及运行过程中的模型调用。

   |模型来源 |前提条件 |说明 |
   |---|---|---|
   |方舟模型广场 |已完成方舟 API Key 创建 |若模型来源选择方舟模型广场，请先完成方舟 API Key 创建。API Key 用于访问方舟模型服务，详情请参见  [获取 API Key 并配置](https://docs.volcengine.com/docs/82379/1541594?lang=zh)。 |
   |Coding Plan 个人版 |* 已开通或订阅 Coding Plan 个人版<br><br>* 已获取 Coding Plan 专属 API Key |若模型来源选择 **Coding Plan 个人版**，请完成以下准备：<br><br><br>* 已开通或订阅 Coding Plan 个人版套餐，关于套餐说明、适用范围和使用限制，请参见 [Coding Plan 个人版套餐概览](https://docs.volcengine.com/docs/ark/coding-plan-personal-plan-overview?lang=zh)。<br><br>* 已完成方舟 API Key 的创建，详情请参见 [获取 API Key 并配置](https://docs.volcengine.com/docs/82379/1541594?lang=zh)。 |
   |Agent Plan 个人版 |* 已开通或订阅 Agent Plan 个人版<br><br>* 已获取 Agent Plan 专属 API Key |若模型来源选择 **Agent Plan 个人版**，请完成以下准备：<br><br><br>* 开通或订阅 Agent Plan 个人版套餐。套餐说明、适用范围和订阅入口请参见 [Agent Plan 个人版套餐概览](https://docs.volcengine.com/docs/82379/2366394?lang=zh)。<br><br>* 获取方式 Agent Plan 专属 API Key，详情请参见 [Agent Plan 个人版常见问题](https://docs.volcengine.com/docs/ark/agent-plan-personal-faq?lang=zh)。 |
   |AgentKit 模型网关 |已创建模型网关并获取对应 API Key |若模型来源选择 **AgentKit 模型网关**，请确保已在 AgentKit 中创建可用的 [模型服务](https://docs.volcengine.com/docs/agentkit/creating-model-service?lang=zh)，并获取模型网关的 **API Key。** <br><br>> **说明**<br><br><br>> **API Key**来源于已创建的模型服务对应的 **Proxy API Key**，不是上游模型供应商的原始 API Key。您需先在 AgentKit 中完成模型服务创建，并配置可用的 Proxy API Key。<br> |

   * **已准备 MCP 服务（可选）**

   若需要调用 MCP 服务来获取外部工具或系统能力，请提前准备可用的 MCP 服务。如暂无可用 MCP 服务，请进入MCP 服务页面完成 [MCP 服务创建](https://docs.volcengine.com/docs/agentkit/mcp-services?lang=zh)。

   * **创建技能时关联技能空间（可选）**

   如需在创建技能的同时将其添加至目标技能空间，请提前完成 [技能空间创建](https://www.volcengine.com/docs/86681/2137203)。

   > **说明**

   > 创建技能时也可以暂不添加**技能空间**，后续支持随时将该技能添加至目标空间，详情参见 [加入/移除技能](https://docs.volcengine.com/docs/86681/2205065?lang=zh)。

## 操作步骤

### 步骤一：进入技能创建页面

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 选择“创建技能  **\>**  Vibe 创建”，进入创建页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a624ec82d593f5845cbc21004b248b25.png)

### 步骤二：配置**模型与运行参数（可选）**

当需要**切换模型来源、切换模型**、**调整 API Key**、调用外部 **MCP 服务**，或为技能配置敏感凭证、服务地址、功能开关等运行参数时，可配置本步骤，否则请跳过。

* **配置模型**

   系统默认选用方舟模型广场内的模型，您可按需更换模型，适配不同的推理能力需求。

   > 可根据任务复杂度、响应速度、输出风格等业务诉求选择合适模型，模型和选型推荐请参见 [模型广场](https://console.volcengine.com/ark/region:ark+cn-beijing/model?groupType=ModelGroups&vendor=Bytedance&view=DEFAULT_VIEW)。

   > **说明**

   > 模型将**按 Token 用量计费**，费用详情请参见 [模型服务计费说明](https://www.volcengine.com/docs/82379/1544681)。

   1. 单击当前模型下拉列表。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2ed506ee6c4f4fda15da5010f26d9240.png)

   2. 选择目标模型即可完成切换。

      > 当前**模型**下拉列表仅支持快速切换当前模型来源下已授权的模型，适用于在已确定模型来源的前提下，快速完成模型更换。若您需要进一步调整**模型来源**、**API Key**、**MCP 服务**或**环境变量**等运行配置，请参见下文“配置运行参数”完成相关设置。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_22f2d003cf042f3900c72acbb69bfac3.png)

* **配置运行参数**

   当默认模型或 API Key 不满足当前需求，或者技能运行依赖其他模型凭证、外部工具能力及自定义运行参数时，您可以通过**更多配置**进一步完成相关设置。

   1. 单击![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c71d8a611394d73a1203b020ff14165e.png)图标，参考下表配置相关运行参数。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e9879e72cffd11a57d567c34641337a0.png)

      |**参数** |**说明** |
      |---|---|
      |模型来源 |单击**模型来源**下拉列表，选择当前技能运行时需使用的模型来源。支持：<br><br>> **说明**<br><br><br>> 模型来源用于确定当前可选模型的展示范围以及对应的鉴权方式。切换模型来源后，系统会按新来源刷新**模型**下拉列表中的可选项，并自动清理当前配置中不再适用的鉴权凭证。建议您在切换模型来源后，重新确认模型和凭据配置是否符合当前使用需求。<br><br><br><br>* **方舟模型广场**<br><br>   适用于调用标准模型能力的场景。选择该来源后，您可以使用模型广场中当前账号已开通或已授权的模型，便于快速使用通用模型开展测试、调试或验证。模型选择范围由当前账号已开通或已授权的模型决定，详情请参见 [模型列表](https://docs.volcengine.com/docs/82379/1330310?lang=zh)。<br><br>* **Coding Plan 个人版**<br><br>   适用于调用 Coding Plan 个人版套餐模型，主打代码生成、编程辅助等研发场景。选择该来源后，您可以使用 Coding Plan 个人版提供的模型能力。若当前技能主要用于代码理解、代码生成、代码修改或研发辅助场景，建议优先选用。其适用范围和使用限制，请参见 [套餐概览](https://docs.volcengine.com/docs/ark/coding-plan-personal-plan-overview?_vtm_=0.0.c854860.d562002.0&lang=zh)。<br><br>* **Agent Plan 个人版**<br><br>   适用于 Agent Plan 个人版套餐，擅长多步骤任务、智能体推理、任务规划等复杂 Agent 应用场景。选择该来源后，即可使用 Agent Plan 个人版提供的模型能力。若当前技能需要更强的任务拆解、长链路执行或智能体协同能力，推荐选用。Agent Plan 当前支持的模型范围，请参见 [查询 Agent Plan 支持的模型列表](https://docs.volcengine.com/docs/ark/list-ark-agent-plan-model-api?lang=zh)。<br><br>* **AgentKit 模型网关**<br><br>   适用于通过统一网关管理模型调用、鉴权和流量治理的场景。选择该来源后，您可以通过 AgentKit 模型网关访问已接入的模型能力。若您希望统一管理上游模型供应商、隔离真实凭据、复用网关侧配置，或在团队/生产环境中以统一方式接入模型服务，推荐选用。 |
      |模型 |单击**模型**下拉列表，为本技能选择调用的具体模型。<br><br>> **说明**<br><br><br>> 模型列表会**随所选模型来源动态变化**，仅展示当前来源下可用的模型。选择模型后，技能将在调试或运行时基于该模型发起请求。<br> |
      |API Key |系统默认已选择一个 API Key。单击 **API Key 下拉列表**按需切换为其他可用的火山方舟 API Key。<br><br>> API Key 是访问火山方舟模型服务的鉴权凭证，切换后技能将使用所选凭证发起模型请求。 |
      |MCP 服务 |单击 **MCP 服务下拉列表**，选择用于提供外部工具或系统能力的 MCP 服务。如暂无可用 MCP 服务，请进入 MCP 服务页面完成 [MCP 服务创建](https://docs.volcengine.com/docs/agentkit/mcp-services?lang=zh)。 |
      |环境变量 |根据控制台界面提示的变量输入要求，输入**变量名**和**变量值**，配置技能运行时依赖的参数，例如访问凭证、服务地址或功能开关。<br><br>> 将敏感信息通过环境变量外置管理，可减少在技能文件中硬编码导致的信息泄露风险。<br><br><br>> **注意**<br><br><br>> 变量名称需与技能代码中读取的名称保持一致。<br> |

   2. 单击“保存”按钮，完成操作。

### 步骤三：发起技能创建

1. 选择以下任一方式发起发起技能创建。

   * **快捷提示词**：选择页面预置的**快捷提示词**卡片，并单击![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a3291490b438f1a4fca804935d3854ae.png)图标，可快速发起会话。适用于快速体验典型场景，或基于通用模板生成初始**技能**。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d8d446f74d66d1e8264c4de7b2de6dad.png)

   * **自定义描述需求**：在对话框中输入待创建技能的描述需求，并单击![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a3291490b438f1a4fca804935d3854ae.png)图标发起会话。该方式自由度更高，适用于目标明确、处理逻辑复杂或业务规则个性化的创建场景。

   > **说明**

   > 上传附件（可选）：如需补充业务背景或处理依据，可单击输入框下方的![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_bf46098576683f2eba81032d91c7d7d3.png)图标，上传文档、图片等参考材料。待上传的参考文件需符合以下要求：

   * > **文件类型**：当前仅支持 .doc、.docx、.ppt、.pptx、.pdf、.xlsx、.txt 文件类型。

   * > **文件大小**：单个文件大小不超过 5 MB。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_01321719c306532d2e2e53417d837a4e.png)

2. 发送创建指令后，系统将开始生成技能。整个生成过程分为两种场景，可按页面提示灵活跟进：

   * **无需补充信息**：若当前需求描述清晰、参考资料完备，系统无额外弹窗或文字提示，只需耐心等待系统自动完成全部生成工作，静待技能初始版本产出即可。

   * **需要补充信息**：若系统识别到需求存在模糊点、缺失关键业务规则、配置参数或场景信息，会主动弹出补充提示。您可根据页面指引，精准**选择或输入**对应的缺失信息，完善需求细节后，系统将继续推进技能生成流程，保障生成的技能贴合实际业务诉求。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e1382125025d8dadf9914055e8991c3e.png)

### 步骤四：查看 Agent 执行轨迹（可选）

Agent 完成一轮回复后，您可以查看对应任务的执行轨迹，了解调用过程，辅助排查执行异常、分析工具调用行为或定位耗时瓶颈。

1. 回复下方的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b91673c7e5de67d7588f5cbfac7ecb8f.png)图标，进入 Agent 执行轨迹查看页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c06613735c68da65d42ba64a8f894ec9.png)

2. 按需查看该轮任务的调用链路、事件状态、耗时分布及 Token 消耗。各项参数说明，请参见 [步骤五：查看 Agent 执行轨迹（可选）](https://docs.volcengine.com/docs/agentkit/online-test-1?lang=zh#5dRIhuLk)。

3. **轨迹确认与后续操作**

   查看轨迹后，请结合任务要求和技能设计，确认调用链路、模型与工具调用情况、事件状态、耗时及 Token 消耗是否符合预期。

   * **轨迹符合预期**：调用链路符合技能设计，必要的模型与工具调用正常完成，且耗时与 Token 消耗满足业务要求。可关闭轨迹查看页面，继续修改或试用技能。

   * **轨迹不符合预期**：查看相关事件的明细，定位异常原因，按需调整技能流程或运行配置后，重新执行对应任务，并再次查看轨迹，确认问题是否解决。详情参见 [步骤五：查看 Agent 执行轨迹（可选）](https://docs.volcengine.com/docs/agentkit/online-test-1?lang=zh#5dRIhuLk)。

### 步骤五：调试与发布技能

**技能**生成完成后，页面将展示生成结果卡片，包括技能名称、文件数量及文件版本等。您可以进行如下操作：

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e0cd76fa0da7d5d1f5adcd899ab59d84.png)

1. **查看生成文件**

   单击**生成结果卡片**，可以检查技能.md、执行脚本，确认目录结构、能力说明及实现内容符合预期。

   > **说明**

   > 如生成结果不符合预期，可继续通过对话提出修改要求，直至满足业务要求。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2ab98d417675fdd11780d9fa98d12769.png)

2. **试用技能**

   1. 在对话框中描述一个具体任务并发送，试用当前生成的技能任务。查看任务执行过程和返回结果，检查输出内容、返回格式等是否符合业务要求。

      > **示例**：“提取文档中的标题、正文、表格和图片信息，按照原文顺序输出为结构化 JSON。”

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2e424fbbf64aebdc7aae8908fd42a7c6.png)

   2. （**可选**）若生成文件或试用结果不符合预期，可继续通过对话补充修改要求。系统完成调整后，需再次发送任务进行试用，直至生成内容和运行效果符合预期。

3. **发布技能**

   确认生成文件及试用结果符合预期后，可将当前调试完成的技能版本发布上线。

   1. 在生成结果卡片右侧，单击“发布”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_41884a8128acf744262e4e19e3b45bed.png)

   2. 在**发布技能**页面确认待发布的技能，并完成以下配置：

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b543ec4fd4dcfabb3fb62464f57d2c8f.png)

      |**配置项** |**说明** |
      |---|---|
      |**选择技能** |展示当前对话生成的待发布**技能，** 发布完成后，该技能将作为独立资产保存。 |
      |**加入技能空间** |单击“加入技能空间”下拉列表，选择需要加入的目标 技能空间。发布后，可在该空间内管理和使用当前**技能**。<br><br>> **说明**<br><br><br><br>* > 创建 技能时也可以暂不添加**技能空间**，后续按需再将该技能加入目标空间，详情参见 [加入/移除 技能](https://docs.volcengine.com/docs/86681/2205065?lang=zh)。<br><br><br>* > 若现有可选的 技能空间不符合业务需求，您可以去 [技能空间创建](https://www.volcengine.com/docs/86681/2137203) 后，再进行选择。<br><br><br>* > 新建生成的 技能（初始版本为 v1）添加至 技能空间后，即可被智能体调用，**无需额外执行发布操作**。<br> |
      |**所属项目** |技能 所属项目，系统默认选择 default（默认项目）；也可按需切换项目或新建项目。<br><br>> **项目**是一组资源的集合。支持将当前创建的**技能**添加至指定**项目**，并按项目维度统一管理，以实现资源隔离与数据安全管控。项目更多信息请参见 [项目管理](https://www.volcengine.com/docs/86681/2075078)。<br><br><br><br>* 一个资源仅可归属于一个**项目**，如需更改**技能**所属项目，可单击所属项目下拉列表并选择目标项目。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c2d6e196aae6c256d5854e342ebfc38b.png)<br><br>* 选定项目后，创建的**技能**仅支持具有该项目权限的用户访问和使用。<br><br>* 如当前**项目**不符合业务需求，可单击“新建项目”按钮进行创建。创建完成后，返回当前页面并选择新建的**项目**。 |
      |**标签** |按需为技能添加标签，便于后续分类和检索。最多支持添加 20 个标签。 |

   3. 确认配置信息无误后，单击“发布”按钮，完成操作。

      发布完成后，您可前往控制台，选择“技能”，查看已发布的技能资产。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_10b4edce9ee6184d71040f60bcb145c6.png)

4. **其他操作（可选）**

   **下载 Skill**

如需在本地查看或留存该技能文件，可单击![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_776690634ff26f82e9b43b317327152c.png)图标将技能资源包下载至本地。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c05cdef6f233ee49d061564c1474f04f.png)

   **新建对话**

如需创建其他**技能**，或当前对话的生成结果不符合预期、需要放弃当前上下文并重新发起创建，请进行如下操作：

   1. 单击左侧面板顶部的 **+ 新对话**按钮，开启独立会话。新建会话后，可参考上述操作重新描述需求并创建技能。

      > **说明**

      * > 新建下一个对话前，必须先完成当前对话的首次消息发送。**例如**：您先创建了对话 A，必须先在对话 A 中发送一条消息（完成一轮首次交互），操作生效后，才能继续创建对话 B，以此类推，可以创建更多新对话。

      * > 每个对话对应一个独立的技能创建过程。新建对话不会删除或覆盖已有历史会话。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a07c770aff1034554aef32064060aba0.png)

   2. （可选）在左侧对话列表中选择目标会话，切换查看或单击![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_29583723cbca9264f362471777c5fccb.png)图标删除历史会话。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_71c40767e5b80f239418cb0e21ce5156.png)

   **查看产物**

技能生成后，您可以通过**产物**查看生成的技能文件及关联资源，核对技能说明、操作流程和模板内容是否符合预期。

   1. 单击页面右上角单击“产物”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_26241c76055331b349eee1365fb83cd6.png)

   2. 在左侧文件列表中，可查看技能目录及其文件结构，还可展开文件夹，查看其中的模板或其他关联资源。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6564edad02f52edffa3734096f00bc46.png)

   3. 单击目标文件，在右侧查看文件内容。例如，选择 SKILL.md，可查看技能名称、描述、输入输出要求及操作规则。

   4. 核对文件内容后，根据实际情况进行后续操作：

      * **内容符合预期**：关闭产物面板，继续完善技能或发布技能。

      * **内容不符合预期**：可返回对话提出修改要求，修改完成后再次查看确认。

## 后续步骤

技能 创建完成后，您还可以持续迭代技能内容、生成多个版本，以此适配业务需求的变化。更新技能仅会生成新版本，**还需执行发布操作，新版本能力才会在目标技能空间中生效**。

1. [更新技能](https://docs.volcengine.com/docs/86681/2205064)

2. [发布技能](https://docs.volcengine.com/docs/86681/2205063?lang=zh)
