# LLMDeployConfig

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-llmdeployconfig
- 更新时间：2026-10-14 18:26:51

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 大模型部署配置。 |  |
| backendScene | string | 后端服务场景。 | SingleService |
| autoDeploy | boolean | 是否自动部署。 |  |
| gatewayType | string | 网关类型。 | AI |
| serviceConfigs | array | 后端服务配置列表。 |  |
|  | TargetServiceConfig | 后端服务配置。 |  |
| policyConfigs | array | 策略配置列表。 |  |
|  | PolicyConfig | 策略配置。 |  |
| customDomainIds | array | 自定义域名 ID 列表。 |  |
|  | string | 自定义域名 ID。 | domain-abc123 |
