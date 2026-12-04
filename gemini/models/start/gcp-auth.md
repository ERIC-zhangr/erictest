---
title: "配置应用默认凭证"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth?hl=zh-cn
---

如需使用 Gemini on Gemini Enterprise Agent Platform，您需要使用 [**Google Cloud API 密钥**](api-keys.md)或[**应用默认凭证**](https://docs.cloud.google.com/docs/authentication/application-default-credentials?hl=zh-cn)进行身份验证。我们建议使用 API 密钥进行测试，并使用应用默认凭证进行生产。本页面介绍了如何配置应用默认凭据。

## 准备工作

#### 选择项目、启用结算功能、启用 Agent Platform API、安装 gcloud CLI

## 创建本地身份验证凭证

### 控制台

如果您使用的是本地 shell，请为您的用户账号创建本地身份验证凭证：

```bash
gcloud auth application-default login
```

如果您使用的是 Cloud Shell，则无需执行此操作。

如果系统返回身份验证错误，并且您使用的是外部身份提供方 (IdP)，请确认您已[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。

### curl

运行以下命令以安装并运行 `gcloud` 来设置应用默认凭证：

```bash
bash <(curl -sSL https://storage.googleapis.com/cloud-samples-data/adc/setup_adc.sh)
```

> **注意**： 您可以在不同的环境中设置应用默认凭据，例如对于附加了服务账号的资源、容器化环境、本地或其他云提供商，或者基于 Google Cloud的开发环境。如需了解详情，请参阅[设置应用默认凭证](https://docs.cloud.google.com/docs/authentication/provide-credentials-adc?hl=zh-cn)。

## 发出您的第一个 API 请求

配置应用默认凭证后，请参阅 [API 快速入门](express-mode/express-mode-api-quickstart.md)，了解如何发出第一个请求。
