---
title: "获取 Google Cloud API 密钥"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys?hl=zh-cn
---

如需在 Gemini Enterprise Agent Platform 上使用 Gemini，请使用 **Google Cloud API 密钥**或[**应用默认凭证**](gcp-auth.md)进行身份验证。在测试时使用 API 密钥，在生产环境中使用应用默认凭据。

本页面介绍了如何获取 Google Cloud API 密钥，具体取决于您是新用户还是现有 Google Cloud 用户。

选择您的用户类型：

---

## 创建快速模式 API 密钥

获取 API 密钥的最快方法是通过Google Cloud 控制台中的快速模式账号。这种简化的体验旨在帮助您快速完成初始配置，并自动为您创建 API 密钥，无论您是Google Cloud 的新用户还是 Google Cloud 现有用户：

- **如果您是 Google Cloud的新用户**，系统会引导您完成快速的免费设置，从而提供 90 天的免费试用环境。
- **如果您是 Google Cloud 的现有用户**，则可以关联现有结算账号，以便在 Gemini Enterprise Agent Platform 快速模式的简化体验中立即获取 API 密钥。

> **注意：**Gemini Enterprise Agent Platform 快速模式适用于拥有 `@gmail.com` Google 账号的开发者。如果您使用的是 Google Workspace 账号，请选择[**我是拥有结算账号的现有 Google Cloud 用户**](api-keys.md)，以创建标准 Google Cloud API 密钥，或使用[应用默认凭证](gcp-auth.md)进行身份验证。

如需详细了解 Agent Platform 快速模式，请参阅[快速模式概览](express-mode/overview.md)页面。在快速模式下发送的请求会定位到无项目端点，并且不会在 Cloud Logging 中生成客户可访问的[数据访问 (`DATA_READ`) 审核日志](../enable-audit-logs.md#authentication-attribution)。

通过快速模式获取 API 密钥：

[以快速模式获取 API 密钥](https://console.cloud.google.com/expressmode?hl=zh-cn)

如需查看和管理 API 密钥，请前往 Agent Studio 中的 **API 密钥**页面：

[打开“API 密钥”](https://console.cloud.google.com/agent-platform/studio/settings/api-keys?hl=zh-cn)

## 发出您的第一个 API 请求

获取 API 密钥后，请参阅 [API 快速入门](../start.md#rest_1)，了解如何使用 API 密钥发出您的第一个请求。

## 可选：在本地设置 API 密钥

对于初始测试，您可以对 API 密钥进行硬编码，但这只应是临时做法，因为这种做法并不安全。本部分的其余内容将介绍如何在不同操作系统中将 API 密钥在本地设置为环境变量。

#### 点击即可展开说明

### Linux/macOS

1. 运行以下命令，查看您正在使用的命令行 shell：

   ```
   echo $SHELL
   ```

   输出类似于以下内容：

   ```
   /bin/bash
   ```
2. 通过执行以下操作之一，为您的 API 密钥添加 shell 导出变量：

  - 如果上一步的输出为 `/bin/bash`：

    1. 打开 `.bashrc`：

       ```
       touch ~/.bashrc
               open ~/.bashrc
       ```
    2. 将以下行添加到 `.bashrc` 中：

       ```
       export GOOGLE_API_KEY=YOUR_API_KEY
       ```
    3. 保存文件，然后运行以下命令以应用更改：

       ```
       source ~/.bashrc
       ```

  - 如果上一步的输出为 `/bin/zsh`：

    1. 打开 `.zshrc`：

       ```
       touch ~/.zshrc
               open ~/.zshrc
       ```
    2. 将以下行添加到 `.zshrc` 中：

       ```
       export GOOGLE_API_KEY=YOUR_API_KEY
       ```
    3. 保存文件，然后运行以下命令以应用更改：

       ```
       source ~/.zshrc
       ```

### Windows

1. 在系统设置中搜索“环境变量”
2. 修改“用户变量”（针对当前用户）或“系统变量”（针对所有用户 - 请谨慎使用）。
3. 创建变量并添加 `export GOOGLE_API_KEY=YOUR_API_KEY`
4. 应用更改

---

> **警告**：请务必确保 API 密钥的安全。使用 API 密钥时，请注意以下几点：
>
>
> - Google Cloud 建议使用[应用默认凭证](gcp-auth.md)作为一种安全的生产环境应用的身份验证方式
> - Gemini Enterprise Agent Platform 使用 API 密钥进行授权。如果其他人获得您 API 密钥的访问权限，他们可以使用您项目的配额进行调用，这可能会导致配额丢失或产生额外费用（对于付费项目），此外，他们还可以访问调优的模型和文件。
> - 添加 [API 密钥限制条件](https://docs.cloud.google.com/api-keys/docs/add-restrictions-api-keys?hl=zh-cn#add-api-restrictions)有助于限制可通过每个 API 密钥使用的攻击面范围。
> - 标准 Google Cloud API 密钥会将[数据访问 (`DATA_READ`) 审核日志](../enable-audit-logs.md#authentication-attribution)中的所有请求归因于单个绑定服务账号，而快速模式 API 密钥不会生成客户可访问的 `DATA_READ` 审核日志。当您需要按调用方进行审核归因时，请使用[应用默认凭证](gcp-auth.md)。
> - 您有责任确保 API 密钥的安全。
>
>
>   - **不要**将 API 密钥签入源代码控制。
>   - 客户端应用（Android、Swift、Web 和 Dart/Flutter）存在暴露 API 密钥的风险。我们不建议在生产应用中使用 Google AI 客户端 SDK 直接从移动应用和 Web 应用调用 API。
>
>
>
>
>
>
> 如需了解一些常规最佳实践，您还可以查看这篇[支持文章](https://support.google.com/googleapi/answer/6310037?hl=zh-cn)。
