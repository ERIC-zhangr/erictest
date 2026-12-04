---
title: "Google Gen AI 库"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries?hl=zh-cn
---

本页面提供有关下载和安装 Gemini API 最新库的信息。如果您刚开始使用 Gemini API，请先参阅 [API 快速入门](../start.md)。

## 关于 google-genai 库的重要说明

我们最近推出了一组新库，可让您在不同的 Google 服务中以更一致、更简化的方式访问 Google 的生成式 AI 模型。

Gemini Enterprise Agent Platform 库仅在 Gemini Enterprise Agent Platform 上受支持。

## 主要库更新

| 语言 | Gemini Enterprise Agent Platform 库 | 新库（推荐） |
| --- | --- | --- |
| [**Python**](https://ai.google.dev/gemini-api/docs/libraries?hl=zh-cn#python) | [`google-cloud-aiplatform`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform?hl=zh-cn) GenerativeModel 模块将于 2026 年 5 月弃用 | [`google-genai`](https://github.com/googleapis/python-genai) |
| [**Go**](https://ai.google.dev/gemini-api/docs/libraries?hl=zh-cn#go) | [`cloud.google.com/vertexai`](https://pkg.go.dev/cloud.google.com/go/vertexai) 将于 2026 年 5 月弃用 | [`google.golang.org/genai`](http://google.golang.org/genai) |
| [**JavaScript 和 TypeScript**](https://ai.google.dev/gemini-api/docs/libraries?hl=zh-cn#javascript) | [`@google-cloud/vertexai`](https://www.npmjs.com/package/@google-cloud/vertexai) 将于 2026 年 5 月弃用 | [`@google/genai`](https://www.npmjs.com/package/@google/genai) 目前为[预览版](../../index.md#install-javascript) |
| [**Java**](https://ai.google.dev/gemini-api/docs/libraries?hl=zh-cn#java) | [`google-cloud-vertexai`](https://mvnrepository.com/artifact/com.google.cloud/google-cloud-vertexai) 将于 2026 年 5 月弃用 | [`java-genai`](https://github.com/googleapis/java-genai) 目前为[预览版](../../index.md#install-java) |
| [**.NET**](https://ai.google.dev/gemini-api/docs/libraries?hl=zh-cn#csharp) | [`Google.Cloud.AIPlatform.V1`](https://www.nuget.org/packages/Google.Cloud.AIPlatform.V1) 将于 2026 年 5 月弃用 | [`Google.GenAI`](https://github.com/googleapis/dotnet-genai) 目前为[预览版](../../index.md#install-dotnet) |

建议用户从新库开始，并从之前的库进行迁移。

## 安装库

以下示例可帮助您开始使用各种编程语言。

Python
Go
JavaScript/TypeScript
Java
.NET

运行以下命令安装我们的 [Python 库](https://pypi.org/project/google-genai)：

```bash
    pip install google-genai

```

运行以下命令来安装我们的 [Go 库](https://pkg.go.dev/google.golang.org/genai)：

```bash
    go get google.golang.org/genai

```

运行以下命令来安装我们的 [JavaScript/TypeScript 库](https://www.npmjs.com/package/@google/genai)：

```bash
    npm install @google/genai

```

[新的 JavaScript 和 TypeScript 库](https://ai.google.dev/gemini-api/docs/libraries?hl=zh-cn)以[*预览版*](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)提供，这意味着它可能尚未完全实现所有功能，并且我们可能需要引入重大更改。

不过，如果您能接受这些注意事项，我们建议您开始使用[新 SDK](https://www.npmjs.com/package/@google/genai)，而不是之前已弃用的版本。

通过在 Maven 中添加依赖项来安装我们的 [Java 库](https://github.com/googleapis/java-genai)：

```xml
<dependencies>
  <dependency>
    <groupId>com.google.genai</groupId>
    <artifactId>google-genai</artifactId>
    <version>0.8.0</version>
  </dependency>
</dependencies>

```

新的 Java 库以[*预览版*](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)的形式提供，这意味着它可能尚未完全实现所有功能，并且我们可能需要引入重大变更。

不过，如果您能接受这些注意事项，我们建议您开始使用[新 SDK](https://github.com/googleapis/java-genai)，而不是之前已弃用的版本。

运行以下命令安装我们的 [.NET 库](https://www.nuget.org/packages/Google.GenAI)：

```bash
    dotnet add package Google.GenAI

```

新的 .NET 库目前处于[*预览*](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)阶段，这意味着它可能尚未完全实现所有功能，并且我们可能需要引入重大变更。

不过，如果您能接受这些注意事项，我们建议您开始使用[新 SDK](https://github.com/googleapis/dotnet-genai)，而不是之前已弃用的版本。
