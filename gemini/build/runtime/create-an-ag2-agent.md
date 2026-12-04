---
title: "创建 AG2 代理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-ag2-agent?hl=zh-cn
---

借助 Agent Runtime，您可以使用框架专用的 AG2 模板（AutoGen 的社区驱动分支）开发和部署代理。通过使用 `Agent Platform SDK` 中的 `AG2Agent` 类，您可以创建执行复杂任务并与外部工具集成的智能体。

本文档介绍了如何开发 AG2 智能体，包括定义模型、添加工具和自定义编排流程。

如需详细了解如何管理已部署的代理，请参阅[管理已部署的代理](../../scale/runtime/manage-deployed-agents.md)。

如需创建 AG2 智能体，请执行以下操作：

1. [定义和配置可运行对象](../../index.md#runnable)
2. [定义和使用工具](../../index.md#define-function)
3. 可选：[自定义编排](../../index.md#orchestration)

## 准备工作

请确保按照[设置环境](setup.md)中的步骤设置您的环境。

## 第 1 步：定义和配置可运行对象

指定要使用的模型：

```python
model = "gemini-3.5-flash"
```

定义要使用的可运行对象的名称：

```python
runnable_name = "Get Exchange Rate Agent"
```

可选：配置模型：

```python
from google.cloud.aiplatform.aiplatform import initializer

llm_config = {
    "config_list": [{
        "project_id":       initializer.global_config.project,
        "location":         initializer.global_config.location,
        "model":            "gemini-3.5-flash",
        "api_type":         "google",
    }]
}
```

如需详细了解如何在 AG2 中配置模型，请参阅[模型配置深入分析](https://docs.ag2.ai/docs/user-guide/advanced-concepts/llm-configuration-deep-dive)。

可选：配置模型的安全设置。
以下示例展示了如何配置安全设置：

```python
from vertexai.generative_models import HarmBlockThreshold, HarmCategory

safety_settings = {
    HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_ONLY_HIGH,
    HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_ONLY_HIGH,
    HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_ONLY_HIGH,
    HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_ONLY_HIGH,
}

for config_item in llm_config["config_list"]:
    config_item["safety_settings"] = safety_settings
```

如需详细了解可用于 Gemini 中安全设置的选项，请参阅[配置安全属性](https://docs.ag2.ai/latest/docs/user-guide/models/google-vertexai/#configure-safety-settings-for-vertexai)。

使用模型配置创建 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent?hl=zh-cn)：

```python
from vertexai import agent_engines

agent = agent_engines.AG2Agent(
    model=model,                  # Required.
    runnable_name=runnable_name,  # Required.
    llm_config=llm_config,        # Optional.
)
```

如果您在交互式环境（例如终端或 Colab 笔记本）中运行，则可以运行查询作为中间测试步骤：

```python
response = agent.query(input="What is the exchange rate from US dollars to SEK today?", max_turns=1)

print(response)
```

响应是类似于以下示例的 Python 字典：

```python
{'chat_id': None,
 'chat_history': [{'content': 'What is the exchange rate from US dollars to Swedish currency?',
   'role': 'assistant',
   'name': 'user'},
  {'content': 'I do not have access to real-time information, including currency exchange rates. To get the most up-to-date exchange rate from US dollars to Swedish Krona (SEK), I recommend using a reliable online currency converter or checking with your bank. \n',
   'role': 'user',
   'name': 'Exchange Rate Agent'}],
 'summary': 'I do not have access to real-time information, including currency exchange rates. To get the most up-to-date exchange rate from US dollars to Swedish Krona (SEK), I recommend using a reliable online currency converter or checking with your bank. \n',
 'cost': {'usage_including_cached_inference': {'total_cost': 5.2875e-06,
   'gemini-3.5-flash': {'cost': 5.2875e-06,
    'prompt_tokens': 34,
    'completion_tokens': 62,
    'total_tokens': 96}},
  'usage_excluding_cached_inference': {'total_cost': 5.2875e-06,
   'gemini-3.5-flash': {'cost': 5.2875e-06,
    'prompt_tokens': 34,
    'completion_tokens': 62,
    'total_tokens': 96}}},
 'human_input': []}
```

> **注意：**该响应表明代理无法提供汇率。代理[配备汇率工具](../../index.md#define-function)时，会执行[函数调用](../../models/tools/function-calling.md)，以使用该工具并提供更好的响应。

### 可选：高级自定义

[`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent?hl=zh-cn) 模板默认使用 `api_type=="google"`，因为它提供对 Google Cloud中所有可用基础模型的访问权限。如需使用无法通过 `api_type=="google"` 获取的模型，您可以自定义 `llm_config` 参数。

如需查看 AG2 中支持的模型及其功能的列表，请参阅[模型提供方](https://docs.ag2.ai/docs/user-guide/models/)。`llm_config=` 支持的值集特定于每个对话模型，因此您应参阅相应文档以了解详情。

### Gemini

默认安装

举例来说，如果您省略 `llm_config` 参数，则系统会在 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent?hl=zh-cn) 中使用它

```python
from vertexai import agent_engines

agent = agent_engines.AG2Agent(
    model=model,                # Required.
    runnable_name=runnable_name # Required.
)
```

### Anthropic

首先，按照其[文档](https://docs.ag2.ai/docs/user-guide/models/anthropic)设置账号并安装软件包。

接下来，定义 `llm_config`：

```python
llm_config = {
    "config_list": [{
        "model": "claude-3-5-sonnet-20240620",            # Required.
        "api_key": "ANTHROPIC_API_KEY",  # Required.
        "api_type": "anthropic",                          # Required.
     }]
}
```

最后，在 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent?hl=zh-cn) 中使用它，代码如下：

```python
from vertexai import agent_engines

agent = agent_engines.AG2Agent(
    model="claude-3-5-sonnet-20240620",             # Required.
    runnable_name=runnable_name,                    # Required.
    llm_config=llm_config,                          # Optional.
)
```

### OpenAI

您可以将 `OpenAI` 与 Gemini 的 [ChatCompletions API](https://docs.ag2.ai/latest/docs/user-guide/models/google-vertexai/#use-gemini-via-the-openai-library-in-ag2) 结合使用。

首先，定义一个 `llm_config`：

```python
import google.auth
from google.cloud.aiplatform.aiplatform import initializer

project = initializer.global_config.project
location = initializer.global_config.location
base_url = f"https://{location}-aiplatform.googleapis.com/v1beta1/projects/{project}/locations/{location}/endpoints/openapi"

# Note: the credential lives for 1 hour by default.
# After expiration, it must be refreshed.
creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
auth_req = google.auth.transport.requests.Request()
creds.refresh(auth_req)

llm_config = {
    "config_list": [{
        "model": "google/gemini-3.5-flash",  # Required.
        "api_type": "openai",                    # Required.
        "base_url": base_url,                    # Required.
        "api_key": creds.token,                  # Required.
    }]
}
```

最后，在 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent?hl=zh-cn) 中使用它，代码如下：

```python
from vertexai import agent_engines

agent = agent_engines.AG2Agent(
    model="google/gemini-3.5-flash",  # Or "meta/llama3-405b-instruct-maas".
    runnable_name=runnable_name,          # Required.
    llm_config=llm_config,                # Optional.
)
```

## 第 2 步：定义和使用工具

定义模型后，下一步是定义模型用于推理的工具。这里的工具可以是 [AG2 工具](https://docs.ag2.ai/docs/api-reference/autogen/tools/Tool#autogen-tools-tool)，也可以是 Python 函数。

定义函数时，请务必添加能完整而清晰地描述函数的参数、函数的用途以及函数返回内容的注释。模型会使用此信息来确定要使用的函数。您还必须在本地测试函数，以确认其是否正常运行。

使用以下代码定义一个返回汇率的函数：

```python
def get_exchange_rate(
    currency_from: str = "USD",
    currency_to: str = "EUR",
    currency_date: str = "latest",
):
    """Retrieves the exchange rate between two currencies on a specified date.

    Uses the Frankfurter API (https://api.frankfurter.app/) to obtain
    exchange rate data.

    Args:
        currency_from: The base currency (3-letter currency code).
            Defaults to "USD" (US Dollar).
        currency_to: The target currency (3-letter currency code).
            Defaults to "EUR" (Euro).
        currency_date: The date for which to retrieve the exchange rate.
            Defaults to "latest" for the most recent exchange rate data.
            Can be specified in YYYY-MM-DD format for historical rates.

    Returns:
        dict: A dictionary containing the exchange rate information.
            Example: {"amount": 1.0, "base": "USD", "date": "2023-11-24",
                "rates": {"EUR": 0.95534}}
    """
    import requests
    response = requests.get(
        f"https://api.frankfurter.app/{currency_date}",
        params={"from": currency_from, "to": currency_to},
    )
    return response.json()
```

如需在代理中使用函数之前先对其进行测试，请运行以下命令：

```python
get_exchange_rate(currency_from="USD", currency_to="SEK")
```

响应应该类似以下内容：

```python
{'amount': 1.0, 'base': 'USD', 'date': '2024-02-22', 'rates': {'SEK': 10.3043}}
```

如需在 `AG2Agent` 内使用该工具，您需要将其添加到 `tools=` 参数下的工具列表中：

```python
from vertexai import agent_engines

agent = agent_engines.AG2Agent(
    model=model,                 # Required.
    runnable_name=runnable_name, # Required.
    tools=[get_exchange_rate],   # Optional.
)
```

您可以通过对智能体执行测试查询在本地测试该智能体。运行以下命令，使用美元和瑞典克朗在本地测试代理：

```python
response = agent.query(input="What is the exchange rate from US dollars to Swedish currency?", max_turns=2)
```

响应是一个类似于以下内容的字典：

```python
{'chat_id': None,
 'chat_history': [{'content': 'What is the exchange rate from US dollars to Swedish currency?',
   'role': 'assistant',
   'name': 'user'},
  {'content': '',
   'tool_calls': [{'id': '2285',
     'function': {'arguments': '{"currency_from": "USD", "currency_to": "SEK"}',
      'name': 'get_exchange_rate'},
     'type': 'function'}],
   'role': 'assistant'},
  {'content': "{'amount': 1.0, 'base': 'USD', 'date': '2025-02-27', 'rates': {'SEK': 10.6509}}",
   'tool_responses': [{'tool_call_id': '2285',
     'role': 'tool',
     'content': "{'amount': 1.0, 'base': 'USD', 'date': '2025-02-27', 'rates': {'SEK': 10.6509}}"}],
   'role': 'tool',
   'name': 'user'},
  {'content': 'The current exchange rate is 1 USD to 10.6509 SEK. \n',
   'role': 'user',
   'name': 'Get Exchange Rate Agent'},
  {'content': 'What is the exchange rate from US dollars to Swedish currency?',
   'role': 'assistant',
   'name': 'user'},
  {'content': '',
   'tool_calls': [{'id': '4270',
     'function': {'arguments': '{"currency_from": "USD", "currency_to": "SEK"}',
      'name': 'get_exchange_rate'},
     'type': 'function'}],
   'role': 'assistant'},
  {'content': "{'amount': 1.0, 'base': 'USD', 'date': '2025-02-27', 'rates': {'SEK': 10.6509}}",
   'tool_responses': [{'tool_call_id': '4270',
     'role': 'tool',
     'content': "{'amount': 1.0, 'base': 'USD', 'date': '2025-02-27', 'rates': {'SEK': 10.6509}}"}],
   'role': 'tool',
   'name': 'user'},
  {'content': 'The current exchange rate is 1 USD to 10.6509 SEK. \n',
   'role': 'user',
   'name': 'Get Exchange Rate Agent'}],
 'summary': 'The current exchange rate is 1 USD to 10.6509 SEK. \n',
 'cost': {'usage_including_cached_inference': {'total_cost': 0.0002790625,
   'gemini-3.5-flash': {'cost': 0.0002790625,
    'prompt_tokens': 757,
    'completion_tokens': 34,
    'total_tokens': 791}},
  'usage_excluding_cached_inference': {'total_cost': 0.0002790625,
   'gemini-3.5-flash': {'cost': 0.0002790625,
    'prompt_tokens': 757,
    'completion_tokens': 34,
    'total_tokens': 791}}},
 'human_input': []}
```

## 第 3 步：自定义编排

所有 AG2 代理都实现了[可对话代理接口](https://docs.ag2.ai/latest/docs/user-guide/basic-concepts/conversable-agent/)，该接口为编排提供了输入和输出架构。[`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent?hl=zh-cn) 模板需要构建一个可响应查询的可运行对象。默认情况下，[`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent?hl=zh-cn) 将通过[将模型与工具绑定](https://docs.ag2.ai/latest/docs/api-reference/autogen/ConversableAgent/)来构建此类可运行对象。

如果您打算执行以下操作，则可能需要自定义编排：(i) 实现一个[助理智能体](https://docs.ag2.ai/docs/api-reference/autogen/AssistantAgent#autogen-assistantagent)，该智能体使用模型解决任务；或 (ii) 实现一个[用户代理智能体](https://docs.ag2.ai/latest/docs/api-reference/autogen/UserProxyAgent/)，该智能体可以执行代码并向其他智能体提供反馈；或 (iii) 实现一个[推理智能体](https://docs.ag2.ai/docs/api-reference/autogen/ReasoningAgent)，该智能体使用模型和思维树推理解决任务。为此，您必须在创建 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent?hl=zh-cn) 时替换默认可运行对象，方法是使用具有以下签名的 Python 函数指定 `runnable_builder=` 参数：

```python
def runnable_builder(
    **runnable_kwargs,
):
```

这为您提供了不同的选项来自定义编排逻辑。

### 智能助手代理

在最简单的情况下，如需创建不进行编排的助理代理，您可以替换 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent?hl=zh-cn) 的 `runnable_builder`。

```python
from vertexai import agent_engines

def runnable_builder(**kwargs):
    from autogen import agentchat

    return agentchat.AssistantAgent(**kwargs)

agent = agent_engines.AG2Agent(
    model=model,
    runnable_name=runnable_name,
    runnable_builder=runnable_builder,
)
```

### 用户代理

在最简单的情况下，如需创建不进行编排的用户代理，您可以替换 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent?hl=zh-cn) 的 `runnable_builder`。

```python
from vertexai import agent_engines

def runnable_builder(**kwargs):
    from autogen import agentchat

    return agentchat.UserProxyAgent(**kwargs)

agent = agent_engines.AG2Agent(
    model=model,
    runnable_name=runnable_name,
    runnable_builder=runnable_builder,
)
```

### 推理代理

在最简单的情况下，如需创建不进行编排的推理代理，您可以替换 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent?hl=zh-cn) 的 `runnable_builder`。

```python
from vertexai import agent_engines

def runnable_builder(**kwargs):
    from autogen import agentchat

    return agentchat.ReasoningAgent(**kwargs)

agent = agent_engines.AG2Agent(
    model=model,
    runnable_name=runnable_name,
    runnable_builder=runnable_builder,
)
```

## 后续步骤

        指南

### [部署代理](../../scale/runtime/deploy-an-agent.md)

了解根据开发需求在 Agent Platform Runtime 上部署智能体的五种方式。

        指南

### [使用 AG2 代理](../../scale/runtime/use-an-ag2-agent.md)

将 AG2 代理与 Agent Platform Runtime 搭配使用。

        指南

### [评估智能体](../../optimize/evaluation/evaluate-agents.md)

创建和部署基本智能体，并使用 Gen AI Evaluation Service 评估该智能体

        问题排查

### [排查代理创建问题](../../troubleshooting/agent-creation.md)

了解如何解决创建自定义代理时的常见错误。

        资源

### [获取支持](../../resources/agent-support.md)

查找 Google Agent Platform 的相关资源和支持。
