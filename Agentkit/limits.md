本文为您介绍使用 AgentKit 产品过程中的一些约束与限制。

## 智能体运行时

|限制项 |限制说明 |是否支持调整 |
|---|---|---|
|单个账号在单个地域可创建的智能体运行时数量 |100 |是，如需提升配额，请前往 [配额中心](https://console.volcengine.com/quota/productList/ParameterList?ProviderCode=agentkit) 申请。 |
|单个智能体运行时可创建的实例数量（即最大实例数的上限） |100 |是，如需提升配额，请前往 [配额中心](https://console.volcengine.com/quota/productList/ParameterList?ProviderCode=agentkit) 申请。 |
|支持导入的最大镜像文件大小 |10 G |否 |
|同步请求执行超时 |30 分钟 |否 |
|Max payload size |16 MB |否 |

## 沙箱模板

|限制项 |限制说明 |是否支持调整 |
|---|---|---|
|单个账号在单个地域可创建的沙箱模板数量 |100 |是，如需提升配额，请前往 [配额中心](https://console.volcengine.com/quota/productList/ParameterList?ProviderCode=agentkit) 申请。 |
|单个账号在单个地域可创建的沙箱实例数量 |100 |是，如需提升配额，请前往 [配额中心](https://console.volcengine.com/quota/ProductList/inParameterList?ProviderCode=ecs) 申请。 |
|单个沙箱实例的最大生命周期时长 |24 小时 |否 |

## 网关

|限制项 |限制说明 |是否支持调整 |
|---|---|---|
|**专属网关实例** |||
|单个账号在单个地域下可创建专属网关实例的总数量 |3 |否 |
|单个账号在单个地域下可创建 **MCP 类型**专属网关实例的数量 |1 |否 |
|单个账号在单个地域下可创建**模型服务类型**实例的数量 |1 |否 |
|单个账号在单个地域下可创建**智能体运行时类型**实例的数量 |1 |否 |
|**MCP** |||
|单个账号在单个地域可创建的 MCP 服务 |10 |是，如需提升配额，请前往 [配额中心](https://console.volcengine.com/quota/productList/ParameterList?ProviderCode=agentkit) 申请。 |
|单个 MCP 服务/工具集可配置的 API Key 入站身份认证数量 |5 |否 |
|单个 MCP 服务/ 工具集 OAuth JWT 可绑定的客户端数量 |5 |否 |
|**模型服务** |||
|单个账号在单个地域下可创建模型服务的数量 |1 |是，如需提升配额，请前往 [配额中心](https://console.volcengine.com/quota/productList/ParameterList?ProviderCode=agentkit) 申请。 |
|单个模型网关下允许创建的模型供应商数量 |10 |是，如需提升配额，请前往 [配额中心](https://console.volcengine.com/quota/productList/ParameterList?ProviderCode=agentkit) 申请。 |
|单个模型供应商下允许配置的 API Key 的数量 |10 |是，如需提升配额，请前往 [配额中心](https://console.volcengine.com/quota/productList/ParameterList?ProviderCode=agentkit) 申请。 |

## 技能

|限制项 |限制说明 |是否支持调整 |
|---|---|---|
|单账号下每个地域可创建技能的数量 |200 |是，如需提升配额，请前往 [配额中心](https://console.volcengine.com/quota/productList/ParameterList?ProviderCode=agentkit) 申请。 |
|单账号下每个地域可创建技能空间的数量 |200 |是，如需提升配额，请前往 [配额中心](https://console.volcengine.com/quota/ProductList/inParameterList?ProviderCode=ecs) 申请。 |
|单个技能空间内可注册技能的数量 |20 |是，如需提升配额，请前往 [配额中心](https://console.volcengine.com/quota/ProductList/inParameterList?ProviderCode=ecs) 申请。 |
