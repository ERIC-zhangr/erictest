---
title: "使用智能体开发套件 (ADK) 在 Agent Runtime 上开发和部署智能体"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart-adk?hl=zh-cn
---

# 使用智能体开发套件 (ADK) 在 Agent Runtime 上开发和部署智能体

借助 Agent Runtime，您可以托管使用[智能体开发套件 (ADK)](../adk.md) 开发的智能体。本文档介绍了如何使用 ADK 创建、部署和测试智能体。

本快速入门将引导您完成以下步骤：

- 设置 Google Cloud 项目。
- 安装 Agent Platform SDK for Python 和 ADK。
- 开发货币兑换代理。
- 将智能体部署到 Agent Runtime。
- 测试已部署的智能体。

您还可以使用以下 ADK 替代快速入门：

- [ADK 快速入门](https://google.github.io/adk-docs/get-started/quickstart/)：ADK 快速入门完全在您的机器上运行，并假定您使用的是本地 IDE 和终端访问权限。
- [Agent Starter Pack](https://github.com/GoogleCloudPlatform/agent-starter-pack)：一组可用于生产用途的生成式 AI 智能体模板，专为 Agent Platform 而打造。

如需查看使用 ADK 以外受支持框架的快速入门，请参阅[在 Agent Runtime 上开发和部署智能体](quickstart.md)。

## 准备工作

> **注意：**您需要拥有 `serviceusage.services.enable` 权限才能启用 API。如果您没有此权限，请让您的管理员为您授予 Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`) 角色。

如需获取使用 Agent Runtime 所需的权限，请让您的管理员为您授予项目的以下 IAM 角色：

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`)
- [Storage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/storage?hl=zh-cn#storage.admin) (`roles/storage.admin`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 安装并初始化 Agent Platform SDK for Python

1. 运行以下命令以安装 [Agent Platform SDK for Python](../../machine-learning/python-sdk/use-python-sdk.md) 和其他所需的软件包：

   ```bash
   pip install --upgrade --quiet google-cloud-aiplatform[agent_engines,adk]>=1.112
   ```
2. 以用户身份进行身份验证

   ### 本地 Shell

   运行以下命令：

   ```bash
   gcloud auth application-default login
   ```

   ### Colab

   运行以下代码：

   ```python
   from google.colab import auth

   auth.authenticate_user(project_id="PROJECT_ID")
   ```

   ### Cloud Shell

   您无需执行任何操作。
3. 运行以下代码以导入 Agent Platform 并初始化 SDK：

   ### Google Cloud 项目

   ```python
   import vertexai

   client = vertexai.Client(
       project="PROJECT_ID",               # Your project ID.
       location="LOCATION",                # Your cloud region.
   )
   ```

   其中：

   - `PROJECT_ID` 是您将在其中[开发](create-an-agent.md)和[部署](../../scale/runtime/deploy-an-agent.md)代理的 Google Cloud 项目 ID
   - `LOCATION` 是[支持的区域](../../resources/agent-locations.md)之一。

## 开发代理

1. 为智能体开发货币汇率工具：

   ```python
   def get_exchange_rate(
       currency_from: str = "USD",
       currency_to: str = "EUR",
       currency_date: str = "latest",
   ):
       """Retrieves the exchange rate between two currencies on a specified date."""
       import requests

       response = requests.get(
           f"https://api.frankfurter.app/{currency_date}",
           params={"from": currency_from, "to": currency_to},
       )
       return response.json()
   ```
2. 实例化智能体：

   ```python
   from google.adk.agents import Agent
   from vertexai import agent_engines

   agent = Agent(
       model="gemini-3.5-flash",
       name='currency_exchange_agent',
       tools=[get_exchange_rate],
   )

   app = agent_engines.AdkApp(agent=agent)
   ```
3. 在本地测试代理：

   > **注意**：在本地测试 ADK 智能体时，会使用内存中的会话。

   ```python
   async for event in app.async_stream_query(
       user_id="USER_ID",
       message="What is the exchange rate from US dollars to SEK today?",
   ):
       print(event)
   ```

   其中，`USER_ID` 是用户定义的 ID，字符数限制为 128。

## 部署代理

通过在 Agent Platform 中创建 [`reasoningEngine`](../../reference/rest/v1/projects.locations.reasoningEngines.md) 资源来部署智能体：

> **注意：**将 ADK 智能体部署到 Agent Platform 会自动生成受管理的会话资源。您可以在[清理部分](../../index.md#clean-up)中删除受管理的会话资源以及智能体。

```python
from vertexai import types

remote_agent = client.agent_engines.create(
    agent=app,
    config={
        "requirements": ["google-cloud-aiplatform[agent_engines,adk]"],
        "staging_bucket": "STAGING_BUCKET",
        "identity_type": types.IdentityType.AGENT_IDENTITY,
    }
)
```

其中，`STAGING_BUCKET` 是以 `gs://` 为前缀的 Cloud Storage 存储桶。

## 使用代理

通过发送查询来测试部署的智能体：

```python
async for event in remote_agent.async_stream_query(
    user_id="USER_ID",
    message="What is the exchange rate from US dollars to SEK today?",
):
    print(event)
```

## 清理

为避免因本页中使用的资源导致您的 Google Cloud 账号产生费用，请按照以下步骤操作。

```python
remote_agent.delete(force=True)
```

## 后续步骤

        指南

### [Agent Platform Runtime 设置](setup.md)

设置环境以使用 Agent Platform Runtime。

        指南

### [部署代理](../../scale/runtime/deploy-an-agent.md)

了解根据开发需求在 Agent Platform Runtime 上部署智能体的五种方式。

        指南

### [管理已部署的代理](../../scale/runtime/manage-deployed-agents.md)

了解如何管理已部署到 Agent Platform 托管式运行时的智能体。

        指南

### [使用智能体](../../scale/runtime/use-an-agent.md)

将智能体与 Agent Platform Runtime 搭配使用。

        资源

### [获取支持](../../resources/agent-support.md)

查找 Google Agent Platform 的相关资源和支持。
