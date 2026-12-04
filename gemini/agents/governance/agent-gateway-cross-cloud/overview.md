---
title: "跨云 Agent Gateway 概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview?hl=zh-cn
---

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

> **申请访问权限：**
> Agent Gateway for 跨云 现已推出有限预览版。如需使用此功能，请填写[访问权限申请表单](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform?hl=zh-cn)。

Agent Gateway for cross-cloud 将 Gemini Enterprise Agent Platform 治理功能扩展到 Google Kubernetes Engine (GKE) 之外的任何符合 Cloud Native Computing Foundation (CNCF) 规范的 Kubernetes 集群。示例包括本地 Red Hat OpenShift 集群、裸机环境中的集群以及第三方云（例如 Amazon Elastic Kubernetes Service [Amazon EKS] 和 Azure Kubernetes Service [AKS]）中的集群。

跨云 Agent Gateway 采用解耦的三平面架构：

- **SaaS 管理平面**： Google Cloud托管的中央平面，用于 [Agent Registry](../../../govern/agent-registry.md)、[Model Armor](../../../govern/configure-model-armor.md)、[Identity-Aware Proxy (IAP)](https://docs.cloud.google.com/iap/docs/concepts-overview?hl=zh-cn)、[工作负载身份联合](https://docs.cloud.google.com/iam/docs/workload-identity-federation-with-kubernetes?hl=zh-cn) 和 [Google Cloud Observability](https://docs.cloud.google.com/stackdriver/docs?hl=zh-cn)。
- **跨云控制平面**：全球共同拥有的 xDS 控制平面和集群内控制器 (`agent-governance-cross-cloud-controller`)。该控制器会监视集群中的服务、工作负载和自定义资源，并将其与 Google Cloud 同步，以进行代理注册和网关配置。
- **卫星数据平面**：您在 Kubernetes 命名空间中管理的专用 Envoy 代理（用于跨云代理的 [Agent Gateway](../../../govern/gateways/agent-gateway-overview.md)）。每个代理都与一个 Agent Identity Runtime (AIR) 边车一起运行，该边车为代理代理 Workload Identity 和证书。

## 责任共担模型

Agent Gateway for cross-cloud 可与您现有的网络栈集成，而无需您替换当前的基础设施。这种方法既能提供灵活性，又能保持集中治理。

- **Google 的责任**：Google 负责管理 SaaS 管理平面和跨云控制平面路由配置。Google 还提供标准 Helm 图表，用于为跨云代理和卫星组件部署 Agent Gateway。
- **您的责任**：您负责 Google Cloud之外的集群和网络配置，包括以下任务：

  - 使用现有服务网格或网络栈将流量转发到 Agent Gateway，以实现跨云代理。
  - 注入 Kubernetes 服务账号 (KSA) 令牌以进行身份联合。
  - 确保从集群内控制平面和数据平面组件到 Google Cloud API 的出站网络连接。如需了解详情，请参阅[允许与 Google API 的出站连接](setup.md#allow-egress)。
  - 保护您的 Google Cloud 项目和已注册的集群资源免遭意外删除。

## 身份优先的零信任

Agent Gateway for cross-cloud 强制执行身份优先的零信任政策。您可以在 Google Cloud中集中定义 Model Armor 和 IAP 政策，集群中的代理会针对每个请求强制执行这些政策。

## 价格

在有限预览版期间，Agent Gateway for cross-cloud 免费提供。不过，您通过 Agent Gateway 为跨云配置的其他 Google Cloud 产品（例如 Model Armor、Cloud Logging 和 Cloud Trace）将按标准费率计费。如需了解详情，请参阅以下价格页面：

- [Model Armor 价格](https://cloud.google.com/security-command-center/pricing?hl=zh-cn#model-armor-pricing)
- [Cloud Logging 和 Cloud Trace 价格](https://cloud.google.com/stackdriver/pricing?hl=zh-cn)

## 已知问题

在有限预览版期间，Agent Gateway for 跨云 存在以下已知问题：

- **故障开放行为**：当代理无法访问 Google Cloud或绑定引用不存在的 Model Armor 模板时，扩展程序绑定上的 `failOpen: true` 设置不适用。如需了解详情，请参阅[配置 Model Armor](enforce-policies.md#configure-model-armor)。
- **网关就绪情况**：网关最多可在接受端口 `8443` 上的连接前两分钟报告其已就绪。如需了解详情，请参阅[创建网关](setup.md#create-gateway)。
- **代理注册表网址唯一性**：集群内服务网址在注册到同一项目的所有集群中必须是唯一的。如需了解详情，请参阅[为工作负载添加标签以进行自动注册](deploy-agents.md#annotate-workloads)。

## 后续步骤

- [为跨云设置 Agent Gateway](setup.md)
- [部署和注册跨云代理](deploy-agents.md)
- [强制执行跨云治理政策](enforce-policies.md)
- [配置跨云代理可观测性](observability.md)
