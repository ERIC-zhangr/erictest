通过在线测试可以直接验证技能或技能空间的实际运行效果。支持通过自然语言多轮对话或上传文件的方式发起调试，用于核验任务配置是否正常生效，整体设置是否符合业务诉求。

支持以单个技能为维度进行调试，或以技能空间为维度测试空间内所有技能的组合调用效果。

## 为什么进行在线测试

在线测试提供运行态验证能力，帮助开发者重点确认以下问题：

* **加载与调用验证**：确认技能或技能空间是否可被正常加载与调用。

* **任务稳定性验证**：验证在指定模型与环境配置下，是否能够稳定完成典型任务。

* **路由能力验证**：在多技能场景下，确认系统是否能够正确选择并调用合适的能力。

* **全链路验证**：核验附件上传、文件生成、文件修改和结果下载链路是否符合预期。

## 使用场景

* **验证单个技能的可用性**

   快速确认该技能是否能够正常理解输入、进入预期执行路径并返回有效结果。

* **验证技能空间的协同效果**

   当业务场景需依赖多个技能协同完成时，可通过在线测试验证技能组合是否完整、协同是否合理，以及系统是否能够围绕用户目标完成端到端任务。

* **开展典型案例走查**

   上线前可使用典型问题模拟真实用户输入，检查关键路径是否稳定，并提前发现提示词设计不清、输入边界不明确或输出结构不稳定等问题。

* **验证附件、文件处理与生成结果**

   如果技能涉及图片理解、文件读取、文件生成或文件修改，可通过在线测试验证附件上传、任务执行与文件下载的完整链路。

* **执行问题复现与回归测试**

   当问题修复后，可通过新对话重新执行相同用例，验证修复是否生效，并确认最新版本是否引入新的副作用。

## 使用限制

在线测试功能仅面向**自定义创建的技能**（包含从平台预置技能克隆生成的技能）开放。平台原生预置技能属于系统内置能力，不支持使用在线测试功能。

## 前提条件

* **已准备测试对象：** 根据测试维度的不同，请提前准备对应的测试对象。

   * **以单个技能为维度测试**：已完成目标技能创建，且其状态为**可用，** 详情参见 [手动创建技能](https://www.volcengine.com/docs/86681/2137204) 或 [通过 Vibe 创建技能](https://docs.volcengine.com/docs/agentkit/edit-skills-file?lang=zh)。

   * **以单个技能空间维度测试**：已完成目标 [技能空间创建](https://docs.volcengine.com/docs/agentkit/skills-space?lang=zh) 及相关技能创建，且该空间内至少包含一个技能。若创建技能时未将其加入空间，可参见 [添加/移除技能](https://docs.volcengine.com/docs/agentkit/adding-and-removing-skills?lang=zh)‌ 完成添加。

   * **已准备 MCP 服务（可选）**

   若需要调用 MCP 服务来获取外部工具或系统能力，请提前准备可用的 MCP 服务。如暂无可用 MCP 服务，请进入 MCP 服务页面完成 [MCP 服务创建](https://docs.volcengine.com/docs/agentkit/mcp-services?lang=zh)。

   * **已准备模型来源相关配置：** 在线测试功能支持多种模型来源。请根据所选模型来源，提前完成对应的权限开通、套餐订阅和 API Key 准备工作。

   > **说明**

   > API Key 是访问模型服务的鉴权凭证，用于支撑技能和智能体在测试、调试及运行过程中的模型调用。

   |模型来源 |前提条件 |说明 |
   |---|---|---|
   |方舟模型广场 |已完成方舟 API Key 创建 |若模型来源选择方舟模型广场，请先完成方舟 API Key 创建。API Key 用于访问方舟模型服务，详情请参见  [获取 API Key 并配置](https://docs.volcengine.com/docs/82379/1541594?lang=zh)。 |
   |Coding Plan 个人版 |* 已开通或订阅 Coding Plan 个人版<br><br>* 已获取 Coding Plan 专属 API Key |若模型来源选择 **Coding Plan 个人版**，请完成以下准备：<br><br><br>* 已开通或订阅 Coding Plan 个人版套餐，关于套餐说明、适用范围和使用限制，请参见 [Coding Plan 个人版套餐概览](https://docs.volcengine.com/docs/ark/coding-plan-personal-plan-overview?lang=zh)。<br><br>* 已完成方舟 API Key 的创建，详情请参见 [获取 API Key 并配置](https://docs.volcengine.com/docs/82379/1541594?lang=zh)。 |
   |Agent Plan 个人版 |* 已开通或订阅 Agent Plan 个人版<br><br>* 已获取 Agent Plan 专属 API Key |若模型来源选择 **Agent Plan 个人版**，请完成以下准备：<br><br><br>* 开通或订阅 Agent Plan 个人版套餐。套餐说明、适用范围和订阅入口请参见 [Agent Plan 个人版套餐概览](https://docs.volcengine.com/docs/82379/2366394?lang=zh)。<br><br>* 获取方式 Agent Plan 专属 API Key，详情请参见 [Agent Plan 个人版常见问题](https://docs.volcengine.com/docs/ark/agent-plan-personal-faq?lang=zh)。 |
   |AgentKit 模型网关 |已创建模型网关并获取对应 API Key |若模型来源选择 **AgentKit 模型网关**，请确保已在 AgentKit 中创建可用的 [模型服务](https://docs.volcengine.com/docs/agentkit/creating-model-service?lang=zh)，并获取模型网关的 **API Key。** <br><br>> **说明**<br><br><br>> **API Key**来源于已创建的模型服务对应的 **Proxy API Key**，不是上游模型供应商的原始 API Key。您需先在 AgentKit 中完成模型服务创建，并配置可用的 Proxy API Key。<br> |

## 对单个技能发起在线测试

针对指定技能发起独立测试，快速验证能力实现、输入约束和输出结构是否满足预期。

### 步骤一：进入目标技能在线测试页面

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 单击目标技能名称，并在页面右上角，单击“在线测试”按钮，进入在线测试页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e347a64499fc8803821164262a0d0596.png)

### 步骤二：配置**模型与运行参数（可选）**

当需要**切换模型来源**、**切换模型**、**调整 API Key**、**调用外部** **MCP 服务**，或为技能配置敏感凭证、服务地址、功能开关等运行参数时，可配置本步骤，否则请跳过。

* **配置模型**

   系统默认已选用方舟模型广场内的模型，您可按需更换模型，适配不同的推理能力需求。

   > 可根据任务复杂度、响应速度、输出风格等业务诉求选择合适模型，模型和选型推荐请参见 [模型广场](https://console.volcengine.com/ark/region:ark+cn-beijing/model?groupType=ModelGroups&vendor=Bytedance&view=DEFAULT_VIEW)。

   > **说明**

   > 模型将**按 Token 用量计费**，费用详情请参见 [模型服务计费说明](https://www.volcengine.com/docs/82379/1544681)。

   1. 单击当前模型下拉列表。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0720dc478358060a2a5e127832729a27.png)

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
      |模型 |单击**模型**下拉列表，选择当前技能调用的具体模型。<br><br>> **说明**<br><br><br>> 模型列表会**随所选模型来源动态变化**，仅展示当前来源下可用的模型。选择模型后，技能将在调试或运行时基于该模型发起请求。<br> |
      |API Key |系统默认已选择一个 API Key。单击 **API Key ** 下拉列表按需切换为其他可用的火山方舟 API Key。<br><br>> API Key 是访问火山方舟模型服务的鉴权凭证，切换后技能将使用所选凭证发起模型请求。 |
      |MCP 服务 |单击 **MCP 服务下拉列表**，选择用于提供外部工具或系统能力的 MCP 服务。如暂无可用 MCP 服务，请进入 MCP 服务页面完成 [MCP 服务创建](https://docs.volcengine.com/docs/agentkit/mcp-services?lang=zh)。 |
      |环境变量 |根据控制台界面提示的变量输入要求，输入**变量名**和**变量值**，配置技能运行时依赖的参数，例如访问凭证、服务地址或功能开关。<br><br>> 将敏感信息通过环境变量外置管理，可减少在技能文件中硬编码导致的信息泄露风险。<br><br><br>> **注意**<br><br><br>> 变量名称需与技能代码中读取的名称保持一致。<br> |

   2. 单击“保存”按钮，完成操作。

### 步骤三：发起在线测试

1. 选择以下任一方式发起调试：

   * **通过快捷提示词（推荐）** ：系统默认按照场景化预置对应测试提示词，**选中即可快速发起调试**，验证技能的实际运行效果，您可结合调试场景按需选用。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a903ef6c8f781b8fa5d7862ec2324323.png)

   * **自定义描述需求**：在对话框中输入待调试的指令，发送消息后即可启动调试，支持输入任意业务指令开展灵活测试。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_adeeb1aa0838f4167462ac6ca9b9efc4.png)

   > **说明**

   > 上传附件（可选）：如需补充业务背景或处理依据，可单击输入框下方的![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_bf46098576683f2eba81032d91c7d7d3.png)图标，上传文档、图片等参考材料。待上传的参考文件需符合以下要求：

   * > **文件类型**：当前仅支持 .doc、.docx、.ppt、.pptx、.pdf、.xlsx、.txt 文件类型。

   * > **文件大小**：单个文件大小不超过 5 MB。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_01321719c306532d2e2e53417d837a4e.png)

2. 查看任务执行过程与返回结果，核对输出内容、返回格式、业务逻辑等，判断是否符合业务预期。

   > **注意**

   > 测试结果仅临时保存。若退出当前页面或新建对话，原有测试结果将无法再次查看。

   * **结果符合预期**：技能可正常返回内容，输出结果、格式、业务逻辑均满足业务要求，可进行 [发布技能操作](https://docs.volcengine.com/docs/agentkit/publishing-skills?lang=zh)。

   * **需要补充信息**：若系统识别到需求描述不明确，或缺少关键业务规则、配置参数和场景信息，将提示补充相关内容。根据页面指引选择或输入缺失信息后，系统将继续执行技能测试。可重复补充和调整，直至测试结果符合预期。

### **步骤四：新建对话（可选）**

如当前对话的生成结果不符合预期、需要放弃当前上下文并重新发起在线测试，请单击 **+ 新对话**按钮，开启独立会话。新建会话后，可参考上述操作重新进行在线测试。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6f181fda98ab2dead41a30aa803f32cc.png)

> **说明**

> 测试结果仅临时保存，若新建对话，原有测试结果将无法再次查看。

### **步骤五：查看 Agent 执行轨迹（可选）**

完成一次在线测试任务后，如需了解技能的完整执行过程，定位耗时瓶颈、分析工具调用行为，可通过执行轨迹查看。

1. 单击![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_38902118eba0257fef2fe292af3729e7.png)图标，进入 Agent 执行轨迹查看页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_72760eb067c46d515ab0a1e4c0a54513.png)

2. 按需查看本次任务的调用链路、耗时分布与 Token 消耗等情况，参数说明如下：

   |参数 |**说明** |
   |---|---|
   |Trace ID |本次执行轨迹的唯一标识，便于定位单次任务并与其他场景的日志关联排查。 |
   |刷新 |单击“刷新”按钮，将重新拉取当前 Trace 的轨迹数据，适用于任务仍在执行或数据尚未完全上报的场景。 |
   |任务执行耗时 |本次任务从开始到结束的总耗时，用于整体判断响应速度。 |
   |大模型调用次数 |本次任务中触发大模型调用的次数。 |
   |工具调用次数 |本次任务中执行工具调用的次数。 |
   |Token 消耗 |本次任务消耗的 Token 总量，用于成本评估。 |
   |事件名称 |执行链路中的节点名称，按调用层级以树形结构展示，可展开或收起。 |
   |耗时 |单个事件的执行耗时，右侧以条形图长度直观呈现耗时占比与先后顺序。 |
   |Token 输入/输出消耗 |单次大模型调用的输入与输出 Token 数。 |
   |状态标签 |事件执行结果标识，例如“成功”。 |
   |查看原始数据 |单击“查看原始数据”按钮，可查看该事件的原始数据。若无输入输出详情，将提示“该事件原始数据无输入输出详情”。 |
   |起始时间 |该事件的开始执行时间。 |

3. **轨迹确认与后续操作**

   查看执行轨迹后，请核对调用链路、模型与工具调用情况、事件状态、耗时及 Token 消耗是否符合预期。

   * **轨迹符合预期**：调用链路与技能设计一致，模型与工具调用正常完成，事件状态无异常，耗时与 Token 消耗满足业务要求。

   * **轨迹不符合预期**：结合异常事件及其明细定位原因，调整技能流程或运行配置后，重新发起在线测试，并再次查看轨迹，确认问题是否解决。

   |**问题表现** |**排查与处理方式** |
   |---|---|
   |调用链路与预期不一致 |1. 展开调用树，检查是否存在遗漏、重复或非预期的调用。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b15fe35d7211450c243a2b382a748db6.png)<br><br>2. 查看相关事件的输入、输出及原始数据，按需调整技能操作流程或工具调用要求后，重新进行在线测试。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0148705ce2a9dcb71ec27d0dc4904383.png) |
   |模型或工具调用失败 |定位失败事件，查看原始数据及错误信息，检查模型配置、工具参数等，修正后重新进行在线测试。<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_39e7a1258416e6db481d12479dea37b9.png) |
   |任务耗时较长 |结合调用树定位耗时较长的模型或工具事件，检查是否存在重复调用、不必要的步骤或外部服务响应缓慢，按需优化技能流程。<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3f7e8eae445a780d7b07b04130cdc074.png) |
   |Token 消耗较高 |查看相关大模型调用的输入与输出 Token 数，检查是否存在冗余上下文、重复传入的资料或过长输出，按需精简输入和调整输出要求。<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_77dae3e0bbe9dbe8f216b9df7d9f0880.png) |
   |轨迹数据不完整 |单击“刷新”按钮尝试重新获取轨迹数据。 |

## 对技能空间发起在线测试

以技能**空间**为维度发起在线测试时，系统将基于空间内的全部技能执行任务，用于验证技能路由、协同执行及端到端任务完成效果。与单个技能测试不同，空间维度测试重点检查系统能否根据任务需求选择合适的技能，并完成多技能组合调用。

> **注意**

> 仅当技能**空间内已添加技能**时，才可按空间维度执行在线测试。若当前空间内不存在技能，需 [添加技能](https://docs.volcengine.com/docs/agentkit/adding-and-removing-skills?lang=zh#OWabEO7z) 后再进行在线测试。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 单击“技能空间”页签。

4. 在目标空间“操作”列，单击“在线测试”按钮，进入在线测试页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_722fbefae203cea9deb31247ae9b4a6c.png)

5. 按需配置模型和运行参数，查看任务执行过程和返回结果，确认技能路由、调用顺序、协同执行及最终输出是否符合预期。空间维度在线测试与单个技能在线测试基本一致，详情请参见 [对单个技能发起在线测试](https://docs.volcengine.com/docs/86681/2696509#ACvqiXWz)。
