---
title: "使用 IAP 对 Cloud Run MCP 服务器进行身份验证"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iap-cloud-run-mcp?hl=zh-cn
---

借助 Identity-Aware Proxy (IAP)，您可以通过集中式身份验证来保护部署在 Cloud Run 上的 Model Context Protocol (MCP)
服务器。
然后，您可以将 Gemini CLI 或 AI 智能体等客户端配置为通过 IAP 进行身份验证，并在远程服务器上安全地运行工具。

## 准备工作

1. [验证您是否拥有所需的角色](../../index.md#required-roles)。
2. 在项目中启用 Cloud Run。
3. 在项目中启用 IAP。
4. [在 Cloud Run 上部署 MCP 服务器](https://docs.cloud.google.com/run/docs/tutorials/deploy-remote-mcp-server?hl=zh-cn)。

### 所需的角色

如需获得为 Cloud Run MCP 服务器配置 IAP 身份验证所需的权限，请让您的管理员为您授予以下 IAM 角色：

- 项目的 [Cloud Run Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/run?hl=zh-cn#run.admin) (`roles/run.admin`)
- [IAP Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/iap?hl=zh-cn#iap.admin) (`roles/iap.admin`)
   项目的
- 部署新服务或部署现有服务的新修订版本：

  - [运行时服务帐号的](https://docs.cloud.google.com/iam/docs/roles-permissions/iam?hl=zh-cn#iam.serviceAccountUser) `roles/iam.serviceAccountUser`
    Service Account User
  - [Artifact Registry Reader](https://docs.cloud.google.com/iam/docs/roles-permissions/artifactregistry?hl=zh-cn#artifactregistry.reader) (`roles/artifactregistry.reader`)
     容器映像仓库的

- 创建和配置 OAuth 客户端：
                [OAuth Config Editor](https://docs.cloud.google.com/iam/docs/roles-permissions/oauthconfig?hl=zh-cn#oauthconfig.editor) (`roles/oauthconfig.editor`)
                项目的
- 连接到或调用受 IAP 保护的 MCP 服务器：
                [IAP-secured Web App User](https://docs.cloud.google.com/iam/docs/roles-permissions/iap?hl=zh-cn#iap.httpsResourceAccessor) (`roles/iap.httpsResourceAccessor`)
                项目或 Cloud Run 服务的

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义 角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义 角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 在 Cloud Run 服务上配置 IAP

如需在 Cloud Run MCP 服务器上配置 IAP，请执行以下操作：

1. 向 IAP 服务代理授予 Cloud Run Invoker 角色 (`roles/run.invoker`)：

   ```
   gcloud beta run services add-iam-policy-binding SERVICE_NAME \
       --member='serviceAccount:service-PROJECT_NUMBER@gcp-sa-iap.iam.gserviceaccount.com' \
       --role='roles/run.invoker'
   ```

   替换以下内容：

  - `SERVICE_NAME`：服务名称
  - `PROJECT_NUMBER`：您的 Google Cloud 项目编号

2. 在部署新服务或部署现有服务的新修订版本时启用 IAP：

   ### 新建服务

   如需部署已启用 IAP 的新服务，请运行
   [`gcloud beta run deploy`](https://docs.cloud.google.com/sdk/gcloud/reference/beta/run/deploy?hl=zh-cn) 命令：

   ```
   gcloud beta run deploy SERVICE_NAME \
     --image=CONTAINER_IMAGE \
     --region=REGION \
     --project=PROJECT_ID \
     --allow-unauthenticated \
     --iap \
     --functional-type=mcp-server
   ```

   替换以下内容：

   - `SERVICE_NAME`：服务名称
   - `CONTAINER_IMAGE`：您的容器映像
   - `REGION`：您要在其中部署服务的区域
   - `PROJECT_ID`：已启用 Cloud Run 的项目的 ID

   ### 现有服务

   如需部署已启用 IAP
   的现有服务的新修订版本，请运行 [`gcloud beta run services update`](https://docs.cloud.google.com/sdk/gcloud/reference/beta/run/services/update?hl=zh-cn)
   命令：

   ```
   gcloud beta run services update SERVICE_NAME \
     --region=REGION \
     --iap \
     --functional-type=mcp-server
   ```

   替换以下内容：

   - `SERVICE_NAME`：服务名称
   - `REGION`：您要在其中部署服务的区域
3. 创建和配置 OAuth 客户端：

   如需注册 OAuth 客户端的通用客户端 ID 以供
   IAP 使用，请参阅[共享 OAuth 客户端以进行程序化访问](https://docs.cloud.google.com/iap/docs/sharing-oauth-clients?hl=zh-cn)。

   记录以下值：

  - OAuth 客户端 ID
  - OAuth 客户端密钥
  - 重定向 URI

4. 如需将 Gemini CLI 或智能体等客户端连接到已部署的 MCP 服务器，请修改 `~/.gemini/settings.json` 文件。

   将以下配置添加到 `settings.json` 文件：

   ```
   {
     "mcpServers": {
       "my_mcp_server": {
         "httpUrl": "https://SERVICE_URL",
         "oauth": {
           "enabled": "true",
           "clientId": "OAUTH_CLIENT_ID",
           "clientSecret": "OAUTH_CLIENT_SECRET",
           "scopes": [ "email", "openid" ],
           "redirectUri": "REDIRECT_URI"
         }
       }
     }
   }
   ```

   替换以下内容：

  - `SERVICE_URL`：您的 Cloud Run 服务网址
  - `OAUTH_CLIENT_ID`：OAuth 客户端配置中的客户端 ID
  - `OAUTH_CLIENT_SECRET`：OAuth 客户端配置中的客户端密钥
  - `REDIRECT_URI`：OAuth 客户端配置中的重定向 URI

## 验证连接

如需验证客户端是否可以通过 IAP 进行身份验证并连接到 MCP 服务器，请执行以下操作：

1. 在终端中，启动 Gemini CLI：

   ```
   gemini
   ```
2. 当浏览器中出现提示时，完成 IAP 身份验证流程。
3. 验证 Gemini CLI 是否成功发现并列出了 MCP 服务器提供的工具。
