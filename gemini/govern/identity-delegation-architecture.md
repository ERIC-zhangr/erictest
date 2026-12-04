---
title: "身份委托架构"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/identity-delegation-architecture?hl=zh-cn
---

为了在人类用户、自主工作负载和外部工具之间强制执行信任边界，而无需依赖服务账号模拟，智能体身份使用三身份委托框架。此框架在您的环境中分离并协调三种不同的身份上下文：

- **用户身份：**发起操作的最终用户的身份，通过标准 OAuth 2.0 或 OpenID Connect (OIDC) 以及 Google Identity 或联合员工身份提供方 (IdP) 进行身份验证。
- **智能体身份：**已部署智能体的唯一、经过加密认证的 [SPIFFE 身份](https://docs.cloud.google.com/iam/docs/agent-identity-overview?hl=zh-cn#spiffe-identity)和自动预配的 X.509 证书，代表智能体以自己的权限行事。
- **委托身份：**智能体代表发起操作的人类用户行事时的组合权限上下文，使用由 [Agent Identity 身份验证管理器](https://docs.cloud.google.com/iam/docs/auth-manager-overview?hl=zh-cn)代理的有范围限制的三足式 OAuth (3LO) 凭证。

下图展示了用户身份、代理身份和委托身份如何在入站流量、运行时和出站流量信任边界之间进行交互：

![身份委托架构图，展示了用户身份、Agent Identity 和委托身份在入站流量、运行时和出站流量信任边界之间的映射关系。](https://docs.cloud.google.com/static/iam/img/agent-identity-delegation-arch.svg?hl=zh-cn)

在此架构中，用户身份在入站流量期间建立调用方上下文，智能体身份在运行时边界内对工作负载进行身份验证，而委托身份在智能体代表用户访问下游服务时结合了这两种权限。

## 身份如何跨信任边界传播

当请求跨越这些信任边界时，平台会评估并传播每个身份层：

1. **客户端到代理入站流量边界（用户身份）：**人类用户使用 OAuth 2.0 或 OIDC 令牌向客户端应用进行身份验证。当流量通过 Agent Gateway（在 `CLIENT_TO_AGENT` 入站模式下）进入时，附加到 Agent Gateway 的授权政策会验证用户身份，以确认用户有权调用目标智能体，并将经过验证的用户上下文转发到运行时。
2. **Agent Runtime 和凭证代理（Agent Identity）：**在隔离的运行时环境中，智能体使用自己的 SPIFFE Agent Identity 运行，并使用自动轮换的 24 小时 X.509 证书。当智能体需要下游工具的凭证时，它会使用其智能体身份向 Agent Identity 身份验证管理器进行身份验证。
3. **自主出站路径（智能体身份）：**当智能体自行调用 Google Cloud API 或机器对机器端点时，它会使用由双向 TLS (mTLS) 和所有权证明 (DPoP) 强制执行的证书绑定令牌、OIDC ID 令牌或来自身份验证管理器的 2-legged OAuth (2LO) 凭据进行身份验证。
       IAM 允许和拒绝政策、Principal Access Boundary (PAB) 政策以及情境感知访问权限政策会严格根据代理身份评估请求。代理会充当其自己的经过验证的主账号 (`principal://agents.global...`)，不会模拟任何用户或服务账号。
4. **用户委托的出站路径（委托身份）：**当智能体代表人类用户调用用户范围内的 Model Context Protocol (MCP) 服务器或第三方 API 时，身份验证管理器会代理一个代表委托身份的已同意 3LO 用户令牌。外拨调用受代理的出站流量政策以及委托用户的权限和已同意的 OAuth 范围的约束，并且审核日志会同时记录代理身份和用户身份。原始用户凭证和刷新令牌绝不会向智能体模型或应用代码公开，并且智能体绝不会假定用户的账号凭证。

## 身份层比较

下表总结了这三个身份层如何管理访问权限和可审核性：

| 身份层 | 主账号和凭证类型 | 信任边界和政策执行 | 审计日志归因 |
| --- | --- | --- | --- |
| **用户身份** | 使用 OAuth 2.0 或 OIDC 令牌进行身份验证的发起端最终用户（Google 账号或员工身份主体）。 | **客户端到智能体（入站流量）：**Agent Gateway 授权政策会验证用户是否可以调用智能体并启动会话。 | 将人类用户身份记录为调用代理端点的调用方。 |
| **代理身份** | 使用 SPIFFE X.509 证书（mTLS 和 DPoP）、OIDC ID 令牌或身份验证管理器中的 2LO 凭证或 API 密钥进行身份验证的自主代理工作负载（代理身份主账号）。 | **智能体到任何位置（出站流量）：**IAM 允许、拒绝、Principal Access Boundary 和情境感知访问权限政策会强制执行智能体可以自行访问哪些 Google Cloud 资源、身份验证提供方和外部端点。 | 将代理的唯一 SPIFFE 主账号记录为操作身份。 |
| **委托身份** | 代理身份，代表同意的人类用户（Google 账号或员工身份主账号）使用由 Agent Identity 身份验证管理器代理的限定范围 3LO 访问令牌。 | **智能体到任何位置（出站）：**强制执行最小权限交集，即调用必须同时满足智能体的出站治理政策以及委托用户的权限和已同意的 OAuth 范围。 | 记录双重归因，同时捕获代理的 SPIFFE 身份和委托的人类用户。 |

## 何时使用各种授权模型

根据智能体是执行自主系统任务还是根据个别用户的交互式请求执行操作，选择权限模型：

- **智能体自身权限：**当智能体在没有活跃用户会话的情况下独立运行时，请使用此模型。常见工作负载包括计划的后台维护、事件驱动型数据注入、主动基础架构监控、自动工单分类和系统间同步。
- **用户委托授权：**当代理充当交互式助理，执行由单个用户请求且范围限定为单个用户的任务时，请使用此模型。常见任务包括检索个人电子邮件、搜索私密文档、更新分配给用户的 Jira 问题、创建日历活动以及查询用户代码库。

## 后续步骤

- 详细了解[智能体身份概览](agent-identity-overview.md)。
- 详细了解如何[将智能体身份与 Agent Runtime 搭配使用](../scale/runtime/agent-identity.md)。
- 详细了解 [Agent Gateway](gateways/agent-gateway-overview.md)。
