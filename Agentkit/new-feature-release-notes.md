本文介绍了 AgentKit 服务各模块功能的发布动态，新特性将在各个地域（Region）陆续发布，欢迎体验。

## 2026年11月27日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|技能\-洞察调优 |新增**洞察调优**能力，基于 **Agent 的真实运行轨迹**，自动发现运行过程中的潜在问题，辅助您快速定位问题根因、获取优化建议并协助完成技能优化。 |[洞察调优概述](https://docs.volcengine.com/docs/agentkit/insight-tuning-overview?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |
|沙箱模板 |本次更新如下能力：<br><br><br>* 创建沙箱模板新增支持**磁盘**配置；使用预置模板创建沙箱模版时支持配置**云电脑**功能。<br><br>* 沙箱模板控制台整体升级，配置操作更简洁，配置指导更清晰。 |[创建沙箱模板](https://docs.volcengine.com/docs/agentkit/creating-tools?lang=zh) ||
|网关 \- MCP 服务 |创建 MCP 服务的后端服务不再支持“容器服务”，当前仅支持函数服务、固定域名两种后端服务形式。 |[方式二：使用导入/HTTP 转 MCP 方式创建](https://docs.volcengine.com/docs/agentkit/create-mcp-service-other-ways?lang=zh) ||

## 2026年11月24日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|智能体运行时 |新增运行时多 API Key 管理能力，支持同时配置最多 5 个独立有效的 API Key，可按需新增、移除或轮转凭证，配置保存后立即生效，无需重新部署运行时。 |[管理运行时 API Key](https://docs.volcengine.com/docs/agentkit/manage-runtime-api-key?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |
|网关 \- 模型服务 |“模型能力”列表升级为标签与摘要展示，完整呈现模型支持的模态、上下文窗口和思考档位，帮助您快速掌握模型规格，高效筛选合适的模型。 |* [创建模型服务](https://docs.volcengine.com/docs/agentkit/creating-model-service)<br><br>* [管理模型网关用量](https://docs.volcengine.com/docs/agentkit/managing-model-gateway-usage) ||
|技能 |支持创建技能后自动生成预置评测集，快速准备评测样本。 |[手动创建技能](https://docs.volcengine.com/docs/agentkit/create-skills?lang=zh) ||
||支持技能编排，以技能空间为维度，将多个技能串联为可复用、顺序稳定、可视化管理的执行链路。 |[编排技能](https://docs.volcengine.com/docs/agentkit/orchestrate-skill?lang=zh) ||

## 2026年11月23日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|网关 \- 模型服务 |* 创建模型时，支持配置模型能力元数据（输入/输出模态、上下文窗口等）；Credit 倍率支持统一倍率/峰谷倍率、按系数批量调整，并支持多模型批量“统一配置/按各模型配置”，用于统一成本口径、用量统计与历史调用追溯。<br><br>* 创建模型组时新增“路由与模型配置”，支持在候选模型池中**按权重**或**成本优先**选择模型。 |* [管理模型网关用量](https://docs.volcengine.com/docs/agentkit/managing-model-gateway-usage)<br><br>* [创建并授权模型组](https://docs.volcengine.com/docs/agentkit/create-and-manage-model-group) |* 华北2（北京）<br><br>* 华东2（上海） |
|技能 |支持通过技能广场选择目标技能并一键克隆，在已有能力基础上二次开发，快速完成技能创建。 |[手动创建技能](https://docs.volcengine.com/docs/agentkit/create-skills?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年11月19日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|技能 |**Vibe 创建 / 在线测试技能/ 技能评测**：支持查看 Agent 执行轨迹，展示任务调用链路、耗时及 Token 消耗，便于了解任务执行过程、排查异常或定位耗时瓶颈。 |* [通过 Vibe 创建技能](https://docs.volcengine.com/docs/agentkit/edit-skills-file?lang=zh)<br><br>* [在线测试技能](https://docs.volcengine.com/docs/agentkit/online-test-1?lang=zh)<br><br>* [查看评测结果并修复技能问题](https://docs.volcengine.com/docs/agentkit/view-evaluation-progress-and-report?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |
|网关 \- MCP 服务 |使用部署方式创建 MCP 服务时，支持通过上传 ZIP 代码包的方式创建。 |[创建 MCP 服务](https://docs.volcengine.com/docs/agentkit/mcp-services?lang=zh) ||

## 2026年11月17日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|产品计费 |新增**金额概览**能力，支持查看已产生费用、预估未来支出及费用构成，便于成本核对与预算规划。 |[查看费用趋势与明细](https://docs.volcengine.com/docs/agentkit/view-cost-details) |* 华北2（北京）<br><br>* 华东2（上海） |
|技能 |通过**上传压缩包**创建技能时，支持从单个 ZIP 文件中导入多个技能。您可在 ZIP 根目录下放置多个技能文件夹或嵌套 ZIP，系统将自动解析为独立技能。 |[手动创建技能](https://docs.volcengine.com/docs/agentkit/create-skills?lang=zh) ||
||* **Vibe 创建技能 / 在线测试技能**：提供查看 Agent 执行轨迹，了解技能每一轮任务的完整执行过程。<br><br>* **技能评测**：支持查看 Agent 执行轨迹；并可进一步跳转至可观测页面，查看完整会话分析。 |* [通过 Vibe 创建技能](https://docs.volcengine.com/docs/agentkit/edit-skills-file?lang=zh)<br><br>* [在线测试技能](https://docs.volcengine.com/docs/agentkit/online-test-1?lang=zh)<br><br>* [查看评测结果并修复技能问题](https://docs.volcengine.com/docs/agentkit/view-evaluation-progress-and-report?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |
|评测 |新增**无法评分**状态。当评分流程已执行，但缺少形成可靠结论所需的参考依据时，系统会标记为无法评分，而不会输出不可靠的分数；部分或全部用例无法评分不影响其他评估器和用例执行，报告按实际可评分覆盖率展示结果。 |[查看评估实验](https://docs.volcengine.com/docs/agentkit/view-assessment-experiment?lang=zh) ||

## 2026年11月16日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|网关 \- MCP 服务 |使用**部署 MCP 服务**的方式接入的 MCP 服务，在 MCP 详情中新增“资源管理”页签，其他方式接入的 MCP 服务暂不支持此功能。<br><br><br>* 支持管理 MCP 服务中的实例，包括查看实例日志、Webshell、删除实例。<br><br>* 支持配置最大实例数、最小实例数、单实例请求并发数和实例规格。 |[管理 MCP 服务的实例资源](https://docs.volcengine.com/docs/agentkit/manage-mcp-deployment-instance-resources) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年11月13日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|技能 |**Vibe 创建技能 / 在线测试技能**：在通过 Vibe 创建技能和在线测试技能时，支持按需选择模型来源及具体模型，以满足不同业务场景下的模型调用需求。 |* [通过 Vibe 创建技能](https://docs.volcengine.com/docs/agentkit/edit-skills-file?lang=zh)<br><br>* [在线测试技能](https://docs.volcengine.com/docs/agentkit/online-test-1?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |
||**技能评测**：支持配置**执行模型来源**和**评分模型来源**。用户在发起技能评测实验时，可分别为执行阶段和评分阶段选择不同模型来源，以满足不同评测任务对运行能力和评分能力的要求。 |[发起技能评测实验](https://docs.volcengine.com/docs/agentkit/management-skills-assessment?lang=zh) |华北2（北京） |
|评测 |评测能力升级为全自研新评测版本，新版围绕评测标准、运行稳定性与可扩展性进行了全面重构，能够更贴合业务需求，为 Agent 效果评估提供更有力的支撑。 |[评测概述](https://docs.volcengine.com/docs/agentkit/whatisareview?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年11月10日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|网关 \- 模型服务 |模型服务中接入**自定义**类型的模型提供商，协议支持快手**可灵**（Kling），用于对接快手可灵开放平台，将文生视频、图生视频等多模态生成能力纳入统一模型网关管理。 |[创建模型服务](https://docs.volcengine.com/docs/86681/2650648) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年11月06日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|网关 \- 网关实例 |* **私网出口** ：新增网关私网出口配置能力，支持为网关实例配置私网出口并访问私网后端。<br><br>* **自定义域名** ：新增网关自定义域名能力，支持通过自定义域名访问网关实例。 |* [配置网关私网出口](https://docs.volcengine.com/docs/agentkit/configure-gateway-private-network-egress)<br><br>* [配置自定义域名](https://docs.volcengine.com/docs/agentkit/manage-custom-domain) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年11月03日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|智能体运行时 |新增 **执行超时** 配置能力，支持设置单次同步请求的最大执行时长；当请求执行超过设定时长时，系统将自动终止请求并返回错误。通过合理配置执行超时，您可以在长耗时请求的成功率与异常请求的资源释放效率之间取得平衡。 |* [创建运行时](https://docs.volcengine.com/docs/agentkit/creating-agent-runtimes-in-console)<br><br>* [更新执行超时](https://docs.volcengine.com/docs/agentkit/update-execution-timeout) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年10月30日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|身份与权限 |创建访问规则时支持配置中间层 Agent，满足多 Agent 串联调用链路需求。 |[创建访问规则](https://docs.volcengine.com/docs/agentkit/create-access-rules) |* 华北2（北京）<br><br>* 华东2（上海） |
|Harness |Harness 是 AgentKit 提供的智能体（Agent）配置、调试与运行管理能力，帮助开发者基于模板快速创建智能体，并统一管理模型、提示词、能力和运行环境。 |* [创建 Harness](https://docs.volcengine.com/docs/agentkit/create-harness)<br><br>* [更新 Harness 配置或运行资源](https://docs.volcengine.com/docs/agentkit/update-harness-config-runtime-resources)<br><br>* [查看配置和运行资源信息](https://docs.volcengine.com/docs/agentkit/view-config-resource-info)<br><br>* [删除 Harness](https://docs.volcengine.com/docs/agentkit/delete-harness) ||

## 2026年10月29日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|网关 \- MCP 服务 |以“部署 MCP 服务”的方式创建的 MCP 服务，支持配置常驻最小实例数、可扩容的最大实例数等实例配置。 |[创建 MCP 服务](https://docs.volcengine.com/docs/agentkit/mcp-services?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |
|沙箱模板 |沙箱模板新增实例容量管理能力。<br><br><br>* 支持查看模板下的实例总数、运行实例数、已创建实例数量、最大实例数量等信息。<br><br>* 支持按需设置该模板可创建的最大实例数量。 |[查看并设置实例容量](https://docs.volcengine.com/docs/agentkit/view-and-set-instance-capacity) ||
|产品计费 |新增套餐包计费方式。相比按量计费，套餐包通常可享受更高折扣，适用于资源用量相对稳定的业务场景。 |* [套餐包概述](https://docs.volcengine.com/docs/agentkit/package-overview)<br><br>* [购买套餐包](https://docs.volcengine.com/docs/agentkit/purchase-package)<br><br>* [续费套餐包](https://docs.volcengine.com/docs/agentkit/renew-package)<br><br>* [查看套餐包详情](https://docs.volcengine.com/docs/agentkit/view-package-details) ||
|技能评测 |提供将已完成的评测结果导出为 HTML 或 JSON 文件并保存到本地，便于离线查看、归档留存、结果复盘或与团队成员共享等。 |[导出评测实验报告](https://docs.volcengine.com/docs/agentkit/export-evaluation-experiment-report?lang=zh) |华北2（北京） |

## 2026年10月27日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|沙箱模板 |基于配置了私网访问的沙箱模板，手动创建 AgentKit 类型的沙箱实例时，支持配置 EFS 挂载点。 |* [创建沙箱模板](https://docs.volcengine.com/docs/agentkit/creating-tools?lang=zh)<br><br>* [手动创建沙箱实例](https://docs.volcengine.com/docs/agentkit/creating-tool-instances?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |
|网关 \- MCP 服务 |安装了 Identity 鉴权插件的 MCP 服务，在调试时需配置 Identity 鉴权相关的 Token 信息，基于指定的 Identity 权限空间校验请求身份与权限策略，只有鉴权通过才能发起调试。 |[调试 MCP 服务](https://docs.volcengine.com/docs/agentkit/testing-mcp-service) ||
|网关 \- 模型网关 |模型服务新增**模型组**能力。您可将多个已接入的上游模型组合为统一调用名称，应用在请求的`model`字段中填写该名称后，网关会按配置权重选择组内模型。<br><br><br>* 当组内重试仍未成功时，最多调用一次备用模型。<br><br>* 模型组支持单独授权给 Proxy API Key，并提供模拟调用调试，用于验证授权和路由结果。 |* [创建并授权模型组](https://docs.volcengine.com/docs/agentkit/create-and-manage-model-group?lang=zh)<br><br>* [管理模型网关用量](https://docs.volcengine.com/docs/agentkit/managing-model-gateway-usage?lang=zh)<br><br>* [调用模型服务](https://docs.volcengine.com/docs/agentkit/call-model-service?lang=zh) ||

## 2026年10月23日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|沙箱模板 |沙箱模版新增 E2B 协议兼容能力，开启后，可使用 E2B API Key 调用沙箱模板。<br><br>支持在沙箱模板列表中单独创建 E2B API Key，或在创建、更新沙箱模板时按需创建。完整 Key 仅在创建成功时展示一次，后续可在凭据管理中查看、绑定、轮换或删除。 |* [创建沙箱模板](https://docs.volcengine.com/docs/86681/1847934)<br><br>* [创建和管理 E2B API Key](https://docs.volcengine.com/docs/agentkit/create-manage-e2b-api-key?lang=zh&TagIDs=2%2C484%2C400)<br><br>* [更新 E2B 配置](https://docs.volcengine.com/docs/agentkit/update-e2b-config?lang=zh&TagIDs=2%2C484%2C400) |华北2（北京） |

## 2026年10月22日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|ChatKit |ChatKit 首次上线，为 Agent 应用提供开箱即用的对话界面开发能力，支持流式回答、会话管理和多种后端适配，帮助开发者更快搭建对话页面，并接入自己的模型或 Agent 服务。 |* [ChatKit 概述](https://docs.volcengine.com/docs/agentkit/chatkit-reference?lang=zh)<br><br>* [使用 ChatKit 快速搭建对话界面并接入模型或 Agent 服务](https://docs.volcengine.com/docs/agentkit/quick-build-chat-interface-with-chatkit?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |
|网关 \- 网关插件 |智能体运行时类型的专属网关支持插件功能，当前提供以下两款插件。<br><br><br>* **自定义服务扩展**：支持将自有服务接入请求/响应处理链路，处理逻辑由用户自行实现，灵活扩展网关能力。<br><br>* **Identity 鉴权**：通过 Identity 鉴权插件控制智能体运行时访问权限。插件会从请求 Header 中提取 Token，并基于指定的 Identity 权限空间校验请求身份与权限策略。鉴权失败时，请求将被拒绝。 |[配置专属网关插件](https://docs.volcengine.com/docs/86681/2673991) ||

## 2026年10月21日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|技能 |技能评测能力升级：<br><br><br>* 新增产物评测和多轮对话评测，覆盖更多技能验证场景。<br><br>* 评测链路完成解耦改造，评测执行环节和评分环节可独立调度、互不绑定，方便灵活配置评测任务。 |[发起技能评测实验](https://docs.volcengine.com/docs/agentkit/management-skills-assessment?lang=zh) |华北2（北京） |

## 2026年10月20日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|网关 \- 网关插件 |支持通过 Identity 鉴权插件控制 MCP 工具访问权限。插件会从请求 Header 中提取 Token，并基于指定的 Identity 权限空间校验请求身份与权限策略。鉴权失败时，请求将被拒绝。 |[配置专属网关插件](https://docs.volcengine.com/docs/86681/2673991) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年10月14日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|身份与权限 |身份与权限模块改版优化，完成首次上线，提供全新的身份认证与资源权限管控能力。 |* [创建访问规则](https://docs.volcengine.com/docs/agentkit/create-access-rules)<br><br>* [凭据概述](https://docs.volcengine.com/docs/agentkit/credential-overview?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年10月10日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|技能 |新增技能工作台，聚合近期访问技能与质量、安全、评测待办事项，方便快速定位技能并集中处理待办。 |[查看技能工作台](https://docs.volcengine.com/docs/agentkit/view-skill-workbench?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年10月08日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|AgentKit Studio |* AgentKit Studio  **「传统模式」 ** 新增 ** 「从工作区新建」 ** 创建 Agent 方式，作为持久化云端代码项目。同时，工作区还为您提供了云端 VS Code，方便您在线编写、调试和管理项目代码。<br><br>* 配置 LLM 智能体时，支持为每个智能体添加 **Fallback** 模型（有序的回退模型），当主模型不可用时按顺序自动切换，提升智能体的可用性与稳定性。 |[使用 AgentKit Studio 搭建并部署 Agent](https://docs.volcengine.com/docs/86681/2630032) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年09月24日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|技能 |为提升使用体验，现将原「Skill 中心」更名为技能，原「Skill 空间」更名为技能空间。本次仅修改展示名称，功能与已有资源不受影响。 |[技能概述](https://docs.volcengine.com/docs/agentkit/skills-overview?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |
||新增 A/B 对照评测能力，可区分模型原生能力与技能带来的实际能力增益、对比同一技能不同版本的优化效果、比较不同技能在相同测试条件下的能力表现。 |* [发起技能评测实验](https://docs.volcengine.com/docs/agentkit/management-skills-assessment?lang=zh)<br><br>* [查看评测结果并修复技能问题](https://docs.volcengine.com/docs/agentkit/view-evaluation-progress-and-report?lang=zh) |华北2（北京） |

## 2026年09月23日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
| <br><br>技能 |新增通过 Vibe 创建技能能力，支持使用自然语言描述业务需求，配合多轮对话由 AI 自动生成并迭代完善技能，大幅降低技能开发门槛。 |[通过 Vibe 创建技能](https://docs.volcengine.com/docs/agentkit/edit-skills-file?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |
||新增在线测试能力，支持以单个技能或技能空间为维度发起在线测试，验证 技能运行效果。 |[在线测试技能](https://docs.volcengine.com/docs/agentkit/online-test-1?lang=zh) ||
|网关 \- 模型接入 |模型网关新增基于 Credits 的用量管控能力。Credits 是用于企业内部治理的统一用量单位，可帮助管理员按统一口径管理不同模型的调用额度。<br><br>> **说明**<br><br><br>> Credits 不代表账户余额、充值权益、账单金额或模型价格，仅用于企业内部用量治理。<br> |[管理模型网关用量](https://docs.volcengine.com/docs/86681/2685075) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年09月21日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|Skill 中心 |新增质量检查能力，识别结构缺失、配置异常和实现不完整等问题，提升 Skill 的交付质量。 |[查看并修复质量检查问题](https://docs.volcengine.com/docs/agentkit/view-quality-inspection?lang=zh) |* 华北2（北京）<br><br>* 华东2（上海） |
||新增安全扫描能力，支持识别 Skill 中的敏感信息、危险操作和高风险依赖，降低上线安全风险。 |[查看并修复安全扫描问题](https://docs.volcengine.com/docs/agentkit/review-and-fix-security-scanning-issues?lang=zh) ||
||新增 Skill 评测能力，支持通过测试用例验证 Skill 功能表现，辅助判断是否符合预期。 |* [发起技能评测实验](https://docs.volcengine.com/docs/agentkit/management-skills-assessment?lang=zh)<br><br>* [查看评测结果并修复 Skill 问题](https://docs.volcengine.com/docs/AgentKit/view-evaluation-progress-and-report?lang=zh) |华北2（北京） |

## 2026年09月17日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|知识库 |支持 Agent 使用 API Key 完成身份鉴权并调用知识库。 |* [使用 API Key 鉴权访问 Viking 知识库](https://docs.volcengine.com/docs/86681/2687977)<br><br>* [在Agent中集成知识库](https://docs.volcengine.com/docs/86681/1883770) |* 华北2（北京）<br><br>* 华东2（上海） |
|AgentKit CLI |支持通过浏览器一键登录火山账号完成 CLI 授权，无需再手动配置 AK/SK 即可调用云资源。 |[使用 AgentKit CLI 开发并部署 Agent](https://docs.volcengine.com/docs/86681/1844871) ||
|沙箱模板 |创建预置 ArkClaw Sandbox、Hermes Sandbox、Code Sandbox 类型沙箱模板时，支持配置 Skills 空间与内置技能，以便沙箱实例启动后自动具备所需技能能力。 |[创建沙箱模板](https://docs.volcengine.com/docs/86681/1847934) ||
|网关 \- MCP |MCP 服务 / MCP 工具集现已全面兼容 MCP 2026\-07\-28 协议。支持使用无状态协议调用 MCP 服务和 MCP 工具集，原有调用方式不受影响。 |[MCP 协议版本兼容性说明](https://docs.volcengine.com/docs/86681/2687981) ||
|网关 \- 网关插件 |网关插件功能优化。配置凭据转换插件规则时，支持同时选择多个 MCP 服务作为生效资源。 |[配置专属网关插件](https://docs.volcengine.com/docs/86681/2673991) ||

## 2026年09月11日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|网关 |MCP 类型专属网关新增插件能力当前提供以下两款插件。<br><br><br>* **凭据转换**：支持将请求中的认证凭据按规则转换后发往后端服务，满足不同后端服务的鉴权适配需求。<br><br>* **自定义服务扩展**：支持将自有服务接入请求/响应处理链路，处理逻辑由用户自行实现，灵活扩展网关能力。 |[配置专属网关插件](https://docs.volcengine.com/docs/86681/2673991) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年09月10日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|沙箱实例 |沙箱模板开启“快照”功能后，支持随时手动为沙箱实例创建快照。 |[使用快照备份与恢复实例](https://docs.volcengine.com/docs/86681/2604760) |* 华北2（北京）<br><br>* 华东2（上海） |
|网关 \- MCP |在私网场景下，MCP 可使用私网域名进行调试。 |* [调试 MCP 服务](https://docs.volcengine.com/docs/86681/2222940)<br><br>* [调试 MCP 工具集](https://docs.volcengine.com/docs/86681/2227880)<br><br>* [开启/关闭私网域名公网解析](https://docs.volcengine.com/docs/86681/2684990) ||
|网关 \- 模型服务 |模型网关支持从 Proxy API Key 和模型两个维度控制 Token 用量。 |[管理模型网关用量](https://docs.volcengine.com/docs/86681/2685075) ||

## 2026年09月04日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|AgentKit Studio |AgentKit Studio 新增 **「快速模式」** ，通过该模式构建的 Agent 自动内置 **CreateAgentToolset**（动态智能体委派工具集），可在运行时按任务动态创建子 Agent 协同执行，并支持自主规划、多智能体协作、任务过程可追踪和结果自动汇总，让复杂任务处理更高效。 |[使用 AgentKit Studio 搭建并部署 Agent](https://docs.volcengine.com/docs/86681/2630032) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年09月03日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|沙箱模板 |* 优化自定义类型沙箱模板的默认启动命令和端口。<br><br>* 优化预置模板类型沙箱模板的 IAM 角色校验逻辑。 |[创建沙箱模板](https://docs.volcengine.com/docs/86681/1847934) |* 华北2（北京）<br><br>* 华东2（上海） |
|记忆库 |导入记忆库新增“状态”列，便于用户直观查看待导入记忆库的当前状态，减少因信息缺失造成的理解偏差。 |[导入记忆库](https://docs.volcengine.com/docs/86681/2205109) ||
|Skill 中心 |通过上传压缩包方式创建 **Skill** 时，支持批量创建。 |[创建 Skill](https://docs.volcengine.com/docs/86681/2137204?lang=zh) ||

## 2026年09月01日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|智能体运行时 |支持创建使用专属网关或共享模式的智能体运行时，其中专属网关适用于生产环境，共享模式适用于 POC 和低流量验证。 |[创建运行时](https://docs.volcengine.com/docs/86681/1844831) |* 华北2（北京）<br><br>* 华东2（上海） |
|网关 |支持创建智能体运行时类型的专属网关实例，用于挂载智能体运行时类型的资源；支持查看共享网关 ID、内部服务资源、计费状态等信息。 |* [创建专属网关实例](https://docs.volcengine.com/docs/86681/2650647?lang=zh)<br><br>* [查看共享网关信息](https://docs.volcengine.com/docs/86681/2670556?type=preview) ||
|沙箱模板 |* 沙箱模板新增 **MCP 服务**配置项。创建沙箱模板时，开启该开关后，沙箱将以 MCP 服务形式对外开放能力，支持第三方 Agent 通过 MCP 协议快速接入与调用，有效降低跨 Agent 能力集成的接入成本。<br><br>* 沙箱模板的**入站身份认证**新增 **OAuth JWT** 方式。使用 OAuth JWT 对调用方身份进行验证，满足更高安全合规要求的接入场景。 |[创建沙箱模板](https://docs.volcengine.com/docs/86681/1847934) ||

## 2026年08月31日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|产品计费 |AgentKit 网关形态全面升级。MCP（MCP服务、MCP工具集）和智能体运行时费用按各资源**实际用量**和各资源使用的网关实例形态计费。 |* [计费说明](https://docs.volcengine.com/docs/86681/2480915)<br><br>* [计费方式](https://docs.volcengine.com/docs/86681/2480916)<br><br>* [变更独享网关实例规格说明](https://docs.volcengine.com/docs/86681/2480914) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年08月28日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|AgentKit Studio |云端部署 AgentKit Studio 时：<br><br><br>* 支持启用用户池的本地账号登录流程，便于在受控环境中进行功能验证和测试。<br><br>* 当检测到创建云资源所需权限缺失时，支持忽略权限问题并继续尝试创建云资源，可用于部署链路验证和权限排查。 |[使用 AgentKit Studio 搭建并部署 Agent](https://docs.volcengine.com/docs/86681/2630032) |* 华北2（北京）<br><br>* 华东2（上海） |
|网关 |**网关实例**<br><br><br>* 新增**监控**与**日志**能力，支持通过 QPS、请求次数、入口 / 出口总带宽等多维度观测服务运行状态；同时提供访问日志，可用于追踪请求记录与排查问题。<br><br>* 支持对网关实例进行**规格变更**，满足业务增长或资源调整需求。<br><br><br>**模型服务**<br><br>新增**监控**与**日志**能力，可观测推理 Token 消耗、缓存效率、推理时延等关键业务数据，同时提供访问日志，辅助问题排查与业务优化。 |* [创建网关实例](https://docs.volcengine.com/docs/86681/2650647)<br><br>* [变更网关实例规格](https://docs.volcengine.com/docs/86681/2662814)<br><br>* [查看网关实例监控数据](https://docs.volcengine.com/docs/86681/2666469?lang=zh)<br><br>* [查看模型服务监控数据](https://docs.volcengine.com/docs/86681/2665525?lang=zh)<br><br>* [开启日志](https://docs.volcengine.com/docs/86681/2118195?lang=zh) ||

## 2026年08月27日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|Skills 中心 |优化 Skill 更新操作入口，简化操作链路，提升 Skill 相关操作的使用体验。 |* [更新 Skill](https://docs.volcengine.com/docs/86681/2205064)<br><br>* 查看 Skill 的变更详情 |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年08月21日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|智能体运行时 |创建运行时时，实例规格最低支持 0.5 vCPU。 |[创建运行时](https://docs.volcengine.com/docs/86681/1844831) |* 华北2（北京）<br><br>* 华东2（上海） |
|网关 |AgentKit 网关形态升级，新增专属网关实例，支持创建和管理模型服务，并可在 Agent 中直接集成调用。 |* [创建网关实例](https://docs.volcengine.com/docs/86681/2650647)<br><br>* [管理网关实例](https://docs.volcengine.com/docs/86681/2650686)<br><br>* [创建模型服务](https://docs.volcengine.com/docs/86681/2650648)<br><br>* [在 Agent 中集成模型信息](https://docs.volcengine.com/docs/86681/2653449) ||
|AgentKit Studio |* 新增 **智能模式 ** 和 **从存量项目迁移** 两种 Agent 创建方式。您既可以通过自然语言描述需求创建 Agent，也可以将基于 LangChain、LangGraph、Dify 等框架开发的现有 Agent 项目迁移并发布到 AgentKit。<br><br>* 支持通过 Harness Sidecar 在不修改 Agent 主体代码的情况下，提升 Agent 的运行稳定性和任务成功率。<br><br>* 支持预装 CLI 工具，或通过自定义 Dockerfile 构建 Agent 运行时镜像功能。 |[使用 AgentKit Studio 搭建并部署 Agent](https://docs.volcengine.com/docs/86681/2630032) ||

## 2026年08月14日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|沙箱模板 |创建预置 Skill Sandbox 类型沙箱模板时，支持配置 Skills 空间与内置技能，以便沙箱实例启动后自动具备所需技能能力。 |[创建沙箱模板](https://docs.volcengine.com/docs/86681/1847934) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年08月07日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|智能体运行时 |* 新增支持使用已开启公网访问的跨账号镜像创建运行时的能力。<br><br>* 当运行时网络配置方式为“私网访问”时，可在详情页查看关联的 VPC 和子网 ID，支持跳转至子网详情页获取子网网段（IPv4 CIDR）等信息。 |* [创建运行时（控制台）](https://docs.volcengine.com/docs/86681/1844831)<br><br>* [查看运行时网络信息](https://docs.volcengine.com/docs/86681/2624342) |* 华北2（北京）<br><br>* 华东2（上海） |
|沙箱模板 |预置沙箱模板新增 ArkClaw Sandbox、Hermes Sandbox。其中 ArkClaw Sandbox 下的实例支持配置消息渠道，用自然语言与实例背后的 Agent 对话，触发对该实例的运行时操作。 |* [模板类型](https://docs.volcengine.com/docs/86681/2157342)<br><br>* [创建沙箱模板](https://docs.volcengine.com/docs/86681/1847934)<br><br>* [为 ArkClaw Sandbox 类型的沙箱模板实例添加消息渠道](https://docs.volcengine.com/docs/86681/2625670) ||

## 2026年07月31日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|网关 |当 MCP 服务或 MCP 工具集网络配置方式为“私网访问”时，可在详情页查看关联的 VPC 和子网 ID，支持跳转至子网详情页获取子网网段（IPv4 CIDR）等信息。 |* [查看 MCP 服务网络信息](https://docs.volcengine.com/docs/86681/2611395)<br><br>* [查看 MCP 工具集网络信息](https://docs.volcengine.com/docs/86681/2611402) |* 华北2（北京）<br><br>* 华东2（上海） |
|会话资源管理 |新增支持创建或导入 Serverless PostgreSQL 类型的数据库作为会话资源。 |* [会话管理概述](https://docs.volcengine.com/docs/86681/2175471)<br><br>* [创建会话资源](https://docs.volcengine.com/docs/86681/2221522)<br><br>* [导入会话资源](https://docs.volcengine.com/docs/86681/2221520)<br><br>* [在Agent中集成会话资源](https://docs.volcengine.com/docs/86681/2175472) ||

## 2026年07月24日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|沙箱模板 |创建沙箱模板时支持快照配置，开启快照后平台会在实例到期前自动创建快照，保存实例数据和环境，快照可用于恢复模板实例。 |* [创建沙箱模板](https://docs.volcengine.com/docs/86681/1847934)<br><br>* [使用快照恢复实例](https://docs.volcengine.com/docs/86681/2604760) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年07月17日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|智能体运行时 |AgentKit 新增 Webshell 功能，支持在实例管理页面直接打开浏览器终端，访问运行中的实例并执行命令行操作，适用于深度调试与排查场景。 |[通过 Webshell 查看运行时实例](https://docs.volcengine.com/docs/86681/2272053) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年07月10日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|沙箱模板 |沙箱模板新增 Code Sandbox 类型，专为代码开发场景设计，支持代码生成、调试、依赖安装、脚本执行及测试验证。 |[创建沙箱模板](https://docs.volcengine.com/docs/86681/1847934) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年06月19日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|Harness |AgentKit Harness是一套面向研发团队的Agent全生命周期工具链，把一个Agent从初始化、配置、部署，到调用与日志查询的完整路径，汇聚到同一条CLI之内。 |\- |华北2（北京） |
|身份与权限 |* 新增企业组织架构管理，支持常见IdP的组织架构直接导入；支持批量用户导入；新增对云凭据托管的支持；支持级联委托链下的身份传递。<br><br>* 新增对Agent、MCP服务、Skill 和知识库文档的细粒度访问控制能力。 |[身份与权限](https://www.volcengine.com/docs/86681/2175468) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年06月10日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|Codex |Codex是运行在沙箱内的AI编码Agent，擅长编写代码、执行脚本与修改文件。借助云端沙箱，Codex在隔离环境中运行，支持会话恢复与产物持久化，适合AI编码、批量任务执行及长时运行场景，无需在本地安装和配置Codex环境。 |[通过AgentKit CLI在沙箱中运行Codex](https://www.volcengine.com/docs/86681/2549756) |华北2（北京） |

## 2026年05月29日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|评测\-会话分析 |会话分析面向 Agent 产品的业务观测与体验分析，核心目标是把单条消息、整段会话、执行链路和评估结果串成一条可分析、可下钻、可诊断的分析路径，同时提供会话满意度分析、情绪诊断功能，帮助 Agent 业务方快速定位用户问题。 |会话分析概述 |* 华北2（北京）<br><br>* 华东2（上海） |
|评测\-评估打标 |Agent 运营分析提供 LLM 评估打标工具，支持针对线上真实数据发起运营评估任务，智能评估 Agent 的调用链路（Trace）、会话（Session），并提供分析报告，洞察 Agent 指标增长。 |评估打标概述 ||

## 2026年05月27日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|AgentKit |AgentKit正式商用。 |\-\- |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年04月10日

|功能模块 |功能描述 |**文档链接** |发布地域 |
|---|---|---|---|
|A2A中心 |A2A智能体注册完成后，即可被其他智能体应用作为A2A Agent资源进行调用。在ArkClaw企业版应用中心注册该A2A智能体后，可在用户端通过自然语言或`@`命令指定ArkClaw调用该智能体。 |[A2A中心概述](https://www.volcengine.com/docs/86681/2229299?lang=zh)<br><br> |* 华北2（北京）<br><br>* 华东2（上海） |
|网关 |MCP服务可被ArkClaw应用中心注册并使用。在ArkClaw企业版应用中心注册该MCP资源后，可在用户端通过自然语言或`/`命令指定ArkClaw调用该MCP服务。 |[网关概述](https://www.volcengine.com/docs/86681/1846356?lang=zh) ||

## 2026年03月06日

|功能模块 |功能描述 |**控制台界面及文档链接** |发布地域 |
|---|---|---|---|
|应用广场 |新增应用实验模板。您可在创建实验时，直接选择应用实验模板来快速新建指定评测对象在某些场景下的评测实验并跟效果变化趋势。 |[使用应用模板](https://www.volcengine.com/docs/86681/2120712)<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e32e112c8faf690207c3ed2eaf89f82a.png) |* 华北2（北京）<br><br>* 华东2（上海） |
|智能体运行时 |* 单个账号在单个地域可创建智能体运行时数量升级至20。<br><br>* 单个智能体运行时可创建的实例数量升级为20。<br><br>* 支持将Agent注册到A2A空间，使业务应用可基于A2A智能体空间发现、调度和交互外部智能体。 |* [使用限制](https://www.volcengine.com/docs/86681/1844829)<br><br>* [创建时接入A2A空间](https://www.volcengine.com/docs/86681/1844831)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b3fa2a87be18a76458e358ecde2b9845.png)<br><br>* [更新A2A空间](https://www.volcengine.com/docs/86681/2249605)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3b621d3586bb6cced75cd8c1b721dd85.png) ||
|A2A中心 |Agent to Agent（A2A）是Google推出的开放协议，旨在实现不同框架与供应商的AI Agent之间的互联互通与协作。A2A中心将统一管理平台内外的A2A Agent通信，并基于底层网关提供标准的A2A协议的同步/异步通信能力。 |[A2A中心概述](https://www.volcengine.com/docs/86681/2229299)![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a35216fb914339f46dcdd1ae19c3b0a7.png) ||
|观测 |新增MCP工具集监控。从MCP工具集的带宽流量、请求调用、检索类型、性能延时、工具索引等维度，了解其运行状态。 |[查看MCP工具集监控数据](https://www.volcengine.com/docs/86681/2206797)<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_80ab9188338779ce02d3e21f413ea1fd.png) ||
||MCP服务监控新增“公网出向响应带宽”指标，用于监控MCP服务每秒响应MCP客户端（调用方）的流量。 |[查看MCP服务监控数据](https://www.volcengine.com/docs/86681/2117511)<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_67f8d89d3e383dbd8bd2d13bd954add4.png) ||
||* Trace数据回流<br><br>   将Trace数据批量导出至智能体平台的评测集，并基于评测集中的Trace样本直接发起评测实验，实现从线上真实数据到评测验证的闭环，提升可观测平台诊断能力的准确性与可靠性。<br><br>* 洞察大盘新增会话看板能力。针对AgentKit中所有会话提供的分析看板，可视化展示会话相关数据和趋势。目前提供：<br><br>   * 活跃session趋势图 <br><br>   * 平均会话轮数趋势图 <br><br>   * 平均会话Token消耗数量趋势图 |\-\- ||
|IAM权限 |* 新增AgentKitDeveloperAccess（系统预置策略）。<br><br>   * 适用对象：IAM用户，面向AgentKit的开发和测试人员。<br><br>   * 权限范围：可完整使用AgentKit相关功能，但不包含服务开通、授权管理、角色创建等管理员高阶权限。如需上述权限，需由主账号完成服务开通与授权操作。<br><br>* 支持项目级指定，但依赖服务（火山方舟、智能体身份和权限管理平台、访问控制、大模型应用防火墙、应用性能监控全链路版）存在部分接口不支持项目级授权，因此需同步将对应策略授予全局范围。 |* [AgentKitDeveloperAccess](https://www.volcengine.com/docs/86681/1860247)<br><br>* [为IAM用户授权AgentKit权限](https://www.volcengine.com/docs/86681/2239800) ||

## 2026年02月28日

|功能模块 |功能描述 |**控制台界面及文档链接** |发布地域 |
|---|---|---|---|
| | | |* 华北2（北京）<br><br>* 华东2（上海） |
|工具 |* 工具新增支持配置实例规格功能。<br><br>* 预置工具Skill Sandbox新增模型配置能力，支持为沙箱内智能体指定模型进行技能创建与选择。 |* [实例规格](https://www.volcengine.com/docs/86681/1847934)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_08144b943dc8f5eb8caac21703ec24ef.png)<br><br>* [智能体模型](https://www.volcengine.com/docs/86681/1847934)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_11419bd97b0d43b2a110943cf1ea7bb9.png) ||
|网关 |MCP 服务新增 OAuth 2.0 3‑Legged Authorization 能力。当服务入站身份认证为OAuth JWT类型时，支持配置用户委托（USER_FEDERATION）类型的出站凭据。 |[创建MCP服务](https://www.volcengine.com/docs/86681/1844857)<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a7139859054fcb8a54bde7049078e2d2.png) ||

## 2026年02月11日

|功能模块 |功能描述 |**控制台界面及文档链接** |发布地域 |
|---|---|---|---|
|应用广场 |* 电商营销视频生成场景模板支持一键部署能力。<br><br>* 一键部署功能可查看最新部署的智能体运行时。 |* [查看部署的智能体运行时](https://www.volcengine.com/docs/86681/2120712)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b51a8b65b78c2ccb96284d2e33bb8dbd.png) |* 华北2（北京）<br><br>* 华东2（上海） |
|智能体运行时 |* 上线灰度发布能力，支持自定义线上版本和即将发布的灰度版本的流量占比，保障发布过程稳定可控，降低变更风险。<br><br>* 上线发布管理与版本管理能力，新增支持版本回滚操作，实现变更可追溯、风险可快速收敛，有效提升系统发布稳定性与运维效率。<br><br>* 支持启用安全围栏服务。<br><br>* 支持关联会话资源。 |* [全量发布&灰度发布](https://www.volcengine.com/docs/86681/2173218)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_988a5acbe8917dff237dc9b6287edf8f.png)<br><br>* [发布记录](https://www.volcengine.com/docs/86681/2179034)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7df1e23d0d324f9c856a57b9c61934b5.png)<br><br>* [回退](https://www.volcengine.com/docs/86681/2173218#48kTRbF2)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_50e9650df7e4217adc9564a6c825fde4.png)<br><br>* [启用安全围栏服务](https://www.volcengine.com/docs/86681/1844831)、[关联会话资源](https://www.volcengine.com/docs/86681/1844831)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_62a00ac21ba12215457a87a013973648.png) ||
|工具 |* 沙箱工具及实例支持TOS挂载。<br><br>* 支持webshell连接。 |* [实例TOS挂载](https://www.volcengine.com/docs/86681/1860266)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f00bc476175b02c9b4d75281132ba34d.png)<br><br>* [webshell](https://www.volcengine.com/docs/86681/1860266)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d681027fc650bb5a20d63197b696dd07.png) ||
|安全围栏 |实现Guardrail服务\-大模型防火墙在AgentKit智能体运行时中0\-1集成，支持4个防护策略并默认开启（算力消耗攻击防护、提示词攻击防护、模型滥用防护和敏感数据防护），为Agent输入输出全链路提供安全保障，确保交互内容的安全性、可用性与可信度。 |* [创建智能体时启用安全围栏服务](https://www.volcengine.com/docs/86681/2178713)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e26d7bcc5033cbdb1769e232083a4b90.png)<br><br>* [已创建智能体启用安全围栏服务](https://www.volcengine.com/docs/86681/2178713)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3ba7e52394d0474476cc04c19ceecc9a.png)<br><br>* [安全概览](https://www.volcengine.com/docs/86681/2222232)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0f9699bd3ae6908a421c7ff8a15d6c6f.png)<br><br>* [攻击日志](https://www.volcengine.com/docs/86681/2178843)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_88a05d45464b0bb9712a6d2d7cb85edc.png) ||
|会话管理 |上线会话管理（短期记忆）能力。支持**RDS PostgreSQL**、**RDS MySQL**存储资源。 <br><br>使用场景：<br><br><br>* RDS PostgreSQL：适用系统压力大、存储数据比较多的场景使用。<br><br>* RDS MySQL：适用于熟悉MySQL，希望继续延续原习惯。<br><br><br>> **说明**<br><br><br>> 创建会话资源仅华北2（北京）地域支持。<br> |* [导入会话资源](https://www.volcengine.com/docs/86681/2221520)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f232bda1d41a7335a54ccb0d52ee4f2c.png)<br><br>* [创建智能体时关联会话资源](https://www.volcengine.com/docs/86681/1844831)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e070c21f9343a1d1cd54371ce1088804.png)<br><br>* [已创建智能体关联会话资源](https://www.volcengine.com/docs/86681/1844839)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_da24cb85d571b1186e83b91588318667.png) ||
|Skill |提供预置Skills，创建Skill时支持从预置Skill一键克隆。 |预置Skill![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_96264ff1838b9c7351684e063d3fe183.png) ||
|网关 |* MCP服务支持关联IAM角色。<br><br>* MCP服务支持自主配置公网出口。<br><br>* 支持按照MCP工具维度创建MCP工具集。<br><br>* MCP工具集支持标签检索，支持切换调用模式（全量返回、语义检索、标签检索）。 |* [MCP服务支持关联IAM角色](https://www.volcengine.com/docs/86681/1844857)![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_bd002d2721aee21f6331a22e915ae194.png)<br><br>* [MCP服务支持自主配置公网出口     ](https://www.volcengine.com/docs/86681/1844857)![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9cc3f7e7a9cf9ebb78439c910c6e7c32.png)<br><br>* [支持按照MCP工具维度创建MCP工具集 ](https://www.volcengine.com/docs/86681/1844858)    ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f78697f10e74882acda8702f2012fc04.png)<br><br>* [MCP工具集支持标签检索](https://www.volcengine.com/docs/86681/1844858)    ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d119992d6debe0032fbb731c52ca89f8.png) ||
|评测 |* Runtime生命周期信息投递接入、支持Cozeloop消费。<br><br>* Cozeloop评测功能一体化交互接入AgentKit，包括评测集、评估器、实验能力。 |* [评测集](https://www.volcengine.com/docs/86681/2220423)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b1aafc8a2d2cb0e136d4c39619862eb6.png)<br><br>* [评估器](https://www.volcengine.com/docs/86681/2220445)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f8eddb3afd51993893948dab870df5d6.png)<br><br>* [实验](https://www.volcengine.com/docs/86681/2221484)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1e16f2c967eb7054f8910fcac59b9db5.png) ||

## 2026年01月29日

|功能模块 |功能描述 |**控制台界面及文档链接** |发布地域 |
|---|---|---|---|
|智能体运行时 |私有网络访问模式下，支持开启共享公网端口。开启后，运行时将使用平台提供的公网出口访问公网。未开启，将默认使用您私有网络中已配置的公网出口访问公网。 |共享公网端口：[通过控制台创建运行时](https://www.volcengine.com/docs/86681/1844831)<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_04521bb1af9c1765763c6b8e94b65c1e.png) |* 华北2（北京）<br><br>* 华东2（上海） |
|Skills 中心 |* 优化Skill导入与不可用状态提示，明确文件格式要求并帮助用户解决部分格式问题。<br><br>* TOS导入Skill时可以使用同地域Bucket的私网 URL。 |* Skill不可用状态提示![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_204d92950d73539bd0a3d206c8207635.png)<br><br>* 明确文件格式：[Skill](https://www.volcengine.com/docs/86681/2137204)![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_07ce2b5d81efe4a01422c7f168b86c2e.png) ||
|工具 |* 支持TOS挂载能力，挂载后，工具实例对应目录的数据将存储至TOS服务。<br><br>   * 可同时配置两个相同的TOS Bucket及Bucket子目录，但不支持指定相同的本地目录。<br><br>   * 支持添加和删除TOS。<br><br>* 私有网络访问模式下，支持开启共享公网端口。开启后，工具将使用平台提供的公网出口访问公网。未开启，将默认使用您私有网络中已配置的公网出口访问公网。 |共享公网端口、TOS挂载：[创建工具](https://www.volcengine.com/docs/86681/1847934)<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_04521bb1af9c1765763c6b8e94b65c1e.png) ||
|记忆库 |记忆库多后端导入优化。 |\-\- ||
|观测 |支持智能体运行时监控。针对智能体运行时提供可视化监控数据，支持查看请求次数、平均延迟、CPU使用率等关键指标。 |智能体运行时监控：[查看智能体运行时监控数据](https://www.volcengine.com/docs/86681/2164880)<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a332db69e31004a9363520aed59e9981.png) ||
||支持工具监控。针对沙箱工具提供详细数据监控，支持查看工具调用数、平均延迟、CPU使用率等关键指标。 |工具监控：[查看工具监控数据](https://www.volcengine.com/docs/86681/2165251)<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8fb6ecae94977d3803193dd6e3a3cf29.png) ||
||直接部署在AgentKit平台的MCP服务新增CPU、内存等相关监控指标。 |MCP服务监控：[查看MCP服务监控数据](https://www.volcengine.com/docs/86681/2117511)<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_897bd09208d179275d2eef17084b6206.png) ||

## 2026年01月21日

|功能模块 |功能描述 |**控制台界面及文档链接** |发布地域 |
|---|---|---|---|
|智能体运行时 |运行时实例管理页新增用量统计，支持查看运行时累计资源用量。 |实例：[管理运行时实例](https://www.volcengine.com/docs/86681/2101010)![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2c8d586d42bbe25d5963416c8ee784f8.png) |* 华北2（北京）<br><br>* 华东2（上海） |
|网关 |* 通过API Key进行入站认证的MCP服务与MCP工具集，详情页面新增VeADK集成代码展示。<br><br>* 通过OAuth进行入站认证的MCP服务，详情内调用示例新增获取Access Token代码示例。<br><br>* MCP工具集支持在线调试功能。 |* 展示集成代码<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_cd70fcaf01cf0bd00da8338fbe2f2755.png)<br><br>* [Access Token 代码示例](https://www.volcengine.com/docs/86681/1844858)![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6851987b2aa93cc6733603907ebee8fa.png)<br><br>* [MCP工具集在线调试](https://www.volcengine.com/docs/86681/1844858)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b4712ca2338d77e5c8ea6a72e713a7d6.png) |* 华北2（北京）<br><br>* 华东2（上海） |
|Skill 中心 |Skills中心模块全面公测，支持标签能力。 |[Skills 中心支持标签](https://www.volcengine.com/docs/86681/2137204)![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_20d4e07b9b9b485626677f97c517f800.png) |* 华北2（北京）<br><br>* 华东2（上海） |

## 2026年01月16日

|功能模块 |功能描述 |**控制台界面及文档链接** |发布地域 |
|---|---|---|---|
|应用广场 |* 支持MCPToolSet编排。<br><br>* 支持案例搜索功能，可按关键字快速定位案例；搜索结果默认仅展示最新版本模板。<br><br>* 入门模板支持模板详情展示，可快速了解应用核心功能、Agent能力、调用方法、效果展示等。<br><br>* 新增智能审核助手场景模板，该模板是一个自动化的事实核查助手，在内容创作与自媒体平台，核查AI生成文案的可验证主张，修正不实信息。 |* MCPToolSet<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7f05aba0b372d993c450473c0bb01a55.png)<br><br>* 案例搜索<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_115f34a328669af22eb6d99733c4518a.png)<br><br>* 模板详情：使用应用模板<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d7e9613acbd1962c478ff6af2918870d.png)<br><br><br> |* 华北2（北京）<br><br>* 华东2（上海） |
|智能体运行时 |* 运行时实例名称格式优化，对用户保持实例名称格式一致。<br><br>* 限制运行时实例创建的最小规格为1vCPU2GiB。 |运行时实例规格：[通过控制台创建运行时](https://www.volcengine.com/docs/86681/1844831)<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_418761f2ca6b103b40cf1812d2919b4d.png) ||
|网关 |* MCP服务出站凭据能力更新：<br><br>   * 新增OAuth Client类型：支持选择Identity托管的OAuth M2M凭据，适用于需要通过OAuth 2.0流程进行认证的下游服务。<br><br>   * API Key凭据能力更新：支持选择Identity托管凭据，Identity会将托管凭据以非明文形式安全地存放在火山引擎的密钥管理服务（KMS）内。<br><br>* MCP服务的后端服务类型新增容器服务、云服务器。<br><br>   * 开启私网访问的MCP服务可选择同VPC内的容器服务和云服务器<br><br>* Skills中心首次邀测发布：<br><br>   * 支持通过上传压缩包或提供TOS URL的方式注册Skills。<br><br>   * 支持通过“Skills空间”实例为Skills提供分组查询能力，智能体通过Skills空间发现与加载内部Skills，Skills可同时在多个Skills空间中被添加。<br><br>   * 支持 Skills通过上传新文件或在线方式的更新，更新后会自动生成新的Skill版本，更新后需手动发布最新版本至关联的所有Skills空间。<br><br>   * 与Skills Sandbox工具原生集成：<br><br>      * 支持根据用户任务自动在指定Skills空间中读取、选择Skills并加载到Sandbox中执行。<br><br>      * 支持用户在使用Skills Sandbox内Skill Creator生成自定义Skills时，通过简单的指令“将写好的Skill注册到Skill space”自动化完成Skill的注册。 |* MCP服务出站凭据能力更新<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8a2d2ecd046f4ac8617a5d783e4b1427.png)<br><br>* MCP服务的后端服务类型新增容器服务、云服务器<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b8e9f6f4e6ed43552c4a3f5ed051857a.png)<br><br>* Skills中心邀测发布<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_91befdb6b160f1364a1cf3fbd493a621.png)<br><br>* 注册Skill<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_997db2ef8df748f2ffd0f05ea72bcf85.png)<br><br>* Skills空间管理内部Skill<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_39dd862459f1a17669bdc0483dd65619.png)<br><br>* Skill版本管理<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f10329c3c8470aaaa7f4f35a4293104c.png) ||
|可观测 |* 支持ChatUI调试时，进行Trace详情的展示。<br><br>* Runtime新增细粒度的运行时监控。 |* Trace详情：[调试Agent应用](https://www.volcengine.com/docs/86681/2120712?lang=zh)<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c40bdfb2233ade4d775dc1c7bad9f6ba.png)<br><br>* 运行时监控<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_981a0c48b5b28b2f269ade8ff909d023.png) ||

## 2026年01月07日

|功能模块 |功能描述 |**控制台界面及文档链接** |发布地域 |
|---|---|---|---|
|应用广场 |1. 新增智能旅行助理场景模板和Agent Skills入门模板。<br><br>2. 入门模板支持一键部署能力，助力用户快速体验Agent功能，显著降低Agent开发的入门门槛。 |[应用概述](https://www.volcengine.com/docs/86681/1996368)<br><br><br>* 场景模板<br><br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_99be3ba402e7064bf485f2db64c562e4.png)<br><br><br>* 入门模板<br><br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_586639026e9821105ca6c96ed3f818e9.png) |* 华北2（北京）<br><br>* 华东2（上海） |
|工具 |新增VeADK内置工具列表与调用方式展示。 |[工具类型](https://www.volcengine.com/docs/86681/2157342)<br><br><br>* 更多工具列表<br><br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a26e298030ffd4d242f02d3d4c5139ad.png)<br><br><br>* 调用方式<br><br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_932ec4238c1a248884f29b1fa043b4c5.png) ||
|MCP |后端新建MCP服务时，服务启动失败，不可用状态下可控制台查看日志。 |[MCP服务](https://www.volcengine.com/docs/86681/1844857)<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3ef9c06e48d0243c66a0b10dcfd7fd7f.png) ||
|身份与权限 |* 用户身份管理：<br><br>   * **支持用户池维度的统计能力：** 新增用户池内 `*用户数量、客户端数量、外部身份提供商（IdP）数量*`的统计展示，便于开发者快速了解整体接入规模与使用情况。<br><br>   * **提升接口性能与稳定性：** 优化用户身份管理相关接口的处理能力，在高并发场景下提供更稳定的服务体验。<br><br>   * **新增手机号匿名注册与登录支持：** 支持用户通过手机号进行匿名注册与登录，降低首次接入门槛，提升注册转化率。<br><br>   * **支持静默登录的托管登录态：** 提供托管的登录态能力，减少用户重复登录操作，优化跨页面与跨应用的使用体验。<br><br>* Agent身份管理：**灵活配置访问凭证的有效期与使用范围：** 支持设置访问令牌的有效期及使用受众（Audience），帮助开发者更精细地控制工作负载访问权限。<br><br>* 权限管控：支持展示**权限空间与网关服务的绑定关系**，并在删除权限空间时进行使用校验，避免误删正在被网关服务使用的权限空间。 |* [身份管理](https://www.volcengine.com/docs/86848/1918745)<br><br>* [权限管控](https://www.volcengine.com/docs/86848/2123360)<br><br><br> <br><br> <br><br> ||
|地域 |AgentKit服务上线华东2（上海）地域。 |[开服地域](https://www.volcengine.com/docs/86681/1891719) |华东2（上海） |

## 2025年12月31日

|功能模块 |功能描述 |**控制台界面及文档链接** |发布地域 |
|---|---|---|---|
|应用广场 |新增股票智能分析助手、智能运维助手、内容安全审核助手场景模板。 |[应用概述](https://www.volcengine.com/docs/86681/1996368)<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dadf639e5bd3c0c7e27eaa803ca10880.png) |华北2（北京） |

## 2025年12月15日

|功能模块 |功能描述 |**控制台界面及文档链接** |发布地域 |
|---|---|---|---|
|监控 |提供记忆库、MCP服务基础监控能力。 |[基础监控](https://www.volcengine.com/docs/86681/2121855) |华北2（北京） |
|智能体运行时 |新增支持创建智能体运行时配置最小实例数、最大实例数、实例规格、单实例请求并发数。 |[创建运行时](https://www.volcengine.com/docs/86681/1844831) ||
|工具 |新增支持创建Skills Sandbox预置工具和自定义工具。 |[工具类型](https://www.volcengine.com/docs/86681/2157342) ||
|日志 |提供智能体运行时、工具、MCP服务的日志管理能力。 |[开启日志](https://www.volcengine.com/docs/86681/2118195) ||
|应用广场 |* 场景模板：新增智能问数助手、门店巡检助手、电商视频营销助手应用供用户体验。<br><br>* 新增10+Agent入门模板，提供可直接复用、灵活定制的Agent开发入门教程，降低Agent开发的入门难度。 |[应用概述](https://www.volcengine.com/docs/86681/1996368) ||

## 2025年12月01日

|功能模块 |功能描述 |**控制台界面及文档链接** |发布地域 |
|---|---|---|---|
|智能体运行时 |新增支持创建智能体运行时配置私网访问、OAuth JWT入站身份认证、标签、项目、进行模型选择、关联组件（工具、知识库、记忆库、MCP工具集）。 |[创建运行时](https://www.volcengine.com/docs/86681/1844831) |华北2（北京） |
|工具 |新增支持创建工具时配置IAM角色、入站身份认证、私网访问、标签和项目，新增浏览器工具示例。 |[创建工具](https://www.volcengine.com/docs/86681/1847934) ||
|记忆库 |新增支持创建记忆库时配置私网访问、标签、项目，新增记忆检索。 |[创建记忆库](https://www.volcengine.com/docs/86681/1844843) ||
|MCP服务 |新增支持创建MCP服务时配置私网访问、标签、项目。 |[MCP服务](https://www.volcengine.com/docs/86681/1844857) ||
|MCP工具集 |新增支持创建MCP工具集时配置私网访问、标签、项目。 |[MCP工具集](https://www.volcengine.com/docs/86681/1844858) ||
|应用广场 |新增应用广场，提供从Agent快速入门、AgentKit/VeADK SDK教程到覆盖各行业（金融、零售、汽车、游戏、泛互等）场景应用的最佳实践模版。平台内每个应用模版源代码均开源、支持自定义开发，助力企业从学习agent开发、到探索agent在业务真实场景应用，加速企业数字化、智能化升级。 |[应用概述](https://www.volcengine.com/docs/86681/1996368) ||
|评测 |新增评测，提供从离线评测、在线评测等评测的全生命周期管理能力。  |[评测](https://www.volcengine.com/docs/86681/1873446) ||

## 2025年10月30日

|功能模块 |功能描述 |发布地域 |阶段 |
|---|---|---|---|
|AgentKit |AgentKit首次发布上线。 |华北2（北京） |邀测 |
