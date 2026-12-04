---
title: "安装 Gemini Enterprise Agent Platform 客户端库"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries?hl=zh-cn
---

客户端库为开发者提供调用代理平台 API 的优化体验。客户端库使用每种受支持的语言的自然惯例，并减少您必须编写的样板代码。以下指南介绍了如何安装库并设置身份验证，以便在本地开发环境中使用这些库。

## 准备工作

1. 如果您使用的是本地 shell，请为您的用户账号创建本地身份验证凭证：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用的是 Cloud Shell，则无需执行此操作。

   如果系统返回身份验证错误，并且您使用的是外部身份提供方 (IdP)，请确认您已[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。

## 客户端库

Agent Platform 提供以下语言的客户端库。
选择您要使用的语言。

### C#

运行以下命令，将 `Google.Cloud.AIPlatform.V1` 软件包引用添加到项目文件：

```bash
dotnet add package Google.Cloud.AIPlatform.V1
```

### 试用代码示例

如需查看或获取单个代码示例，请前往 [dotnet-aiplatform](https://github.com/GoogleCloudPlatform/dotnet-docs-samples/tree/main/aiplatform/api) GitHub 代码库。

### 客户端库文档

如需了解详情，请参阅 [Agent Platform .NET 客户端库文档](https://docs.cloud.google.com/dotnet/docs/reference/Google.Cloud.AIPlatform.V1/latest?hl=zh-cn)。

### Java

如果您使用的是 Maven，请将以下代码添加到您的依赖项中。

```java
<dependency>
  <groupId>com.google.cloud</groupId>
  <artifactId>google-cloud-aiplatform</artifactId>
  <version>3.35.0</version>
</dependency>
```

如果您使用的是 [Gradle](https://gradle.org/)，请将以下代码添加到您的依赖项中：

```
compile 'com.google.cloud:google-cloud-aiplatform:3.35.0'
```

如果您使用的是 [sbt](https://www.scala-sbt.org/)，请将以下代码添加到您的依赖项中：

```
libraryDependencies += "com.google.cloud" % "google-cloud-aiplatform" % "3.35.0"
```

### 试用代码示例

如需查看或获取单个代码示例，请转到 [java-aiplatform](https://github.com/GoogleCloudPlatform/java-docs-samples/tree/main/aiplatform/src/main/java/aiplatform) GitHub 代码库。

### 客户端库文档

如需了解详情，请参阅 [Java 版 Agent Platform 客户端库文档](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/overview?hl=zh-cn)。

### Node.js

在安装库之前，请准备好您的 [Node.js 开发](https://docs.cloud.google.com/nodejs/docs/setup?hl=zh-cn)环境。

在您的环境中运行以下命令来安装客户端库：

```
npm install @google-cloud/aiplatform
```

### 客户端库文档

如需了解详情，请参阅 [Node.js 版 Agent Platform 客户端库文档](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest?hl=zh-cn)。

### Python

Gemini Enterprise Agent Platform Python 客户端库会在您安装 Agent Platform SDK for Python 时安装。

如需了解详情，请参阅[安装 Agent Platform SDK for Python](install-sdk.md)。

### Go

在安装库之前，请[为 Go 开发准备好环境](https://docs.cloud.google.com/go/docs/setup?hl=zh-cn)。

### 查看可用的软件包

查看可用的 Agent Platform API Go 软件包，以确定哪个软件包最符合您的项目需求：

- 软件包 [**cloud.google.com/go/vertexai**](https://pkg.go.dev/cloud.google.com/go/vertexai)（**推荐**）

  `vertexai` 是人工编写的软件包，可通过其访问常用功能和特征。

  对于大多数使用 Agent Platform API 进行构建的开发者，建议将此软件包作为起点。如需访问此软件包尚未涵盖的功能和特性，请改用自动生成的 `aiplatform`。
- 软件包 [**cloud.google.com/go/aiplatform**](https://pkg.go.dev/cloud.google.com/go/aiplatform)

  `aiplatform` 是自动生成的软件包。

  此软件包适用于需要访问人工编写的 `vertexai` 软件包尚未提供的 Agent Platform API 功能和特性的项目。

### 安装

- 软件包 [**cloud.google.com/go/vertexai**](https://pkg.go.dev/cloud.google.com/go/vertexai)（**推荐**）

  运行以下命令，在您的环境中安装此软件包：

  ```bash
  go get cloud.google.com/go/vertexai
  ```
- 软件包 [**cloud.google.com/go/aiplatform**](https://pkg.go.dev/cloud.google.com/go/aiplatform)

  运行以下命令，在您的环境中安装此软件包：

  ```bash
  go get cloud.google.com/go/aiplatform
  ```

### 示例

- 软件包 [**cloud.google.com/go/vertexai**](https://pkg.go.dev/cloud.google.com/go/vertexai)（**推荐**）

  如需使用此软件包的示例，请参阅 `golang-samples` GitHub 代码库中的顶级 `vertexai` 目录：

  [github.com/GoogleCloudPlatform/golang-samples](https://github.com/GoogleCloudPlatform/golang-samples/)
  >
  [vertexai](https://github.com/GoogleCloudPlatform/golang-samples/tree/main/vertexai)
- 软件包 [**cloud.google.com/go/aiplatform**](https://pkg.go.dev/cloud.google.com/go/aiplatform)

  如需使用此软件包的示例，请参阅 `golang-samples` GitHub 代码库中的顶级 `aiplatform` 目录：

  [github.com/GoogleCloudPlatform/golang-samples](https://github.com/GoogleCloudPlatform/golang-samples/)
  >
  [aiplatform](https://github.com/GoogleCloudPlatform/golang-samples/tree/main/aiplatform)

### 客户端库文档

如需详细了解该库，请参阅 Go 版 Agent Platform 客户端库文档：

- 软件包 [**cloud.google.com/go/vertexai**](https://pkg.go.dev/cloud.google.com/go/vertexai)（**推荐**）

  - Gemini Enterprise Agent Platform `cloud.google.com/go/vertexai`
    [API 参考文档](https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest?hl=zh-cn)

- 软件包 [**cloud.google.com/go/aiplatform**](https://pkg.go.dev/cloud.google.com/go/aiplatform)

  - Gemini Enterprise Agent Platform `cloud.google.com/go/aiplatform` v1
    [API 参考文档](https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/aiplatform/latest/apiv1?hl=zh-cn)
  - Gemini Enterprise Agent Platform `cloud.google.com/go/aiplatform` v1beta1 [API 参考文档](https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/aiplatform/latest/apiv1beta1?hl=zh-cn)
