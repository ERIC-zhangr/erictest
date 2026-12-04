---
title: "在 Agent Runtime 上开发和部署智能体"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart?hl=zh-cn
---

# 在 Agent Runtime 上开发和部署智能体

Agent Runtime 可让您托管使用各种框架开发的智能体。本文档介绍了如何使用 LangGraph、LangChain、AG2 或 LlamaIndex 创建、部署和测试代理。

本快速入门将引导您完成以下步骤：

- 设置 Google Cloud 项目。
- 安装 Agent Platform SDK for Python 以及您选择的框架。
- 开发货币兑换代理。
- 将智能体部署到 Agent Runtime。
- 测试已部署的智能体。

如需查看使用智能体开发套件 (ADK) 的快速入门，请参阅[使用 ADK 在 Agent Platform 上开发和部署智能体](quickstart-adk.md)。

## 准备工作

> **注意：**您需要拥有 `serviceusage.services.enable` 权限才能启用 API。如果您没有此权限，请让您的管理员为您授予 Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`) 角色。

如需获取使用 Agent Runtime 所需的权限，请让您的管理员为您授予项目的以下 IAM 角色：

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`)
- [Storage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/storage?hl=zh-cn#storage.admin) (`roles/storage.admin`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 安装并初始化 Agent Platform SDK for Python

1. 运行以下命令以安装 [Agent Platform SDK for Python](../../machine-learning/python-sdk/use-python-sdk.md) 和其他所需的软件包：

   ### LangGraph

   ```bash
   pip install --upgrade --quiet google-cloud-aiplatform[agent_engines,langchain]>=1.112
   ```

   ### LangChain

   ```bash
   pip install --upgrade --quiet google-cloud-aiplatform[agent_engines,langchain]>=1.112
   ```

   ### AG2

   ```bash
   pip install --upgrade --quiet google-cloud-aiplatform[agent_engines,ag2]>=1.112
   ```

   ### LlamaIndex

   > **预览**
   >
   >
   >
   >
   > 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
   >
   >  非正式版功能“按原样”提供，可能只能获得有限的支持。
   >
   >  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

   ```bash
   pip install --upgrade --quiet google-cloud-aiplatform[agent_engines,llama_index]>=1.112
   ```
2. 以用户身份进行身份验证

   ### Colab

   运行以下代码：

   ```python
   from google.colab import auth

   auth.authenticate_user(project_id="PROJECT_ID")
   ```

   ### Cloud Shell

   您无需执行任何操作。

   ### 本地 Shell

   运行以下命令：

   ```bash
   gcloud auth application-default login
   ```
3. 运行以下代码以导入 Agent Platform 并初始化 SDK：

  1. （可选）在测试[您开发的智能体](../../index.md#develop-agent)之前，您需要导入 Agent Platform 并初始化 SDK，如下所示：

     ### Google Cloud 项目

     ```python
     import vertexai

     vertexai.init(
         project="PROJECT_ID",               # Your project ID.
         location="LOCATION",                # Your cloud region.
     )
     ```

     其中：

     - `PROJECT_ID` 是您将在其中[开发](create-an-agent.md)和[部署](../../scale/runtime/deploy-an-agent.md)代理的 Google Cloud [项目 ID](../../index.md#project)
     - `LOCATION` 是[支持的区域](../runtime.md#supported-regions)之一。
  2. 在[部署智能体](../../index.md#deploy-agent)之前，您需要导入 Agent Platform 并初始化 SDK，如下所示：

     ### Google Cloud 项目

     ```python
     import vertexai

     client = vertexai.Client(
         project="PROJECT_ID",               # Your project ID.
         location="LOCATION",                # Your cloud region.
     )
     ```

     其中：

     - `PROJECT_ID` 是您将在其中[开发](create-an-agent.md)和[部署](../../scale/runtime/deploy-an-agent.md)代理的 Google Cloud [项目 ID](../../index.md#project)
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

   ### LangGraph

   ```python
   from vertexai import agent_engines

   agent = agent_engines.LanggraphAgent(
       model="gemini-3.5-flash",
       tools=[get_exchange_rate],
       model_kwargs={
           "temperature": 0.28,
           "max_output_tokens": 1000,
           "top_p": 0.95,
       },
   )
   ```

   ### LangChain

   ```python
   from vertexai import agent_engines

   agent = agent_engines.LangchainAgent(
       model="gemini-3.5-flash",
       tools=[get_exchange_rate],
       model_kwargs={
           "temperature": 0.28,
           "max_output_tokens": 1000,
           "top_p": 0.95,
       },
   )
   ```

   ### AG2

   ```python
   from vertexai import agent_engines

   agent = agent_engines.AG2Agent(
       model="gemini-3.5-flash",
       runnable_name="Get Exchange Rate Agent",
       tools=[get_exchange_rate],
   )
   ```

   ### LlamaIndex

   > **预览**
   >
   >
   >
   >
   > 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
   >
   >  非正式版功能“按原样”提供，可能只能获得有限的支持。
   >
   >  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

   ```python
   from vertexai.preview import reasoning_engines

   def runnable_with_tools_builder(model, runnable_kwargs=None, **kwargs):
       from llama_index.core.query_pipeline import QueryPipeline
       from llama_index.core.tools import FunctionTool
       from llama_index.core.agent import ReActAgent

       llama_index_tools = []
       for tool in runnable_kwargs.get("tools"):
           llama_index_tools.append(FunctionTool.from_defaults(tool))
       agent = ReActAgent.from_tools(llama_index_tools, llm=model, verbose=True)
       return QueryPipeline(modules = {"agent": agent})

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
       model="gemini-3.5-flash",
       runnable_kwargs={"tools": [get_exchange_rate]},
       runnable_builder=runnable_with_tools_builder,
   )
   ```
3. 在本地测试代理：

   ### LangGraph

   ```python
   agent.query(input={"messages": [
       ("user", "What is the exchange rate from US dollars to SEK today?"),
   ]})
   ```

   ### LangChain

   ```python
   agent.query(
       input="What is the exchange rate from US dollars to SEK today?"
   )
   ```

   ### AG2

   ```python
   agent.query(
       input="What is the exchange rate from US dollars to SEK today?"
   )
   ```

   ### LlamaIndex

   > **预览**
   >
   >
   >
   >
   > 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
   >
   >  非正式版功能“按原样”提供，可能只能获得有限的支持。
   >
   >  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

   ```python
   agent.query(
       input="What is the exchange rate from US dollars to SEK today?"
   )
   ```

## 部署代理

通过在 Agent Platform 中创建 [`reasoningEngine`](../../reference/rest/v1/projects.locations.reasoningEngines.md) 资源来部署智能体：

### LangGraph

```python
remote_agent = client.agent_engines.create(
    agent,
    config={
        "display_name": "LangGraph currency exchange agent",
        "requirements": ["google-cloud-aiplatform[agent_engines,langchain]"],
        "identity_type": types.IdentityType.AGENT_IDENTITY,
    },
)
```

### LangChain

```python
remote_agent = client.agent_engines.create(
    agent,
    config={
        "display_name": "LangChain currency exchange agent",
        "requirements": ["google-cloud-aiplatform[agent_engines,langchain]"],
        "identity_type": types.IdentityType.AGENT_IDENTITY,
    },
)
```

### AG2

```python
remote_agent = client.agent_engines.create(
    agent,
    config={
        "display_name": "AG2 currency exchange agent",
        "requirements": ["google-cloud-aiplatform[agent_engines,ag2]"],
        "identity_type": types.IdentityType.AGENT_IDENTITY,
    },
)
```

### LlamaIndex

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

```python
remote_agent = client.agent_engines.create(
    agent,
    config={
        "display_name": "LlamaIndex currency exchange agent",
        "requirements": ["google-cloud-aiplatform[agent_engines,llama_index]"],
        "identity_type": types.IdentityType.AGENT_IDENTITY,
    },
)
```

## 使用代理

通过发送查询来测试部署的智能体：

### LangGraph

```python
remote_agent.query(input={"messages": [
    ("user", "What is the exchange rate from US dollars to SEK today?"),
]})
```

### LangChain

```python
remote_agent.query(
    input="What is the exchange rate from US dollars to SEK today?"
)
```

### AG2

```python
remote_agent.query(
    input="What is the exchange rate from US dollars to SEK today?"
)
```

### LlamaIndex

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

```python
remote_agent.query(
    input="What is the exchange rate from US dollars to SEK today?"
)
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
