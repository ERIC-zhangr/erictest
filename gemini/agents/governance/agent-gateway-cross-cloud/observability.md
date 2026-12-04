---
title: "配置跨云代理可观测性"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/observability?hl=zh-cn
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

本指南介绍了如何在 Gemini Enterprise Agent Platform 中为[跨云 Agent Gateway](overview.md) 配置可观测性和遥测。

默认情况下，跨云代理可观测性通过 OpenTelemetry (OTel) 收集器启用，该收集器会将访问日志和代理遥测数据发送到 Cloud Logging 和 Cloud Trace。收集器在 `geap-system` 命名空间中运行。它会接收大语言模型 (LLM)、Model Context Protocol (MCP) 和智能体到智能体 (A2A) 流量的第 8 层 (L8) 智能体信号，并将其与每个智能体的智能体身份一起导出。

## 查看 Agent Gateway 访问日志

对于通过网关的每个请求，Agent Gateway for cross-cloud 都会向 Cloud Logging 写入一条访问日志条目。这些条目使用 `networkservices.googleapis.com/AgentGateway` 资源类型。

如需读取访问日志，请运行以下命令：

```
gcloud logging read \
    'resource.type="networkservices.googleapis.com/AgentGateway"
    resource.labels.location="LOCATION"
    logName="projects/PROJECT_ID/logs/networkservices.googleapis.com%2Fagent_gateway_hybrid_access"' \
    --project=PROJECT_ID
```

替换以下内容：

- `LOCATION`：您[注册集群](setup.md#register-cluster)的区域。
- `PROJECT_ID`：您的 Google Cloud 项目 ID。

## 配置代理以发出跟踪记录

您可以将智能体配置为发出遵循 OpenTelemetry [生成式 AI 智能体 span 的语义惯例](https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-agent-spans/)的跟踪 span。OTel 收集器会将这些 span 转发到 Cloud Trace。

如需将 span 发送到收集器，请将代理的 OTel 导出器配置为使用以下 OTLP 端点之一。收集器通过 gRPC 和 HTTP 接受 OTLP：

- **gRPC**：`http://gboc.geap-system.svc.cluster.local:4317`
- **HTTP**：`http://gboc.geap-system.svc.cluster.local:4318`

许多 OTel SDK 都会读取 `OTEL_EXPORTER_OTLP_ENDPOINT` 和 `OTEL_EXPORTER_OTLP_PROTOCOL` 环境变量。例如，如需通过 gRPC 导出，请运行以下命令：

```
env:
- name: OTEL_EXPORTER_OTLP_ENDPOINT
  value: "http://gboc.geap-system.svc.cluster.local:4317"
- name: OTEL_EXPORTER_OTLP_PROTOCOL
  value: "grpc"
```

如需通过 HTTP 导出，请执行以下操作：

```
env:
- name: OTEL_EXPORTER_OTLP_ENDPOINT
  value: "http://gboc.geap-system.svc.cluster.local:4318"
- name: OTEL_EXPORTER_OTLP_PROTOCOL
  value: "http/protobuf"
```

发出遥测数据的智能体必须[在 Agent Registry 中注册](deploy-agents.md#annotate-workloads)。

## 后续步骤

- [查看 Agent Gateway 的跨云概览](overview.md)
- [强制执行跨云治理政策](enforce-policies.md)
- [监控 Agent Gateway 流量](../../../govern/gateways/monitor-agent-gateway.md)
- [查看智能体跟踪记录](../../../optimize/observability/traces.md)
