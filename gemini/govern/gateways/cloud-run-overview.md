---
title: "Agent Gateway for Cloud Run 概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/cloud-run-overview?hl=zh-cn
---

> **Cloud Run 上的 Agent Gateway 有限预览版**
>
>
>
>
> 此功能受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。正式发布前功能“按原样”提供，可能只能获得有限的支持。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。
>
>
>
>
> 此功能处于有限预览版阶段，仅适用于许可清单中的项目。如需申请抢先体验，请[在此处注册预览版](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform?hl=zh-cn)。

Agent Gateway 将 Gemini Enterprise Agent Platform 治理功能扩展到您在 Cloud Run 上构建和部署的 AI 智能体。通过将 Cloud Run 服务的出站请求路由到由[安全 Web 代理](https://docs.cloud.google.com/secure-web-proxy/docs/overview?hl=zh-cn)支持的 Agent Gateway，您可以强制执行统一的访问权限政策，检查提示和工具载荷的内容安全性，并捕获日志和跟踪记录，而无需更改智能体应用代码。

如需查看完整的分步设置说明，请参阅 Cloud Run 文档中的[使用 Agent Gateway 管理智能体](https://docs.cloud.google.com/run/docs/securing/agent-gateway-cloud-run?hl=zh-cn)。

## 优势

将 Agent Gateway 与 Cloud Run 搭配使用可为智能体工作负载提供以下功能：

- 根据每项服务的加密[智能体身份](../agent-identity-overview.md)，对 Model Context Protocol (MCP) 服务器、工具和外部端点的外拨调用强制执行最小权限访问规则。
- 通过 [Service Extensions](https://docs.cloud.google.com/service-extensions/docs/overview?hl=zh-cn) 扩展程序绑定附加 [Model Armor](https://docs.cloud.google.com/model-armor/overview?hl=zh-cn) 模板，以扫描提示词和回答，防范提示词注入、越狱和敏感数据泄露。
- 使用 Cloud Run [Ambient 网络](https://docs.cloud.google.com/run/docs/configuring/ambient-networking?hl=zh-cn)和[直接 VPC 出站流量](https://docs.cloud.google.com/run/docs/configuring/vpc-direct-vpc?hl=zh-cn)路由出站容器流量，而无需在智能体框架中构建自定义代理逻辑。
- 将网关托管在与 Cloud Run 服务相同的 Google Cloud 项目中，或使用共享 VPC 在多个服务项目之间共享中央网关。
- 在 Cloud Logging 和 Cloud Trace 中监控违规认定、MCP 工具调用和请求延迟时间。

## 关键组件

Cloud Run 的 Agent Gateway 部署结合了以下组件：

- **[Cloud Run Ambient 网络](https://docs.cloud.google.com/run/docs/configuring/ambient-networking?hl=zh-cn)**：在代理容器旁边运行 Google 管理的 Envoy 边车，以拦截出站连接并通过 mTLS 转发这些连接。
- **[Secure Web Proxy](https://docs.cloud.google.com/secure-web-proxy/docs/deploy-swp-as-agent-gateway?hl=zh-cn)**：在 Virtual Private Cloud (VPC) 网络中作为出站流量政策执行点运行，执行 TLS 检查并评估授权规则和扩展程序绑定。
- **[Agent Identity 和 Agent Registry](https://docs.cloud.google.com/run/docs/ai/agent-platform-features?hl=zh-cn)**：为您的 Cloud Run 智能体分配与工作负载绑定的 SPIFFE 身份，并在组织的中央清单中注册智能体、MCP 服务器和工具。
- **[Identity-Aware Proxy (IAP) 和 Identity and Access Management (IAM) Unified Access Policies](../policies/iam-overview-uap.md)**：评估特定 Cloud Run 代理身份是否有权调用目标 MCP 服务器、工具或端点。
- **[扩展绑定](extension-bindings-overview.md)**：将 IAP 和 Model Armor 绑定到 Agent Gateway 资源，以评估出站请求和回答。

## 工作原理

当您使用 `--ambient-networking`、`--vpc-egress=all`、`--functional-type=agent` 和 `--identity-type=agent-identity` 部署 Cloud Run 服务时，Cloud Run 会预配一个环境 Envoy 边车，并为该服务分配一个代理身份主账号。

您需要创建一个 Network Services API `EgressRouting` 政策，用于将 Cloud Run 服务的出站流量定向到与 Agent Gateway 资源关联的安全 Web 代理实例。Ambient Sidecar 通过 mTLS `CONNECT` 隧道，经由直接 VPC 出站流量发送出站连接，该隧道会将代理的身份信息传输到 Secure Web Proxy。

Secure Web Proxy 使用来自 Certificate Authority Service 或您的私有 PKI 的证书授权机构终止出站 TLS 会话，评估 MCP 方法和模型端点的 `ALLOW` 授权政策，并通过扩展程序绑定调用 IAP 和 Model Armor，然后将已批准的请求转发到其目的地。

## 支持的区域

您可以在以下区域的 Cloud Run 上使用 Agent Gateway：

- `europe-west1`
- `us-central1`

## 后续步骤

- 在[使用 Agent Gateway 治理智能体](https://docs.cloud.google.com/run/docs/securing/agent-gateway-cloud-run?hl=zh-cn)中，为单项目或共享 VPC 部署设置出站治理。
- 在[排查 Agent Gateway 问题](https://docs.cloud.google.com/run/docs/securing/troubleshoot-agent-gateway?hl=zh-cn)中诊断路由、xDS 权限、TLS 检查和政策错误。
- 在[为 Cloud Run 配置 Agent Platform 功能](https://docs.cloud.google.com/run/docs/ai/agent-platform-features?hl=zh-cn)中了解 Agent Identity 和自动注册。
- 在[将 Secure Web Proxy 部署为 Agent Gateway](https://docs.cloud.google.com/secure-web-proxy/docs/deploy-swp-as-agent-gateway?hl=zh-cn) 中配置底层代理资源。
- 在[监控 Agent Gateway 流量](monitor-agent-gateway.md)中查看各运行时的遥测数据。
