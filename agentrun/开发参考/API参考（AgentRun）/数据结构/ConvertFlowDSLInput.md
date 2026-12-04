# ConvertFlowDSLInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-convertflowdslinput
- 更新时间：2026-10-14 14:59:09

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 工作流 DSL 转换所需的输入参数，支持多种 DSL 格式（如 Dify、n8n 等），包含 DSL 来源和转换选项 |  |
| dslSource | object | 工作流 DSL 的来源配置，支持 inline 和 base64 两种格式 |  |
| provider | string | 源 DSL 的提供商类型，如：dify、n8n、zapier 等 | dify |
| content | string | DSL 内容，可以是原始 JSON 字符串，或根据 encoding 字段指定的编码格式 | {"app":{"name":"My Flow"}} |
| encoding | string | DSL 内容的编码方式。不填表示内容为原始字符串；base64 表示内容经过 Base64 编码；base64+gzip 表示内容经过 gzip 压缩后再 Base64 编码 | base64 |
| options | object | DSL 转换的可选配置参数 |  |
| compatibilityCheck | boolean | 是否执行兼容性检查，默认为 true | true |
| credentialName | string | 调用方指定的 AgentRun 凭证资源名称。转换后会替换模型相关节点访问凭证 | model-service-credential |
| vpcEndpointName | string | 全局 VPC 端点名称，对所有节点统一生效。如果指定了 vpcEndpoints 映射，则映射中的节点优先使用映射值 | default-vpc-endpoint |
| vpcEndpoints | object | 按节点名称指定 VPC 端点，key 为节点名称(stateName)，value 为该节点使用的 VPC 端点名称。优先级高于 vpcEndpointName | {"LLM节点":"vpc-endpoint-1","Agent节点":"vpc-endpoint-2"} |
|  | string | 按节点名称指定 VPC 端点，key 为节点名称(stateName)，value 为该节点使用的 VPC 端点名称。优先级高于 vpcEndpointName | {"LLM节点":"vpc-endpoint-1","Agent节点":"vpc-endpoint-2"} |
| flowName | string | 自定义流程名称 | my-flow |
