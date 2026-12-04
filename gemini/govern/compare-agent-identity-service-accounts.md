---
title: "比较代理身份和服务账号"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/compare-agent-identity-service-accounts?hl=zh-cn
---

传统云工作负载通常依赖[服务账号](https://docs.cloud.google.com/iam/docs/service-account-overview?hl=zh-cn)来对确定性应用、批量作业和后端服务进行身份验证。生成式 AI 智能体引入了独特的安全和治理要求，因为它们更像是*数字员工*，而不是静态工作负载。

智能体可以自行或代表人类用户进行规划、动态推理、执行多步骤工作流以及调用外部工具。为代理重复使用共享的长期服务账号凭证会增加凭证渗漏、工作负载权限过高和审计跟踪记录不明确的风险。

[Agent Identity](https://docs.cloud.google.com/iam/docs/agent-identity-overview?hl=zh-cn) 为每个智能体预配一个专用的、与生命周期绑定的加密身份。下表比较了标准服务账号和代理身份：

| 特征 | 服务账号 | 代理身份 (Agent Identity) |
| --- | --- | --- |
| 身份模型 | 共享 Workload Identity，通常在多个实例或微服务中重复使用。 | 为每个已部署的智能体预配唯一且经过加密证明的 [SPIFFE ID](https://docs.cloud.google.com/iam/docs/agent-identity-overview?hl=zh-cn#spiffe-identity)。 |
| 工作负载角色 | 专为确定性后端服务、后台批处理和服务器到服务器 API 而设计。 | 专为执行推理、多轮对话和外部工具执行的自主智能体而设计。 |
| 凭据安全 | 依赖于不记名令牌或可下载的长期服务账号密钥，这些密钥可能会被拦截或泄露。 | 使用受情境感知访问权限政策保护的临时、绑定证书的令牌来访问 Google Cloud API，并使用 OpenID Connect (OIDC) ID 令牌来访问外部服务，从而防止在受信任的运行时环境之外重放令牌。 |
| 人工用户委托 | 通常依赖于[服务账号模拟](https://docs.cloud.google.com/iam/docs/service-account-impersonation?hl=zh-cn)，这会授予广泛的权限，并可能在审计跟踪记录中掩盖发起用户。 | 通过由 [Agent Identity 身份验证管理器](https://docs.cloud.google.com/iam/docs/auth-manager-overview?hl=zh-cn)代理的三方模式 OAuth (3LO) 使用明确的用户委托授权。 避免冒充并保留用户身份。 |
| 工具凭证中介 | 应用直接在应用代码、环境变量或密钥库中管理 API 密钥、客户端密钥和第三方令牌。 | Agent Identity 身份验证管理器会存储和代理 API 密钥和 OAuth 令牌，而 [Agent Gateway](gateways/agent-gateway-overview.md) 会强制执行出站访问政策，从而使原始 Secret 和刷新令牌不进入模型运行时。 |
| 可审核性和治理 | 审计日志会将服务账号记录为主体，需要手动关联才能确定是哪个用户或请求发起了操作。 | 审计日志会记录智能体在执行自主操作时的唯一 SPIFFE 身份，并捕获委托操作的双重归因，同时记录智能体身份和委托用户。 |
| 访问边界 | 向共享服务账号授予 Identity and Access Management (IAM) 角色，这些角色适用于附加或模拟该账号的所有工作负载。 | 通过向每个特定智能体身份授予 IAM 角色，并与 Principal Access Boundary (PAB) 政策和[智能体注册表](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn)集成，强制执行最小权限原则。 |

## 后续步骤

- 详细了解[智能体身份概览](agent-identity-overview.md)。
- 详细了解[身份委托架构](identity-delegation-architecture.md)。
- 详细了解[服务账号](https://docs.cloud.google.com/iam/docs/service-account-overview?hl=zh-cn)。
- 详细了解 [Agent Gateway](gateways/agent-gateway-overview.md)。
