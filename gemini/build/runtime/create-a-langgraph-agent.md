---
title: "创建 LangGraph 代理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langgraph-agent?hl=zh-cn
---

借助 Agent Runtime，您可以使用特定于框架的 LangGraph 模板开发和部署智能体。通过在 `Agent Platform SDK` 中使用 `LanggraphAgent` 类，您可以创建执行复杂任务并与外部工具集成的智能体。

本文档介绍了如何开发 LangGraph 智能体，包括定义模型、为其配备执行检索汇率等操作的工具，以及自定义编排流程。

如需详细了解如何管理已部署的代理，请参阅[管理已部署的代理](../../scale/runtime/manage-deployed-agents.md)。

## 准备工作

请确保按照[设置环境](setup.md)中的步骤设置您的环境。

## 第 1 步：定义和配置模型

指定要使用的模型：

```python
model = "gemini-3.5-flash"
```

可选：配置模型的安全设置。如需详细了解可用于 Gemini 中安全设置的选项，请参阅[配置安全属性](../../models/capabilities/configure-safety-filters.md)。
以下示例展示了如何配置安全设置：

```python
from langchain_google_vertexai import HarmBlockThreshold, HarmCategory

safety_settings = {
    HarmCategory.HARM_CATEGORY_UNSPECIFIED: HarmBlockThreshold.BLOCK_NONE,
    HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
    HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_ONLY_HIGH,
    HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
    HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_NONE,
}
```

可选：按以下方式指定[模型参数](../../models/capabilities/image-understanding.md#set_model_parameters)：

```python
model_kwargs = {
    # temperature (float): The sampling temperature controls the degree of
    # randomness in token selection.
    "temperature": 0.28,
    # max_output_tokens (int): The token limit determines the maximum amount of
    # text output from one prompt.
    "max_output_tokens": 1000,
    # top_p (float): Tokens are selected from most probable to least until
    # the sum of their probabilities equals the top-p value.
    "top_p": 0.95,
    # top_k (int): The next token is selected from among the top-k most
    # probable tokens. This is not supported by all model versions. See
    # https://cloud.google.com/vertex-ai/generative-ai/docs/multimodal/image-understanding#valid_parameter_values
    # for details.
    "top_k": None,
    # safety_settings (Dict[HarmCategory, HarmBlockThreshold]): The safety
    # settings to use for generating content.
    # (you must create your safety settings using the previous step first).
    "safety_settings": safety_settings,
}
```

使用模型配置创建 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn)：

```python
from vertexai import agent_engines

agent = agent_engines.LanggraphAgent(
    model=model,                # Required.
    model_kwargs=model_kwargs,  # Optional.
)
```

如果您在交互式环境（例如终端或 Colab 笔记本）中运行，则可以运行查询作为中间测试步骤：

```python
response = agent.query(input={"messages": [
    ("user", "What is the exchange rate from US dollars to SEK today?"),
]})

print(response)
```

响应是类似于以下示例的 Python 字典：

```python
{
  'messages': [{
    'id': ['langchain', 'schema', 'messages', 'HumanMessage'],
    'kwargs': {
      'content': 'What is the exchange rate from US dollars to Swedish currency?',
      'id': '5473dd25-d796-42ad-a690-45bc49a64bec',
      'type': 'human',
    },
    'lc': 1,
    'type': 'constructor',
  }, {
    'id': ['langchain', 'schema', 'messages', 'AIMessage'],
    'kwargs': {
      'content': """
        I do not have access to real-time information, including currency exchange rates.

        To get the most up-to-date exchange rate from US dollars to Swedish currency (SEK),
        I recommend checking a reliable online currency converter like: ...

        These websites will provide you with the current exchange rate and allow you to
        convert specific amounts.""",
      'id': 'run-c42f9940-8ba8-42f1-a625-3aa0780c9e87-0',
      ...
      'usage_metadata': {
        'input_tokens': 12,
        'output_tokens': 145,
        'total_tokens': 157,
      },
    },
    'lc': 1,
    'type': 'constructor',
  }],
}
```

> **注意：**该响应表明代理无法提供汇率。代理[配备汇率工具](../../index.md#define-function)时，会执行[函数调用](../../models/tools/function-calling.md)，以使用该工具并提供更好的响应。

### 可选：高级自定义

[`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 模板默认使用 [`ChatVertexAI`](https://python.langchain.com/v0.2/docs/integrations/chat/google_vertex_ai_palm/)，因为它提供对 Google Cloud中所有可用基础模型的访问权限。如需使用无法通过 `ChatVertexAI` 获取的模型，您可以使用具有以下签名的 Python 函数指定 `model_builder=` 参数：

```python
from typing import Optional

def model_builder(
    *,
    model_name: str,                      # Required. The name of the model
    model_kwargs: Optional[dict] = None,  # Optional. The model keyword arguments.
    **kwargs,                             # Optional. The remaining keyword arguments to be ignored.
):
```

如需查看 LangChain 中支持的聊天模型及其功能的列表，请参阅[聊天模型](https://python.langchain.com/v0.2/docs/integrations/chat/)。
`model=` 和 `model_kwargs=` 支持的值集特定于每个聊天模型，因此您必须参阅相应文档以了解详情。

### ChatVertexAI

默认安装

举例来说，如果您省略 `model_builder` 参数，则系统会在 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 中使用它

```python
from vertexai import agent_engines

agent = agent_engines.LanggraphAgent(
    model=model,                # Required.
    model_kwargs=model_kwargs,  # Optional.
)
```

### ChatAnthropic

首先，按照其[文档](https://python.langchain.com/v0.2/docs/integrations/chat/anthropic/)设置账号并安装软件包。

接下来，定义用于返回 `ChatAnthropic` 的 `model_builder`：

```python
def model_builder(*, model_name: str, model_kwargs = None, **kwargs):
    from langchain_anthropic import ChatAnthropic
    return ChatAnthropic(model_name=model_name, **model_kwargs)
```

最后，在 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 中使用它，代码如下：

```python
from vertexai import agent_engines

agent = agent_engines.LanggraphAgent(
    model="claude-3-opus-20240229",                       # Required.
    model_builder=model_builder,                          # Required.
    model_kwargs={
        "api_key": "ANTHROPIC_API_KEY",  # Required.
        "temperature": 0.28,                              # Optional.
        "max_tokens": 1000,                               # Optional.
    },
)
```

### ChatOpenAI

您可以将 `ChatOpenAI` 与 Gemini 的 [ChatCompletions API](https://docs.ag2.ai/latest/docs/user-guide/models/google-vertexai/#use-gemini-via-the-openai-library-in-ag2) 结合使用。

首先，按照其[文档](https://python.langchain.com/v0.2/docs/integrations/chat/openai/)安装软件包。

接下来，定义用于返回 `ChatOpenAI` 的 `model_builder`：

```python
def model_builder(
    *,
    model_name: str,
    model_kwargs = None,
    project: str,   # Specified via vertexai.init
    location: str,  # Specified via vertexai.init
    **kwargs,
):
    import google.auth
    from langchain_openai import ChatOpenAI

    # Note: the credential lives for 1 hour by default.
    # After expiration, it must be refreshed.
    creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
    auth_req = google.auth.transport.requests.Request()
    creds.refresh(auth_req)

    if model_kwargs is None:
        model_kwargs = {}

    endpoint = f"https://{location}-aiplatform.googleapis.com"
    base_url = f'{endpoint}/v1beta1/projects/{project}/locations/{location}/endpoints/openapi'

    return ChatOpenAI(
        model=model_name,
        base_url=base_url,
        api_key=creds.token,
        **model_kwargs,
    )
```

最后，在 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 中使用它，代码如下：

```python
from vertexai import agent_engines

agent = agent_engines.LanggraphAgent(
    model="google/gemini-3.5-flash",  # Or "meta/llama3-405b-instruct-maas"
    model_builder=model_builder,        # Required.
    model_kwargs={
        "temperature": 0,               # Optional.
        "max_retries": 2,               # Optional.
    },
)
```

## 第 2 步：定义和使用工具

定义模型后，下一步是定义模型用于推理的工具。这里的工具可以是 [LangChain 工具](https://python.langchain.com/docs/concepts/tools/)，也可以是 Python 函数。您还可以[将定义的 Python 函数转换为 LangChain 工具](https://python.langchain.com/docs/how_to/custom_tools/)。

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

如需在 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 内使用该工具，您需要将其添加到 `tools=` 参数下的工具列表中：

```python
from vertexai import agent_engines

agent = agent_engines.LanggraphAgent(
    model=model,                # Required.
    tools=[get_exchange_rate],  # Optional.
    model_kwargs=model_kwargs,  # Optional.
)
```

您可以通过对智能体执行测试查询在本地测试该智能体。运行以下命令，使用美元和瑞典克朗在本地测试代理：

```python
response = agent.query(input={"messages": [
    ("user", "What is the exchange rate from US dollars to Swedish currency?"),
]})
```

响应是一个类似于以下内容的字典：

```python
{"input": "What is the exchange rate from US dollars to Swedish currency?",
 "output": "For 1 US dollar you will get 10.7345 Swedish Krona."}
```

### 可选：多种工具

[`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 的工具可以通过其他方式定义和实例化。

### 接地工具

首先，导入 `generate_models` 软件包并创建工具

```python
from vertexai.generative_models import grounding, Tool

grounded_search_tool = Tool.from_google_search_retrieval(
    grounding.GoogleSearchRetrieval()
)
```

接下来，在 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 内使用该工具：

```python
from vertexai import agent_engines

agent = agent_engines.LanggraphAgent(
    model=model,
    tools=[grounded_search_tool],
)
response = agent.query(input={"messages": [
    ("user", "When is the next total solar eclipse in US?"),
]})
print(response)
```

响应是一个类似于以下内容的字典：

```python
{"input": "When is the next total solar eclipse in US?",
 "output": """The next total solar eclipse in the U.S. will be on August 23, 2044.
 This eclipse will be visible from three states: Montana, North Dakota, and
 South Dakota. The path of totality will begin in Greenland, travel through
 Canada, and end around sunset in the United States."""}
```

如需了解详情，请参阅[接地](../../models/grounding/overview.md)。

### LangChain 工具

首先，安装定义该工具的软件包。

```bash
pip install langchain-google-community
```

接下来，导入软件包并创建工具。

```python
from langchain_google_community import VertexAISearchRetriever
from langchain.tools.retriever import create_retriever_tool

retriever = VertexAISearchRetriever(
    project_id="PROJECT_ID",
    data_store_id="DATA_STORE_ID",
    location_id="DATA_STORE_LOCATION_ID",
    engine_data_type=1,
    max_documents=10,
)
movie_search_tool = create_retriever_tool(
    retriever=retriever,
    name="search_movies",
    description="Searches information about movies.",
)
```

最后，在 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 内使用该工具：

```python
from vertexai import agent_engines

agent = agent_engines.LanggraphAgent(
    model=model,
    tools=[movie_search_tool],
)
response = agent.query(input={"messages": [
    ("user", "List some sci-fi movies from the 1990s"),
]})

print(response)
```

它应该会返回如下所示的响应：

```python
{"input": "List some sci-fi movies from the 1990s",
 "output": """Here are some sci-fi movies from the 1990s:
    * The Matrix (1999): A computer hacker learns from mysterious rebels about the true nature of his reality and his role in the war against its controllers.
    * Star Wars: Episode I - The Phantom Menace (1999): Two Jedi Knights escape a hostile blockade to find a queen and her protector, and come across a young boy [...]
    * Men in Black (1997): A police officer joins a secret organization that monitors extraterrestrial interactions on Earth.
    [...]
 """}
```

如需查看完整示例，请访问[笔记本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/tutorial_vertex_ai_search_rag_agent.ipynb)。

如需查看 LangChain 中提供的工具的更多示例，请访问 [Google 工具](https://python.langchain.com/v0.2/docs/integrations/platforms/google/#tools)。

### Agent Platform 扩展程序

首先，导入扩展程序软件包并创建工具

```python
from typing import Optional

def generate_and_execute_code(
    query: str,
    files: Optional[list[str]] = None,
    file_gcs_uris: Optional[list[str]] = None,
) -> str:
    """Get the results of a natural language query by generating and executing
    a code snippet.

    Example queries: "Find the max in [1, 2, 5]" or "Plot average sales by
    year (from data.csv)". Only one of `file_gcs_uris` and `files` field
    should be provided.

    Args:
        query:
            The natural language query to generate and execute.
        file_gcs_uris:
            Optional. URIs of input files to use when executing the code
            snippet. For example, ["gs://input-bucket/data.csv"].
        files:
            Optional. Input files to use when executing the generated code.
            If specified, the file contents are expected be base64-encoded.
            For example: [{"name": "data.csv", "contents": "aXRlbTEsaXRlbTI="}].
    Returns:
        The results of the query.
    """
    operation_params = {"query": query}
    if files:
        operation_params["files"] = files
    if file_gcs_uris:
        operation_params["file_gcs_uris"] = file_gcs_uris

    from vertexai.preview import extensions

    # If you have an existing extension instance, you can get it here
    # i.e. code_interpreter = extensions.Extension(resource_name).
    code_interpreter = extensions.Extension.from_hub("code_interpreter")
    return extensions.Extension.from_hub("code_interpreter").execute(
        operation_id="generate_and_execute",
        operation_params=operation_params,
    )
```

接下来，在 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 内使用该工具：

```python
from vertexai import agent_engines

agent = agent_engines.LanggraphAgent(
    model=model,
    tools=[generate_and_execute_code],
)
response = agent.query(input={"messages": [("user", """
    Using the data below, construct a bar chart that includes only the height values with different colors for the bars:

    tree_heights_prices = {
      \"Pine\": {\"height\": 100, \"price\": 100},
      \"Oak\": {\"height\": 65, \"price\": 135},
      \"Birch\": {\"height\": 45, \"price\": 80},
      \"Redwood\": {\"height\": 200, \"price\": 200},
      \"Fir\": {\"height\": 180, \"price\": 162},
    }
""")]})

print(response)
```

它应该会返回如下所示的响应：

```python
{"input": """Using the data below, construct a bar chart that includes only the height values with different colors for the bars:

 tree_heights_prices = {
    \"Pine\": {\"height\": 100, \"price\": 100},
    \"Oak\": {\"height\": 65, \"price\": 135},
    \"Birch\": {\"height\": 45, \"price\": 80},
    \"Redwood\": {\"height\": 200, \"price\": 200},
    \"Fir\": {\"height\": 180, \"price\": 162},
 }
 """,
 "output": """Here's the generated bar chart:
 ```python
 import matplotlib.pyplot as plt

 tree_heights_prices = {
    "Pine": {"height": 100, "price": 100},
    "Oak": {"height": 65, "price": 135},
    "Birch": {"height": 45, "price": 80},
    "Redwood": {"height": 200, "price": 200},
    "Fir": {"height": 180, "price": 162},
 }

 heights = [tree["height"] for tree in tree_heights_prices.values()]
 names = list(tree_heights_prices.keys())

 plt.bar(names, heights, color=['red', 'green', 'blue', 'purple', 'orange'])
 plt.xlabel('Tree Species')
 plt.ylabel('Height')
 plt.title('Tree Heights')
 plt.show()
 ```
 """}
```

如需让所部署的智能体访问代码解释器扩展程序，您必须向 AI 平台推理引擎服务代理服务账号添加 Agent Platform User 用户角色 (`roles/aiplatform.user`)。如需了解详情，请参阅[管理访问权限](../../scale/runtime/manage-agent-access.md#roles)。

您可以使用在 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 中创建的所有工具（或部分工具）：

```python
from vertexai import agent_engines

agent = agent_engines.LanggraphAgent(
    model=model,
    tools=[
        get_exchange_rate,         # Optional (Python function)
        grounded_search_tool,      # Optional (Grounding Tool)
        movie_search_tool,         # Optional (Langchain Tool)
        generate_and_execute_code, # Optional (Vertex Extension)
    ],
)

response = agent.query(input={"messages": [
    ("user", "List some sci-fi movies from the 1990s"),
]})

print(response)
```

### 可选：工具配置

借助 Gemini，您可以对工具使用施加限制。例如，您可以强制模型仅生成函数调用（“强制函数调用”），而不是允许模型生成自然语言回答。

```python
from vertexai import agent_engines
from vertexai.preview.generative_models import ToolConfig

agent = agent_engines.LanggraphAgent(
    model="gemini-3.5-flash",
    tools=[search_arxiv, get_exchange_rate],
    model_tool_kwargs={
        "tool_config": {  # Specify the tool configuration here.
            "function_calling_config": {
                "mode": ToolConfig.FunctionCallingConfig.Mode.ANY,
                "allowed_function_names": ["search_arxiv", "get_exchange_rate"],
            },
        },
    },
)

response = agent.query(input={"messages": [
    ("user", "Explain the Schrodinger equation in a few sentences"),
]})

print(response)
```

如需了解详情，请访问[工具配置](../../models/tools/function-calling.md#tool-config)。

## 第 3 步：存储检查点

如需跟踪聊天消息并将其附加到数据库，请定义 `checkpointer_builder` 函数，并在创建代理时传入该函数。

### 设置数据库

首先，安装并使用相关软件包来设置您选择的数据库（例如 AlloyDB for PostgreSQL 或 Cloud SQL for PostgreSQL）：

- [AlloyDB for PostgreSQL](https://github.com/googleapis/langchain-google-alloydb-pg-python/blob/main/docs/langgraph_checkpoint.ipynb)
- [Cloud SQL for PostgreSQL](https://github.com/googleapis/langchain-google-cloud-sql-pg-python/blob/main/docs/langgraph_checkpoint.ipynb)

接下来，按如下方式定义 `checkpointer_builder` 函数：

### Cloud SQL for PostgreSQL

```python
checkpointer_kwargs = {
    "project_id": "PROJECT_ID",
    "region": "REGION",
    "instance": "INSTANCE",
    "database": "DATABASE",
}

def checkpointer_builder(**kwargs):
    from langchain_google_cloud_sql_pg import (
        PostgresEngine,
        PostgresSaver,
    )
    engine = PostgresEngine.from_instance(**kwargs)
    engine.init_checkpoint_table()

    return PostgresSaver.create_sync(engine)
```

### AlloyDB for PostgreSQL

```python
checkpointer_kwargs = {
    "project_id": "PROJECT_ID",
    "region": "REGION",
    "instance": "INSTANCE",
    "database": "DATABASE",
    "cluster": "CLUSTER",
}

def checkpointer_builder(**kwargs):
    from langchain_google_alloydb_pg import (
        AlloyDBEngine,
        AlloyDBSaver,
    )
    from google.cloud.alloydb.connector import IPTypes

    engine = AlloyDBEngine.from_instance(
        ip_type=IPTypes.PUBLIC,
        **kwargs,
    )
    engine.init_checkpoint_table()

    return AlloyDBSaver.create_sync(engine)
```

最后，创建代理并将其作为 `checkpointer_builder` 传入：

```python
from vertexai import agent_engines

agent = agent_engines.LanggraphAgent(
    model=model,
    checkpointer_kwargs=checkpointer_kwargs,    # <- new
    checkpointer_builder=checkpointer_builder,  # <- new
)
```

查询代理时，请确保指定 `thread_id`，以便代理可保留过往问题和答案的“记忆”：

```python
response = agent.query(
    input={"messages": [
        ("user", "What is the exchange rate from US dollars to Swedish currency?")
    ]},
    config={"configurable": {"thread_id": "THREAD_ID"}},
)

print(response)
```

您可以检查后续查询是否会保留会话记忆内容：

```python
response = agent.query(
    input={"messages": [("user", "How much is 100 USD?")]},
    config={"configurable": {"thread_id": "THREAD_ID"}},
)

print(response)
```

## 第 4 步：自定义提示模板

提示模板有助于将用户输入转换为适用于模型的指令，用于指导模型进行回答，帮助模型理解上下文并生成相关且连贯的基于语言的输出。如需了解详情，请访问 [ChatPromptTemplates](https://python.langchain.com/v0.2/docs/concepts/#chatprompttemplates)。

默认提示模板按顺序分为多个部分。

| 部分 | 说明 |
| --- | --- |
| 可选：系统指令 | 有关将应用于所有查询的代理的说明。 |
| 可选：Chat 记录 | 与过去会话的聊天记录对应的消息。 |
| 用户输入 | 需要代理响应的用户查询。 |
| 代理暂存器 | 代理在使用工具和执行推理来为用户编制回答时创建的消息（例如通过函数调用）。 |

如果您在创建代理时未指定自己的提示模板，系统会生成默认提示模板，完整内容如下所示：

```python
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents.format_scratchpad.tools import format_to_tool_messages

prompt_template = {
    "user_input": lambda x: x["input"],
    "history": lambda x: x["history"],
    "agent_scratchpad": lambda x: format_to_tool_messages(x["intermediate_steps"]),
} | ChatPromptTemplate.from_messages([
    ("system", "{system_instruction}"),
    ("placeholder", "{history}"),
    ("user", "{user_input}"),
    ("placeholder", "{agent_scratchpad}"),
])
```

在以下示例中实例化代理时，您会隐式使用完整的提示模板：

```python
from vertexai import agent_engines

system_instruction = "I help look up the rate between currencies"

agent = agent_engines.LanggraphAgent(
    model=model,
    system_instruction=system_instruction,
    checkpointer_kwargs=checkpointer_kwargs,
    checkpointer_builder=checkpointer_builder,
    tools=[get_exchange_rate],
)
```

您可以使用自己的提示模板替换默认提示模板，并在构建代理时使用该模板，例如：

```python
from vertexai import agent_engines

custom_prompt_template = {
    "user_input": lambda x: x["input"],
    "history": lambda x: x["history"],
    "agent_scratchpad": lambda x: format_to_tool_messages(x["intermediate_steps"]),
} | ChatPromptTemplate.from_messages([
    ("placeholder", "{history}"),
    ("user", "{user_input}"),
    ("placeholder", "{agent_scratchpad}"),
])

agent = agent_engines.LanggraphAgent(
    model=model,
    prompt=custom_prompt_template,
    checkpointer_kwargs=checkpointer_kwargs,
    checkpointer_builder=checkpointer_builder,
    tools=[get_exchange_rate],
)

response = agent.query(
    input={"messages": [
        ("user", "What is the exchange rate from US dollars to Swedish currency?"),
    ]},
    config={"configurable": {"thread_id": "THREAD_ID"}},
)

print(response)
```

## 第 5 步：自定义编排

所有 LangChain 组件都实现了[可运行对象接口](https://python.langchain.com/v0.2/docs/concepts/#runnable-interface)，该接口为编排提供了输入和输出架构。[`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 类需要构建一个可运行对象才能响应查询。默认情况下，[`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 将使用 langgraph 中的预构建 react 代理实现来构建此类可运行对象。

如果您打算执行以下操作，则可能需要自定义编排：(i) 实现执行一组确定性步骤（而不是执行开放式推理）的代理，或者 (ii) 以 ReAct 类似方式提示代理为每个步骤添加注解，说明执行该步骤的原因。为此，您必须在创建 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 时替换默认可运行对象，方法是使用具有以下签名的 Python 函数指定 `runnable_builder=` 参数：

```python
from typing import Optional
from langchain_core.language_models import BaseLanguageModel

def runnable_builder(
    model: BaseLanguageModel,
    *,
    system_instruction: Optional[str] = None,
    prompt: Optional["RunnableSerializable"] = None,
    tools: Optional[Sequence["_ToolLike"]] = None,
    checkpointer: Optional[Any] = None,
    runnable_kwargs: Optional[Mapping[str, Any]] = None,
    **kwargs,
):
```

其中

- `model` 对应于从 `model_builder` 返回的聊天模型（请参阅[定义和配置模型](../../index.md#custom-model)）；
- `tools` 对应于要使用的工具和配置（请参阅[定义和使用工具](../../index.md#define-function)）；
- `checkpointer` 对应于用于存储检查点的数据库（请参阅[存储检查点](../../index.md#store-checkpoints)）；
- `system_instruction` 和 `prompt` 对应于提示配置（请参阅[自定义提示模板](../../index.md#prompt-template)）；
- `runnable_kwargs` 是您可以用于自定义要构建的可运行对象的关键字参数。

这为您提供了不同的选项来自定义编排逻辑。

### ChatModel

在最简单的情况下，若要创建不带编排功能的智能体，您可以替换 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 的 `runnable_builder`，让它直接返回 `model`。

```python
from vertexai import agent_engines
from langchain_core.language_models import BaseLanguageModel

def llm_builder(model: BaseLanguageModel, **kwargs):
    return model

agent = agent_engines.LanggraphAgent(
    model=model,
    runnable_builder=llm_builder,
)
```

### ReAct

若要使用基于您自己的 `prompt`（请参阅[自定义提示模板](../../index.md#prompt-template)）的 ReAct 智能体来替换默认的[工具调用行为](https://python.langchain.com/v0.1/docs/modules/model_io/chat/function_calling/)，您需要替换 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 的 `runnable_builder`。

```python
from typing import Sequence
from langchain_core.language_models import BaseLanguageModel
from langchain_core.prompts import BasePromptTemplate
from langchain_core.tools import BaseTool
from langchain import hub

from vertexai import agent_engines

def react_builder(
    model: BaseLanguageModel,
    *,
    tools: Sequence[BaseTool],
    prompt: BasePromptTemplate,
    agent_executor_kwargs = None,
    **kwargs,
):
    from langchain.agents.react.agent import create_react_agent
    from langchain.agents import AgentExecutor

    agent = create_react_agent(model, tools, prompt)
    return AgentExecutor(agent=agent, tools=tools, **agent_executor_kwargs)

agent = agent_engines.LanggraphAgent(
    model=model,
    tools=[get_exchange_rate],
    prompt=hub.pull("hwchase17/react"),
    agent_executor_kwargs={"verbose": True}, # Optional. For illustration.
    runnable_builder=react_builder,
)
```

### LCEL 语法

如需使用 LangChain 表达式语言 (LCEL) 构建以下图表，请执行以下操作

```
   Input
   /   \
 Pros  Cons
   \   /
  Summary
```

您需要替换 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 的 `runnable_builder`：

```python
from vertexai import agent_engines

def lcel_builder(*, model, **kwargs):
    from operator import itemgetter
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.runnables import RunnablePassthrough
    from langchain_core.output_parsers import StrOutputParser

    output_parser = StrOutputParser()

    planner = ChatPromptTemplate.from_template(
        "Generate an argument about: {input}"
    ) | model | output_parser | {"argument": RunnablePassthrough()}

    pros = ChatPromptTemplate.from_template(
        "List the positive aspects of {argument}"
    ) | model | output_parser

    cons = ChatPromptTemplate.from_template(
        "List the negative aspects of {argument}"
    ) | model | output_parser

    final_responder = ChatPromptTemplate.from_template(
        "Argument:{argument}\nPros:\n{pros}\n\nCons:\n{cons}\n"
        "Generate a final response given the critique",
    ) | model | output_parser

    return planner | {
        "pros": pros,
        "cons": cons,
        "argument": itemgetter("argument"),
    } | final_responder

agent = agent_engines.LanggraphAgent(
    model=model,
    runnable_builder=lcel_builder,
)
```

### LangGraph

如需使用 [LangGraph](https://langchain-ai.github.io/langgraph/) 构建以下图表，

```
   Input
   /   \
 Pros  Cons
   \   /
  Summary
```

您需要替换 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LanggraphAgent?hl=zh-cn) 的 `runnable_builder`：

```python
from vertexai import agent_engines

def langgraph_builder(*, model, **kwargs):
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    from langgraph.graph import END, MessageGraph

    output_parser = StrOutputParser()

    planner = ChatPromptTemplate.from_template(
        "Generate an argument about: {input}"
    ) | model | output_parser

    pros = ChatPromptTemplate.from_template(
        "List the positive aspects of {input}"
    ) | model | output_parser

    cons = ChatPromptTemplate.from_template(
        "List the negative aspects of {input}"
    ) | model | output_parser

    summary = ChatPromptTemplate.from_template(
        "Input:{input}\nGenerate a final response given the critique",
    ) | model | output_parser

    builder = MessageGraph()
    builder.add_node("planner", planner)
    builder.add_node("pros", pros)
    builder.add_node("cons", cons)
    builder.add_node("summary", summary)

    builder.add_edge("planner", "pros")
    builder.add_edge("planner", "cons")
    builder.add_edge("pros", "summary")
    builder.add_edge("cons", "summary")
    builder.add_edge("summary", END)
    builder.set_entry_point("planner")
    return builder.compile()

agent = agent_engines.LanggraphAgent(
    model=model,
    runnable_builder=langgraph_builder,
)

# Example query
response = agent.query(input={"role": "user", "content": "scrum methodology"})

print(response)
```

## 后续步骤

        指南

### [部署代理](../../scale/runtime/deploy-an-agent.md)

了解根据开发需求在 Agent Platform Runtime 上部署智能体的五种方式。

        指南

### [使用 LangGraph 智能体](../../scale/runtime/use-a-langgraph-agent.md)

将 LangGraph 代理与 Agent Platform Runtime 搭配使用。

        指南

### [评估智能体](../../optimize/evaluation/evaluate-agents.md)

创建和部署基本智能体，并使用 Gen AI Evaluation Service 评估该智能体

        问题排查

### [排查代理创建问题](../../troubleshooting/agent-creation.md)

了解如何解决创建自定义代理时的常见错误。

        资源

### [获取支持](../../resources/agent-support.md)

查找 Google Agent Platform 的相关资源和支持。
