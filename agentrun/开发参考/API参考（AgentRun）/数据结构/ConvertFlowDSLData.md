# ConvertFlowDSLData

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-convertflowdsldata
- 更新时间：2026-10-14 14:43:40

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 工作流 DSL 转换的业务数据，包含转换后的 Flow 配置、兼容性分析和插件信息 |  |
| flow | object | 转换后的 AgentRun Flow 配置信息 |  |
| flowName | string | 转换后的工作流名称 | demo-flow |
| description | string | 工作流的描述信息 | Converted from external workflow |
| definition | string | 工作流的 FnF State Machine 定义（YAML 格式） | Type: StateMachine Name: agent-flow-pSioD SpecVersion: v1 States: - Name: 开始 Type: Pass GlobalConstructor: sys.query.$: '$Input["sys.query"]' sys.conversation\_id.$: '$Input["sys.conversation\_id"]' sys.user\_id.$: '$Input["sys.user\_id"]' Annotations: id: '1776240594140' title: 开始 OutputConstructor: sys.query.$: '$Input["sys.query"]' sys.conversation\_id.$: '$Input["sys.conversation\_id"]' sys.user\_id.$: '$Input["sys.user\_id"]' Next: 结束 - Type: Succeed Name: 结束 Annotations: id: 1776240594140-end title: 结束 End: true StartAt: 开始 |
| environmentConfiguration | EnvironmentConfiguration | 工作流的环境变量配置 |  |
| conversionPlan | object | DSL 兼容性分析和转换计划 |  |
| summary | object | 节点兼容性统计摘要 |  |
| totalNodes | integer | Dify DSL 中的总节点数 | 10 |
| compatibleNodes | integer | 完全兼容的节点数 | 7 |
| nodesNeedConfig | integer | 需要手动配置的节点数 | 2 |
| nodesNeedConversion | integer | 需要特殊转换处理的节点数 | 0 |
| unsupportedNodes | integer | 不支持的节点数 | 1 |
| issues | array | 节点兼容性问题详情 |  |
|  | object |  |  |
| nodeId | string | Dify DSL 中的节点标识符 | 1760514991682 |
| nodeType | string | 节点类型 | tool |
| nodeTitle | string | 节点显示名称 | Google Search |
| level | string | 问题严重程度：info, warning, error | warning |
| issueType | string | 问题类型：needs\_config, needs\_conversion, unsupported | needs\_config |
| description | string | 问题描述 | Tool node requires Toolset installation |
| suggestion | string | 解决建议 | Install Toolset 'google' before using this flow |
| details | object | 问题详情（JSON 对象）。 |  |
|  | any | 描述信息 | { "convert\_to": "tool", "plugin\_id": "langgenius/google", "provider\_id": "langgenius/google/google", "tool\_name": "google\_search", "toolset\_name": "google" } |
| toolsetInstallations | array | 需要安装的 Toolset 配置列表 |  |
|  | object |  |  |
| name | string | Toolset 名称 | google |
| description | string | Toolset 描述 | Google Search Plugin |
| spec | object | 工具集配置 |  |
|  | any | 工具集配置 | { "schema": { "detail": "", "type": "DifyPlugin", "config": { "difyPluginInstallation": { "provider": "google", "source": { "marketplace": { "pluginId": "langgenius/google", "version": "0.0.9", "uniqueIdentifier": "langgenius/google:0.0.9@d360bbc433f39be1b11909cb9c32e6be4a17ea06af083f9e1c7613bb802bf517" } } } } } } |
| pluginErrors | array | 插件识别或转换过程中的错误信息 |  |
|  | object |  |  |
| nodeId | string | 节点 ID。 | 1760514996015 |
| providerName | string | 插件提供商名称 | langgenius |
| toolName | string | 工具名称 | google\_search |
| reason | string | 错误原因描述 | Plugin not found in marketplace |
