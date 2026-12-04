本文介绍了 DeliveryAI 服务各模块功能的发布动态，欢迎体验。

## 2026年11月19日

|功能模块 |功能描述 |文档链接 |发布地域 |
|---|---|---|---|
|Skill |关联 Skill 时，您可为数字助理或流程节点选择并固定使用指定的 Skill 版本。后续该 Skill 发布新版本时，系统不会自动替换当前已选版本，以确保能力调用稳定一致；如需升级，请手动重新选择目标 Skill 版本。 |* [流程管理](https://docs.volcengine.com/docs/agentkit/process-management)<br><br>* [管理数字助理](https://docs.volcengine.com/docs/agentkit/management-agent-template) |华北2（北京） |
|开通服务 |在 AgentKit 管理端进入“DeliveryAI”页面后，您可单击“申请试用”按钮，提交白名单开通申请，快速发起 DeliveryAI 试用开通流程。 |* [开通服务](https://docs.volcengine.com/docs/agentkit/activate-service)<br><br>* [什么是 DeliveryAI](https://docs.volcengine.com/docs/agentkit/what-is-deliveryai?)<br><br>* [DeliveryAI 使用介绍](https://docs.volcengine.com/docs/agentkit/introduction-to-deliveryai) ||
|数字助理 |数字助理发布新版本后，已关联该数字助理的流程节点和自动化任务会提示可升级版本，您可按需完成升级，保证任务的执行配置一致。 |* [管理数字助理](https://docs.volcengine.com/docs/agentkit/management-agent-template)<br><br>* [流程管理](https://docs.volcengine.com/docs/agentkit/process-management)<br><br>* [配置自动化任务](https://docs.volcengine.com/docs/86681/2649564) ||
|自动化任务 |自动化任务新增“个人”归属，支持以个人维度创建并执行自动化任务，方便您沉淀个人常用自动化配置。 |* [配置自动化任务](https://docs.volcengine.com/docs/86681/2649564) ||

## 2026年11月16日

|功能模块 |功能描述 |文档链接 |发布地域 |
|---|---|---|---|
|企业集成 |支持接入禅道项目管理系统。企业管理员可将禅道实例集成至 DeliveryAI，同步指定需求，空间管理员可将禅道产品配置为需求来源，员工完成禅道个人授权后，可按个人权限使用 DeliveryAI 处理禅道需求。 |* [集成禅道](https://docs.volcengine.com/docs/agentkit/integration-zentao)<br><br>* [企业集成](https://docs.volcengine.com/docs/agentkit/enterprise-integration)<br><br>* [集成配置](https://docs.volcengine.com/docs/agentkit/integrated-configuration)<br><br>* [管理个人设置](https://docs.volcengine.com/docs/agentkit/manage-personal-settings) |华北2（北京） |

## 2026年11月10日

|功能模块 |功能描述 |文档链接 |发布地域 |
|---|---|---|---|
|个人设置 |个人设置中新增“令牌管理”能力，便于用户为 CLI、本地脚本和外部自动化创建独立访问凭证。 |[管理个人设置](https://docs.volcengine.com/docs/agentkit/manage-personal-settings) |华北2（北京） |
|下载与安装 |个人设置旁新增“下载桌面客户端”入口，并在个人设置内新增“下载与安装”页面，支持桌面端下载、CLI 的 AI 辅助安装和手动安装。 |[下载与安装](https://docs.volcengine.com/docs/agentkit/download-and-install) ||
|需求中心 |需求中心新增支持需求删除与归档能力，包括任意状态下的手动归档与删除，以及已归档需求的还原操作，帮助减少首页噪音并保留历史需求的可查找入口。 |[需求中心](https://docs.volcengine.com/docs/agentkit/demand-center) ||
|运行环境 |需求详情页与会话详情页支持进一步查看沙箱中的文件与终端，便于用户直接在 DeliveryAI 内检查运行环境产物和命令执行情况。 |* [需求中心](https://docs.volcengine.com/docs/agentkit/demand-center)<br><br>* [会话介绍](https://docs.volcengine.com/docs/agentkit/session-introduction) ||
|观测中心 |新增“观测中心”模块，提供“洞察”和“Trace 分析”能力，帮助空间管理员从空间整体和单次执行链路两个视角定位交付异常、分析执行过程。 |* [洞察](https://docs.volcengine.com/docs/agentkit/efficiency-analysis)<br><br>* [Trace 分析](https://docs.volcengine.com/docs/agentkit/trace-analysis) ||
|飞书机器人 |* 支持用户与 DeliveryAI 飞书机器人直接对话，除接收通知外，还可在飞书客户端中直接输入自然语言查询待办、需求状态等信息。<br><br>* 个人接入新增“群聊分身”配置，支持把智能助手邀请进群并为其设置空间、可调用的 Agent 模板、群提示词和使用范围，帮助您在群聊场景中更高效地协同处理任务。 |* [管理个人设置](https://docs.volcengine.com/docs/agentkit/manage-personal-settings)<br><br>* [处理 DeliveryAI 需求](https://docs.volcengine.com/docs/agentkit/handling-deliveryai-requirements) ||
|工作台 |工作台拆分为“待规划、进行中、审核中、阻塞中、已完成”五列状态看板，帮助用户按状态快速盘点未归档需求分布并进入详情继续处理。 |* [工作台介绍](https://docs.volcengine.com/docs/agentkit/workplace-introduction)<br><br>* [工作台介绍](https://docs.volcengine.com/docs/agentkit/workplace-introduction-1) ||
|流程管理 |节点门禁支持通过 `@` 引用“模板与规范”文档，执行门禁检查或评测时可自动带入对应规范内容，帮助团队将检查标准与空间内沉淀的规范直接关联。 |* [流程管理](https://docs.volcengine.com/docs/agentkit/process-management)<br><br>* [模板与规范](https://docs.volcengine.com/docs/agentkit/templates-and-specifications) ||

## 2026年10月23日

|功能模块 |功能描述 |文档链接 |发布地域 |
|---|---|---|---|
|数字助理 |Agent 模板升级为数字助理，支持创建和管理可执行任务的助理，并在流程执行中自动进行门禁检查，帮助您更稳定地完成多节点任务。 |* [管理数字助理](https://docs.volcengine.com/docs/agentkit/management-agent-template)<br><br>* [会话介绍](https://docs.volcengine.com/docs/agentkit/session-introduction) |华北2（北京） |
|skill 管理 |支持为上传的本地 Skill 自动生成功能描述，帮助管理员快速识别对应技能空间的用途。 |[管理 Skill](https://docs.volcengine.com/docs/86681/2625447) ||
|流程管理 |支持为流程节点单独配置 Skill 和 MCP，帮助您按节点任务需要扩展 Agent 能力。 |[流程管理](https://docs.volcengine.com/docs/agentkit/process-management) ||

## 2026年10月10日

|功能模块 |功能描述 |文档链接 |发布地域 |
|---|---|---|---|
|问题反馈 |用户端新增全局问题反馈入口，并支持对需求详情中的单条 Agent 输出点赞或点踩，方便用户反馈产品问题和内容体验。 |[提交问题反馈](https://docs.volcengine.com/docs/agentkit/submit-issue-feedback) |华北2（北京） |
|设计系统 |产品知识库新增设计系统模块，支持导入 OpenDesign 设计系统或通过 Agent 对话创建、编辑设计系统，帮助设计类任务复用统一的品牌、字体、组件和设计文件规范。 |[设计系统](https://docs.volcengine.com/docs/agentkit/design-system) ||
|需求中心 |需求详情页支持按需求和运行节点查看必要的资源监控信息，用户无需跳转外部监控页面即可快速了解节点资源使用情况。 |[需求中心](https://docs.volcengine.com/docs/agentkit/demand-center) ||
|飞书机器人 |飞书机器人新增“待我处理”、“新会话”和“使用帮助”入口，支持用户在飞书客户端快速查看待办、发起会话并获取操作指引。 |* [管理个人设置](https://docs.volcengine.com/docs/86681/2649477)<br><br>* [处理 DeliveryAI 需求](https://docs.volcengine.com/docs/86681/2649478) ||
|企业集成 |* 支持接入阿里云 Codeup 代码托管服务，可将 Codeup 仓库关联至 DeliveryAI，供 Agent 在对应仓库中执行代码相关任务。<br><br>* GitLab 集成新增“PKCE Enabled”开关，支持按 GitLab 版本选择是否在 OAuth 授权流程中启用 PKCE。 |* [集成 Codeup](https://docs.volcengine.com/docs/agentkit/integration-codeup)<br><br>* [集成 Gitlab](https://docs.volcengine.com/docs/agentkit/integration-with-gitlab)<br><br>* [企业集成](https://docs.volcengine.com/docs/agentkit/enterprise-integration) ||

## 2026年09月23日

|功能模块 |功能描述 |文档链接 |发布地域 |
|---|---|---|---|
|企业集成 |* 支持接入 Gitee 代码托管服务，可将 Gitee 仓库关联至 DeliveryAI，供 Agent 在对应仓库中执行代码相关任务。<br><br>* 支持接入 Vercel 应用托管服务，实现 Vercel 应用发布。 |* [企业集成](https://docs.volcengine.com/docs/agentkit/enterprise-integration)<br><br>* [集成 Gitee](https://docs.volcengine.com/docs/agentkit/integrate-gitee)<br><br>* [集成 Vercel](https://docs.volcengine.com/docs/agentkit/integrate-vercel) |华北2（北京） |
|需求中心 |在重置 Workflow 时支持关闭关联的未合入 MR，减少旧 MR 对后续代码查看和审核的干扰。 |[需求中心](https://docs.volcengine.com/docs/agentkit/demand-center) ||

## 2026年09月21日

|功能模块 |功能描述 |文档链接 |发布地域 |
|---|---|---|---|
|工作台 |工作台新增“DeliveryAI 助手”，并在 DeliveryAI 平台界面右下角新增助手悬浮入口，支持随时唤起对话框，快速发起需求创建、产品设计、代码评审、缺陷修复、单测巡检、空间管理等任务。 |[工作台介绍](https://docs.volcengine.com/docs/agentkit/workplace-introduction) |华北2（北京） |
|流程管理 |流程管理支持创建自定义流程，配置节点分工规则时支持引用节点名称、流程角色或空间成员，帮助团队灵活编排需求流转与节点分工。 |[流程管理](https://docs.volcengine.com/docs/agentkit/process-management) ||

## 2026年09月16日

|功能模块 |功能描述 |文档链接 |发布地域 |
|---|---|---|---|
|模型管理 |* 企业管理员添加模型供应商时，支持直接选择火山方舟模型广场中已创建的 API Key，无需重复录入，简化模型接入配置。<br><br>* 企业管理员添加或编辑模型时，支持配置可选的思考强度（如 low、high、max）及默认思考强度；员工在工作台对话时可按需切换思考强度。 |* [操作二：创建沙箱模板和添加模型](https://docs.volcengine.com/docs/86681/2624362)<br><br>* [管理模型](https://docs.volcengine.com/docs/86681/2624379) |华北2（北京） |
|企业集成 |支持接入 GitHub 代码仓库，可将 GitHub 仓库关联至 DeliveryAI，供 Agent 在对应仓库中执行代码相关任务。 |* [集成Github](https://docs.volcengine.com/docs/86681/2686910)<br><br>* [步骤二：空间管理员-创建并配置空间](https://docs.volcengine.com/docs/86681/2624371)<br><br>* [步骤三：空间成员-使用 DeliveryAI 流程](https://docs.volcengine.com/docs/86681/2624380)<br><br>* [企业集成](https://docs.volcengine.com/docs/86681/2636776)<br><br>* [创建空间](https://docs.volcengine.com/docs/86681/2624364)<br><br>* [管理个人设置](https://docs.volcengine.com/docs/86681/2649477) ||
|服务总览 |服务总览页面新增沙箱用量统计，支持查看沙箱资源的消耗情况，便于及时掌握资源用量。 |[服务总览](https://docs.volcengine.com/docs/86681/2644276) ||
|Agent 配置 |Skill 管理支持批量上传 Skill 包，可一次上传多个 Skill，减少逐个导入的重复操作。 |[管理 Skill](https://docs.volcengine.com/docs/86681/2625447) ||
|空间管理 |支持创建 Demo 空间，无需从零配置即可快速体验 DeliveryAI 的完整使用流程。 |[创建空间](https://docs.volcengine.com/docs/86681/2624364) ||
|评测中心 |新增“评估器 / 评测集 / 评测任务”，支持对 Agent 交付产出进行量化评估，辅助持续优化 Agent 模板、提示词与流程配置。 |[评测中心](https://docs.volcengine.com/docs/86681/2687938) ||
|Skill 使用 |支持识别项目内置 Skill，用户可在支持对话输入的场景（例如）中通过“/”命令直接调用项目特有能力，提升协作效率。 |[处理 DeliveryAI 需求](https://docs.volcengine.com/docs/86681/2649478) ||

## 2026年09月07日

|功能模块 |功能描述 |文档链接 |发布地域 |
|---|---|---|---|
|需求中心 |* **节点催办**：需求详情页新增“推送消息”入口，当需求停留在待人工处理节点时，空间管理员可一键通知当前节点负责人及时登录平台补充信息，避免需求长时间阻塞。<br><br>* **关联仓库管理**：需求详情页支持查看和编辑需求关联的代码仓库，并可在重置 Workflow 时调整仓库范围，确保需求在正确的仓库中执行。<br><br>* **需求用量与资源面板**：需求详情页新增信息面板，支持查看单条需求的“模型用量”、“资源”、“仓库”，方便核对 Token 消耗、运行资源与关联仓库情况。 |* [需求中心](https://docs.volcengine.com/docs/86681/2649561)<br><br>* [处理 DeliveryAI 需求](https://docs.volcengine.com/docs/86681/2649478) |华北2（北京） |
|自定义任务 |“仓库上下文扫描”任务新增自动触发时机，需求任务成功完成后，系统会在后台自动扫描关联仓库并更新产品上下文，让下一条需求直接基于最新的代码与仓库信息执行。 |* [产品上下文](https://docs.volcengine.com/docs/86681/2652233)<br><br>* [自定义任务](https://docs.volcengine.com/docs/86681/2649564) |华北2（北京） |
|Agent 配置 |Skill 管理、MCP 管理界面增加关键词搜索框。 |* [管理 Skill](https://docs.volcengine.com/docs/86681/2625447)<br><br>* [管理 MCP](https://docs.volcengine.com/docs/86681/2625448) |华北2（北京） |

## 2026年08月18日

|功能模块 |功能描述 |发布地域 |阶段 |
|---|---|---|---|
|DeliveryAI |DeliveryAI 首次发布上线。 |华北2（北京） |邀测 |
