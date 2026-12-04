---
title: "Agent Gateway 中的监管支持"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-gateway-regulatory-compliance?hl=zh-cn
---

本文档介绍了 Agent Gateway 中与受支持控制包的控制措施相符的功能、配置和 API。本文档假定您使用的是 [Assured Workloads](https://docs.cloud.google.com/assured-workloads/docs/overview?hl=zh-cn)。

显示全部
ITAR 的数据边界

|  |  |  |
| --- | --- | --- |
| ## ITAR 的数据边界 ### 支持的服务 下表列出了符合 ITAR 数据边界要求的 Agent Gateway API 和版本。 \| 服务 \| 版本 \| 状态 \| \| --- \| --- \| --- \| \| networkservices.googleapis.com \| v1 \| 支持 \| ### 支持合规性的区域 Agent Gateway 适用于以下 Google Cloud 区域中 ITAR 的数据边界： - us-central1 - us-central2 - us-east1 - us-east4 - us-east5 - us-south1 - us-west1 - us-west2 - us-west3 - us-west4 ### 不适用于敏感数据的字段 下表列出了不适合存储敏感信息的字段类别和特定字段。为确保合规，请避免在这些字段中放置受保护的数据。如需查看完整列表，请与您的 Google Cloud 代表联系。 \| 类别 \| 字段 \| \| --- \| --- \| \| 过滤和分页 \| - `filter` - `pageToken` \| \| 网关网络配置 \| - `agentGateway.agentConnectivityTemplate` - `agentGateway.networkConfig.dnsPeeringConfig.domains` - `agentGateway.networkConfig.dnsPeeringConfig.targetNetwork` - `agentGateway.networkConfig.dnsPeeringConfig.targetProject` - `agentGateway.networkConfig.egress.networkAttachment` \| \| 网关代理和注册表参考 \| - `agentGateway.registries` - `agentGateway.selfManaged.resourceUri` - `agentGateway.selfManaged.resourceUris` \| \| 资源说明和元数据 \| - `agentConnectivityTemplate.description` - `agentConnectivityTemplate.etag` - `agentGateway.description` - `agentGateway.etag` - `etag` - `updateMask.paths` \| \| 资源识别 \| - `agentConnectivityTemplate.name` - `agentConnectivityTemplateId` - `agentGateway.name` - `agentGatewayId` - `name` - `parent` \| \| 资源标签 \| - `agentConnectivityTemplate.labels.key` - `agentConnectivityTemplate.labels.value` - `agentGateway.labels.key` - `agentGateway.labels.value` \| \| 模板网络配置 \| - `agentConnectivityTemplate.egressNetworkConfig.dnsPeeringConfig.domain` - `agentConnectivityTemplate.egressNetworkConfig.dnsPeeringConfig.domains` - `agentConnectivityTemplate.egressNetworkConfig.dnsPeeringConfig.targetNetwork` - `agentConnectivityTemplate.egressNetworkConfig.networkAttachment` - `agentConnectivityTemplate.egressNetworkConfig.tlsConfig.trustConfig` - `agentConnectivityTemplate.egressNetworkConfig.trustConfig` \| |  |  |
| 服务 | 版本 | 状态 |
| networkservices.googleapis.com | v1 | 支持 |
| 类别 | 字段 |  |
| 过滤和分页 | - `filter` - `pageToken` |  |
| 网关网络配置 | - `agentGateway.agentConnectivityTemplate` - `agentGateway.networkConfig.dnsPeeringConfig.domains` - `agentGateway.networkConfig.dnsPeeringConfig.targetNetwork` - `agentGateway.networkConfig.dnsPeeringConfig.targetProject` - `agentGateway.networkConfig.egress.networkAttachment` |  |
| 网关代理和注册表参考 | - `agentGateway.registries` - `agentGateway.selfManaged.resourceUri` - `agentGateway.selfManaged.resourceUris` |  |
| 资源说明和元数据 | - `agentConnectivityTemplate.description` - `agentConnectivityTemplate.etag` - `agentGateway.description` - `agentGateway.etag` - `etag` - `updateMask.paths` |  |
| 资源识别 | - `agentConnectivityTemplate.name` - `agentConnectivityTemplateId` - `agentGateway.name` - `agentGatewayId` - `name` - `parent` |  |
| 资源标签 | - `agentConnectivityTemplate.labels.key` - `agentConnectivityTemplate.labels.value` - `agentGateway.labels.key` - `agentGateway.labels.value` |  |
| 模板网络配置 | - `agentConnectivityTemplate.egressNetworkConfig.dnsPeeringConfig.domain` - `agentConnectivityTemplate.egressNetworkConfig.dnsPeeringConfig.domains` - `agentConnectivityTemplate.egressNetworkConfig.dnsPeeringConfig.targetNetwork` - `agentConnectivityTemplate.egressNetworkConfig.networkAttachment` - `agentConnectivityTemplate.egressNetworkConfig.tlsConfig.trustConfig` - `agentConnectivityTemplate.egressNetworkConfig.trustConfig` |  |

## 后续步骤

- 详细了解[Google Cloud中的合规性](https://cloud.google.com/compliance?hl=zh-cn)。
