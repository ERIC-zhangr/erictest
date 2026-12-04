---
title: "Claude 的 Enterprise Frontier Safeguards"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/enterprise-frontier-safeguards?hl=zh-cn
---

> **预览版
>
>  - 客户管理的存储和加密**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

> **注意：**Claude 模型不是 Google 产品，其在Google Cloud 上的可用性受[《服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“AI/机器学习服务”部分中“单独提供的服务”条款的约束。EFS 资格、审批和计划规则受您与 Anthropic 签订的适用协议约束。

[Enterprise Frontier Safeguards](https://www.anthropic.com/news/enterprise-frontier-safeguards) (EFS) 由 Anthropic 构建，并与 Google Cloud合作量身定制，适用于符合条件的企业。它将数据隐私权和客户基础设施控制与前沿 Claude 模型上的自动滥用检测相结合。

Google Cloud 支持在 Model Garden 中为 Google 管理的 Claude 模型使用 EFS，从而将推理以及您的输入和输出保留在Google Cloud 环境中。对于 Anthropic 托管的端点，请参阅[在 Google Cloud 上使用 Claude 模型（Anthropic 托管）](anthropic-managed.md)。

本文档介绍了 EFS 的运作方式、支持的 Claude 模型，以及如何注册 Google Cloud 项目。

## EFS 如何在 Google 管理的 Claude 模型上运行

EFS 会对已注册的 Google Cloud 项目应用以下控制措施：

- **项目级注册。**您的组织获得批准后，您的Google Cloud 项目会注册到 EFS。对于已注册的项目，您无需接受[《高级 AI 安全附录》](https://cloud.google.com/terms/advanced-ai-safety-addendum?hl=zh-cn)，也无需为[请求-响应日志共享](../../capabilities/request-response-logging.md#share-requests-responses-with-maas-partners)设置 `dataSharingEnabledProvider` 字段。
- **零数据保留。**Anthropic 和 Google 都不会保留您的数据。
  借助 EFS ZDR，您可以使用自己的存储空间并存储自己的数据。Anthropic 和 Google 都不会在输入和输出内容写入您的存储空间后保留其副本。您可以配置自己的访问权限政策和审核日志记录，并使用自己的密钥加密安全数据。
- **不进行操作员人工审核。**Anthropic 和 Google 人员均不会访问您的输入和输出。只有自动化安全监控系统会访问这些数据。
- **您的数据绝不会用于训练。**无论您是否使用 EFS，Google 和 Anthropic 都不会根据您的输入和输出训练模型或分类器。在 EFS 下，输入和输出仅用于自动安全监控。
- **安全案例。**当自动化安全监控发现风险时，会创建一个安全案例供您审核。您可以从 Cloud Storage 存储桶中读取这些案例，并将其与安全信息和事件管理 (SIEM) 系统集成。安全案例不包含输入和输出。
- **存储空间结算。**您可以在Google Cloud 项目中使用 Cloud Storage 进行存储。Google 会照常向您收取该存储空间的费用，包括读取、写入和密钥操作，以及任何适用的网络传输。

### 保护措施选项

已注册 Google Cloud 项目有两个选项：**旧版零数据保留 (ZDR)** 和 **EFS ZDR**（预览版）。下表比较了这些选项如何处理数据保留、加密和治理：

| 切面 | 旧版 ZDR | EFS ZDR（预览版） |
| --- | --- | --- |
| **输入和输出保留** | Google 和 Anthropic 均不会保留输入或输出内容用于滥用行为监控。请参阅[零数据保留](../../../resources/zero-data-retention.md)。 | Anthropic 和 Google 都不会保留您的数据。您需要自行提供存储空间并存储自己的数据。输入和输出在写入您自己的存储空间后会立即删除。您可以配置自己的访问权限政策和审计日志，并使用自己的密钥加密安全数据。 |
| **数据存储和加密** | 无。 | 输入和输出存储在 Google Cloud项目中的存储桶中，并使用 Cloud Key Management Service (Cloud KMS) 中客户管理的加密密钥 (CMEK) 进行加密。 |
| **治理和可审核性** | 在 Google Cloud 项目边界内运行，无需合作伙伴日志共享出站流量。 | 在 Google Cloud 项目边界内运行，无需合作伙伴日志共享出站流量。 受您的 Identity and Access Management (IAM) 政策和 VPC Service Controls 边界约束。启用数据访问审核日志后，操作会显示在 Cloud Audit Logs 中，您可以随时撤消存储桶或密钥访问权限。 |
| **设置** | 目前，所有符合 EFS 条件的客户都默认使用此版本。 | 使用 Google Cloud 和 Anthropic 客户支持团队提供的初始配置指南和 Terraform 模块进行配置。 |
| **适用范围和时长** | 适用于当前的 Claude 模型。仅适用于涵盖的模型（例如 Claude Fable 5.2）和通过[网络验证计划 (CVP)](cyber-verification-program.md) 访问的模型，符合条件的客户可在 2027 年 6 月 30 日之前使用。该日期不适用于其他当前的 Claude 模型。 | 在预览版中，当前 Claude Fable 和 Mythos 模型可作为旧版 ZDR 的可选替代方案。当这些模型的旧版 ZDR 覆盖范围结束时，您需要使用 EFS ZDR 来维持零数据保留。 |

## 支持的模型

EFS 支持 Google Cloud上的以下 Claude 模型系列。
已注册 EFS 的项目不需要《高级 AI 安全附录》或 `dataSharingEnabledProvider` 字段。

- **Claude Mythos 模型：**所有当前版本。
- **Claude Fable 模型：**所有当前版本。

未来的 Claude 模型可能需要 EFS ZDR，而不是旧版 ZDR。

如需了解平台数据保留条件，请参阅[零数据保留](../../../resources/zero-data-retention.md)。

## 开始使用

在 2027 年 6 月 30 日之前，已注册的项目将默认获得当前支持的 Claude 模型的旧版 ZDR。如需开始使用 EFS，请完成以下步骤：

1. 请与您的 Google Cloud 客户支持团队联系，并提供调用 Claude 的 Google Cloud项目编号，或提交 Anthropic 的[企业前沿保障计划表单](https://claude.com/form/enterprise-frontier-safeguards)。如果您通过 Anthropic 的表单申请，Anthropic 或 Google Cloud客户支持团队会在确认贵组织符合资格条件后收集您的 Google Cloud 项目编号。
2. 可选：如需使用客户管理的 Cloud Storage 存储桶和 Cloud KMS 密钥，而不是旧版 ZDR，请向 Google Cloud 和 Anthropic 客户支持团队索取新手入门指南和 Terraform 模块。在 Anthropic 批准您的组织后，使用该模块创建存储桶和访问权限。在 Anthropic 的验证门户中验证您的项目，并使用 Anthropic 的 API 启用客户管理的存储空间和密钥。
3. 在客户支持团队确认您的项目已注册后，请在Google Cloud 控制台中前往 **Model Garden** 页面。

   [转到 Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)
4. 启用要使用的 Claude 模型，然后[发送在线预测请求](use-claude.md)。您无需接受《高级 AI 安全附录》或设置 `dataSharingEnabledProvider` 字段。

## 限制

- **仅限在线预测。**EFS 控制措施适用于在线预测方法，例如 `rawPredict` 和 `streamRawPredict`。预览版期间，EFS 控件不支持[批量预测](batch.md)。
- **端点和 VPC Service Controls。**客户管理的存储空间仅适用于新手入门指南中列出的端点。如果您使用 VPC Service Controls，则边界必须允许 EFS 服务账号。

## 后续步骤

- [使用 Claude 模型请求预测](use-claude.md)。
- 了解 [Claude 的网络验证计划](cyber-verification-program.md)。
- 了解[监控滥用行为](../../abuse-monitoring.md)。
- 了解[零数据保留](../../../resources/zero-data-retention.md)。
- 了解 [Claude 的安全分类器](safety.md)。
