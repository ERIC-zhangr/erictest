---
title: "CodeMender 概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/codemender?hl=zh-cn
---

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。正式发布前产品和功能“按原样”提供，可能只能获得有限的支持。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。
>
>
>
>
> 非正式版产品处于内部测试和审核的不同阶段。因此，客户应密切监督 CodeMender 的使用，并且在无法纠正严重错误的情况下，不应使用 CodeMender。此产品仅供客户进行有限的测试和评估，不得用于商业或生产目的。
>
>
>
>
> 您只能使用 CodeMender 分析：(i) 您拥有或有权使用的源代码，或 (ii) 根据 OSI 批准的许可分发的开源代码。您必须仅出于合法的安全防御目的（而非未经授权的测试、利用或网络攻击）使用此产品，并遵守[《Google Cloud 使用限制政策》](https://cloud.google.com/terms/aup?e=48754805&hl=zh-cn)和[《生成式 AI 使用限制政策》](https://policies.google.com/terms/generative-ai/use-policy?hl=zh-cn)。使用基于 Google Cyber Model、Google Frontier Cyber Model 或 Google Frontier Model 构建的 CodeMender 时，您对这些模型的访问和使用还分别受[《服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)第 31 条和第 34 条的约束。
>
>
>
>
> 如果客户停用写入和工具执行操作的人工确认（如[配置文件参数](agents/codemender/set-up-environment.md#configuration-file)中所述），则客户应根据《服务专用条款》第 20(j) 条（“修改、忽略或停用安全过滤器”）对该修改负责。客户同意不自动绕过或规避需要人工确认的其他响应。

高级 AI 模型的推出引发了人们对代码漏洞的广泛担忧。随着攻击者获得生成漏洞利用的新能力，安全团队面临着巨大的时间压力，必须在攻击者利用漏洞之前主动发现并修复漏洞。

CodeMender 是一款 AI 代码安全智能体，可以发现、验证代码库中的深层漏洞并生成补丁。CodeMender 在 LLM 周围封装了一个经过微调的框架，使用 Google DeepMind 设计的提示、技能和编排逻辑，将模型转变为专门用于代码安全的智能体系统。

## 工作原理

> **注意：**CodeMender 目前仅面向部分客户提供公开预览版。请与您的销售团队联系以获取访问权限。

CodeMender 能够应对现代企业环境的规模和多样性，其中代码涵盖多种语言和系统类型：

- **发现漏洞**：在智能体的引导下，使用 LLM 扫描代码库，并利用专用工具和提示词工程，让模型专注于发现安全缺陷。或者，您也可以从外部安全扫描工具导入漏洞列表。
- **验证漏洞**：通过构建代码并尝试利用发现的漏洞来验证这些漏洞是否可被利用。这有助于优先处理已确认的漏洞，并降低假正例率。
- 通过生成并测试与代码库语言兼容的补丁来**修复漏洞**。

在这三个阶段中，您都可以向 CodeMender 提供上下文，以确保它考虑到应用和威胁模型的细微差别。与单独使用 LLM 查找和修复漏洞相比，将 LLM 与 CodeMender 经过微调的框架相结合，可以提供更高质量的结果。

## 系统架构

从用户角度来看，CodeMender 系统由两个组件组成：

- **智能体**：运行核心业务逻辑和推理的托管式多智能体系统。
- **客户端**：在您的机器上运行的客户端，既充当 CLI（用于发出命令和查看输出），又充当守护程序（代表智能体执行命令，并可选择在本地进程级沙盒中进行隔离，以安全地编译代码、运行测试和验证漏洞）。

## 支持的语言和框架

CodeMender 默认支持以下语言：C/C++、C# / .NET、Go、Java、JavaScript 和 TypeScript、Kotlin、Python、Ruby、Rust 和 PHP。此外，它还广泛支持这些语言中的标准库，以及常见的企业框架（例如 HTML/CSS、Django、Flask、React、Spring Boot、ASP.NET 和 Express）。

所列编程语言并非硬性限制。CodeMender 是一款 AI 代码安全智能体，能够分析和修复底层模型支持的任何语言的代码。通常支持任何非专有语言。

### 扫描其他编程语言

您可以通过以下任一方式配置 CodeMender，使其扫描不在其默认集中的编程语言：

- **全局配置**：将编程语言的文件扩展名添加到全局 CodeMender `~/.codemender/config.yaml` 配置文件的 `scan.extensions.include` 部分。
- **按代码库配置**：将编程语言的文件扩展名添加到代码库中 CodeMender `config.yaml` 配置文件的 `scan.extensions.include` 部分。

例如，如需扫描其他语言或脚本格式，请执行以下操作：

```yaml
scan:
  extensions:
    include:
      # Default languages
      - .py
      - .java
      - .go
      - .js
      - .jsx
      - .mjs
      - .cjs
      - .ts
      - .tsx
      - .c
      - .cc
      - .cpp
      - .cxx
      - .h
      - .hpp
      - .cs
      - .rs
      - .kt
      - .kts
      - .rb
      - .php
      # Additional / custom languages
      - .swift
      - .scala
      - .sh

  # Exclude build, dependency, cache, and artifact directories
  exclude_dirs:
    - node_modules
    - vendor
    - dist
    - bin
    - target
    - obj
    - build
    - .gradle
```

如需详细了解如何配置扫描选项，请参阅[配置参数 (`config.yaml`)](agents/codemender/set-up-environment.md#configuration-file)。

### 质量说明

CodeMender 不会发布正式的每种语言评估。默认语言反映了我们基准覆盖率最高的语言；其他语言的结果会有所不同。如果贵组织需要优先考虑特定语言，以便进行更深入的评估或默认纳入，请与您的 Google 客户支持团队联系。

## 支持的模型

CodeMender 支持以下模型：

#### 点击即可展开支持的模型

- [Gemini 4 Neon](models/gemini/4-neon.md)
- [Gemini 4 Hydrogen](models/gemini/4-hydrogen.md)
- [Gemini 4 Carbon](models/gemini/4-carbon.md)
- [Gemini 4 Argon](models/gemini/4-argon.md)
- [Gemini 3.8 Flash](models/gemini/3-8-flash.md)
- [Gemini 3.7 Flash](models/gemini/3-7-flash.md)
- [Gemini 3.6 Flash](models/gemini/3-6-flash.md)
- [Gemini 3.5 Flash](models/gemini/3-5-flash.md)
- [Gemini 3.1 Pro](models/gemini/3-1-pro.md)
  预览版

CodeMender 还支持 [Gemini 3.8 Flash Cyber](models/gemini/3-8-flash-cyber.md)、Gemini 4 Argon Cyber Permissive 和 Gemini 4 Carbon for cyber，供通过 [Fairwind 计划](https://deepmind.google/fairwind-program/?hl=zh-cn)获得访问权限的客户使用。

Gemini 4 Argon (`gemini-4-argon`)、Gemini 4 Carbon (`gemini-4-carbon`) 和 Gemini 4 Hydrogen (`gemini-4-hydrogen`) 包含内置网络安全功能，可能会屏蔽涉及漏洞利用生成或漏洞验证的请求。`gemini-4-argon`、`gemini-4-carbon` 或 `gemini-4-hydrogen` 上的任何安全屏蔽都会自动触发针对 Gemini 3.8 Flash Cyber (`gemini-3.8-flash-cyber`) 的重试，如果您的项目无权访问 Gemini 3.8 Flash Cyber，则会回退到 Gemini 3.8 Flash (`gemini-3.8-flash`)。

`cm verify` 最适合与网络模型搭配使用。如果您的项目通过 Fairwind 计划获得了访问权限，请使用 `--model` 标志传递一个值，例如 `--model gemini-3.8-flash-cyber`。

如需在运行 CodeMender CLI 命令时指定模型，请参阅[指定模型](index.md#specifying-the-model)。

## 支持的区域

CodeMender 已在全球范围内推出。

## 跟踪 token 用量

CodeMender 会在两个位置显示 token 消耗情况：命令运行时的实时状态行，以及命令成功完成时的一行摘要。统计信息涵盖当前会话的输入、输出和总 token 数。

### 实时状态行

在 `cm find`、`cm fix`、`cm verify` 或 `cm session resume` 运行时，传递 `--compact` 标志以显示滚动状态行，该状态行会随着代理的工作而更新：

```bash
cm find ./src/auth/ --compact
```

状态行会报告累计会话总数：

```bash
Tokens: 40k in / 12k out / 60k total
```

恢复的会话会从上次运行中断的位置继续计数。`total` 计数可能包含模型的内部推理 token，因此可能会超过 `in + out`。

### 退出摘要

当命令成功完成且至少执行了一个工具步骤时，CodeMender 会输出一行摘要，其中包含用时和总 token 数：

```bash
✅ Completed 14 tool steps in 3m 42s | Tokens: 40k in / 12k out / 60k total
```

### 计费 token 用量

如需查看 Google Cloud 项目的累计计费 token 用量和费用趋势，请参阅 Cloud Billing 中的[查看结算报告和费用趋势](https://docs.cloud.google.com/billing/docs/how-to/reports?hl=zh-cn)。

## 开始使用 CLI

设置 CLI 工具并初始化工作区，即可开始扫描。

> **警告：**CodeMender 会执行命令，并可能会直接修改主机系统上的文件。默认情况下，这些命令在本地进程级沙盒中运行，并且仅限于您的工作区目录和命令政策。如果您停用沙盒（在 `config.yaml` 中或使用 `--sandbox=false` 标志）或绕过路径或命令边界（使用 `--allow-all-paths` 或 `--allow-all-commands` 标志），请在隔离的虚拟机或容器中运行 CLI，以保护主机系统。

### 前提条件

在初始化 CodeMender CLI 之前，请确保您的环境已正确准备就绪：

- **[设置 Google Cloud 项目](agents/codemender/set-up-environment.md#gcp-project-setup-iam-permissions)：**使用所需的 API 和 IAM 角色设置 Google Cloud 项目。
- **[下载 CodeMender CLI](agents/codemender/set-up-environment.md#download-cli)：**下载并安装适用于您的操作系统的 CodeMender CLI 二进制文件。
- **[配置 Google Cloud 凭证和项目](agents/codemender/set-up-environment.md#configure-credentials)：**配置 Google Cloud 应用默认凭证 (ADC) 并设置目标项目，以对 CLI 进行身份验证。
- **提供源代码：**将要扫描的项目源代码克隆或复制到工作区。
- **[配置沙盒](agents/codemender/set-up-environment.md#sandbox-configuration)**：为沙盒环境定义目录装载、网络访问配置文件和安全例外。

### 指定模型

默认情况下，CodeMender 使用 Gemini 3.8 Flash。如需替换默认模型，请传递 `--model` 标志以及相应的模型标识符：

- Gemini 3.8 Flash（默认）：`--model gemini-3.8-flash`
- Gemini 3.8 Flash Cyber：`--model gemini-3.8-flash-cyber`
- Gemini 4 Argon：`--model gemini-4-argon`
- Gemini 4 Argon Cyber Permissive：`--model gemini-4-argon-cyber-permissive`
- Gemini 4 Carbon：`--model gemini-4-carbon`
- Gemini 4 Carbon for cyber：`--model gemini-4-carbon-cyber-permissive`
- Gemini 4 Hydrogen：`--model gemini-4-hydrogen`
- Gemini 4 Neon：`--model gemini-4-neon`
- Gemini 3.7 Flash：`--model gemini-3.7-flash`（将于 2027 年 1 月 28 日弃用）
- Gemini 3.6 Flash：`--model gemini-3.6-flash`
  （已弃用；自 2026 年 11 月 19 日起，新项目和非活跃项目将无法使用此模型；此模型将于 2027 年 1 月 28 日停用）
- Gemini 3.5 Flash：`--model gemini-3.5-flash`
- Gemini 3.1 Pro 预览版：`--model gemini-3.1-pro-preview`

对于活跃项目，已弃用的模型在弃用日期之前仍可正常运行，但当您使用这些模型时，CLI 会输出警告。模型停用后，使用该模型的请求会失败。请在弃用日期之前改用 Gemini 3.8 Flash。

以下命令支持 `--model` 标记：

- `cm find`
- `cm verify`
- `cm fix`

如需在运行上述任一命令时指定模型，请使用以下语法：

```bash
cm COMMAND TARGET --model MODEL_NAME
```

## 安全和数据隐私权

以下部分概述了 CodeMender 的安全模型、数据保留政策和访问权限控制：

### CodeMender 会向云端发送哪些数据？

使用 CodeMender 时，本地 CLI 工具会调解对代码的访问，因此您的完整源代码库不会上传到 Google 的服务器，托管式智能体也不会独立克隆这些代码库。

相反，CLI 会严格本地化其发送到 Google 托管的代理的数据，这些数据包括：

- 目标文件内容或代码段、漏洞信息、建议的补丁和命令执行结果。
- 元数据、诊断信息、错误和使用情况遥测数据（例如消耗的 token 数量和命令时长）。

**我们绝不会使用您的客户源代码来训练底层模型权重。**

### 保留政策是什么？

CodeMender 采用严格的短期数据保留政策：

- **最长保留 7 天：**我们会在 Gemini Enterprise Agent Platform 存储空间中保留会话数据（包括代码段和跟踪状态）最多 7 天，以便用户无缝恢复中断的扫描。7 天后，系统会自动删除这些数据（请参阅[零数据保留](resources/zero-data-retention.md)）。
- **显式删除：**客户无需等待 7 天，可以通过调用 `DeleteInteraction` 立即触发所有会话数据的清理。
- **临时发现结果：**我们不会将漏洞发现结果和补丁存储在长期数据库中，而是在流水线运行期间将其累积在内存中。

### 谁可以访问这些数据？

CodeMender 采用“零数据访问”方法，确保人类无法查看数据：

- **无人工访问权限：**任何人工群组或 Google 工程师都无权读取生产环境中的客户数据。
- **操作员无法查看：**即使在生产调试和错误跟踪期间，Google 操作员也受到限制，无法查看客户源代码上下文或临时会话状态。
- **严格隔离：**我们按组织和客户结算项目对所有数据进行逻辑隔离和访问权限控制，以保护共享基础架构中的租户隐私。
- **VPC Service Controls (VPC-SC)：**为了进一步保护您的环境，CodeMender 的架构完全支持 VPC-SC。这样，您就可以围绕 Google Cloud 资源定义安全边界，从而在将本地数据发送到云推理引擎时，帮助降低数据渗漏风险。

## 后续步骤

如需查看详细说明，请参阅以下指南：

- [安装并配置 CLI](agents/codemender/set-up-environment.md)
- [扫描并验证代码漏洞](agents/codemender/scan-and-verify.md)
- [CodeMender 查找模式](agents/codemender/find-modes.md)
- [与 CI/CD 集成](agents/codemender/integrate-with-cicd.md)
- [导入第三方安全发现结果](agents/codemender/import-findings.md)
- [修复代码漏洞并管理差异](agents/codemender/fix-and-patch.md)
- [管理会话和导出报告](agents/codemender/manage-sessions.md)
