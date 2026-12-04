---
title: "将 Example Store 与 Gemini 搭配使用快速入门"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/quickstart?hl=zh-cn
---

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

本教程演示了如何以迭代方式创建少样本示例，并从 Example Store 中动态检索这些示例，以修正 LLM 的行为。您需要执行以下操作：

- 创建 Example Store 实例 ([`ExampleStore`](../../index.md#create_an_example_store_instance))。
- 根据 Gemini 的回答编写示例，并将这些示例上传到 Example Store 实例。
- 从 Example Store 动态检索示例，以引导 LLM 产生预期行为。
- 清理。

## 准备工作

如需完成本教程中演示的步骤，您必须先设置项目和环境。

### 设置项目

1. 如果您选择了项目，请确保您拥有该项目的 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。

### 向 Agent Platform 进行身份验证

如需在本地开发环境中使用本页面上的 Python 示例，请安装并初始化 gcloud CLI，然后使用您的用户凭证设置应用默认凭据。

1. [安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn) Google Cloud CLI。
2. 如果您使用的是外部身份提供方 (IdP)，则必须先[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。
3. 如果您使用的是本地 shell，请为您的用户账号创建本地身份验证凭证：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用的是 Cloud Shell，则无需执行此操作。

   如果系统返回身份验证错误，并且您使用的是外部身份提供方 (IdP)，请确认您已[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。

如需了解详情，请参阅 Google Cloud 身份验证文档中的[为本地开发环境设置 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

### 导入库

1. 运行以下命令以安装适用于示例商店的 Agent Platform SDK。

   ```bash
   pip install --upgrade google-cloud-aiplatform>=1.87.0
   ```
2. 使用以下代码示例导入并初始化适用于示例商店的 SDK。

   ```python
   import vertexai
   from vertexai.preview import example_stores

   vertexai.init(
     project="PROJECT_ID",
     location="LOCATION"
   )
   ```

   替换以下内容：

  - `PROJECT_ID`：您的项目 ID。
  - `LOCATION`：您的区域。 仅支持 `us-central1`。

## 创建 Example Store 实例

使用以下代码示例创建使用 `text-embedding-005` 嵌入模型的 Example Store 实例。

```python
example_store = example_stores.ExampleStore.create(
    example_store_config=example_stores.ExampleStoreConfig(
        vertex_embedding_model="text-embedding-005"
    )
)
```

请注意，创建 Example Store 需要几分钟时间。

如需详细了解如何创建或重复使用 Example Store 实例，请参阅[创建 Example Store 实例](create-examplestore.md)。

## 将示例上传到 Example Store 实例

执行以下步骤，以编写示例并上传到 Example Store 实例。每个请求最多可以上传 5 个示例。

1. 定义 `get_current_weather` 函数工具。您在后续步骤中创建的示例将指导模型了解何时调用此函数以及要向其传递哪些参数。

   如需详细了解示例如何提高函数调用性能并改进模型回答，请参阅[使用示例来提高函数调用性能](upload-examples.md#improve-function-calling)。如需详细了解如何创建函数调用应用，请参阅[函数调用简介](../../models/tools/function-calling.md)。

   ```python
   from google.genai import types as genai_types

   get_current_weather_func = genai_types.FunctionDeclaration(
     name="get_current_weather",
     description="Get the current weather in a given location",
     parameters={
       "type": "object",
       "properties": {
         "location": {
           "type": "string",
           "description": "The city name of the location for which to get the weather."
         }
       },
     },
   )
   ```
2. 向 Gemini 发送请求，以使用 `get_current_weather` 函数生成内容。

   请参阅为生成式 AI SDK [创建客户端](https://googleapis.github.io/python-genai/#create-a-client)。

   ```python
   from google import genai

   client = genai.Client(
       http_options=genai_types.HttpOptions(api_version="v1"),
       vertexai=True,
       project="PROJECT_ID",
       location="LOCATION")

   user_content = genai_types.Content(
     role="user",
     parts=[genai_types.Part(text="What is the weather like in Boston?")],
   )
   response = client.models.generate_content(
     model="gemini-3.5-flash",
     user_content,
     config=genai_types.GenerateContentConfig(
       tools=[
         genai_types.Tool(function_declarations=[get_current_weather_func])]
     )
   )
   ```
3. 执行以下任一操作，以创建并上传示例。

  - 如果 LLM 的回答展示了预期行为，请使用以下代码示例根据回答编写示例，并将其上传到 Example Store。

    ```python
    function_response = genai_types.Content(
      parts=[
        genai_types.Part(
          function_response={
            "name": "get_current_weather",
            "response": {
              "location": "New York, NY", "temperature": 38,
              "description": "Partly Cloudy",
              "icon": "partly-cloudy", "humidity": 65,
              "wind": { "speed": 10, "direction": "NW" }
            }
          }
        )
      ]
    )
    final_model_response = genai_types.Content(
      role="model",
      parts=[genai_types.Part(text="The weather in NYC is 38 degrees and partly cloudy.")],
    )
    example = {
      "contents_example": {
        "contents": [user_content.to_json_dict()],
        "expected_contents": [
          {"content": response.candidates[0].content.to_json_dict()},
          {"content": function_response.to_json_dict()},
          {"content": final_model_response.to_json_dict()},
        ],
      },
      "search_key": user_content.parts[0].text,
    }
    example_store.upsert_examples(examples=[example])
    ```
  - 或者，如果回答未涵盖您预期的所有函数或结果，或者您发现模型在推理方面存在困难，请使用以下代码示例来编写回答，以修正模型行为。

    ```python
    expected_function_call = genai_types.Content(
      parts=[
        genai_types.Part(
          function_call={
            "name": "get_current_weather",
            "args": {"location": "New York, NY"}
          }
        )
      ]
    )
    function_response = genai_types.Content(
      parts=[
        genai_types.Part(
          function_response={
            "name": "get_current_weather",
            "response": {
              "location": "New York, NY", "temperature": 38,
              "description": "Partly Cloudy",
              "icon": "partly-cloudy", "humidity": 65,
              "wind": { "speed": 10, "direction": "NW" }
            }
          }
        )
      ]
    )
    final_model_response = genai_types.Content(
      role="model",
      parts=[genai_types.Part(text="The weather in NYC is 38 degrees and partly cloudy.")],
    )
    example = {
      "contents_example": {
        "contents": [user_content.to_json_dict()],
        "expected_contents": [
          {"content": expected_function_call.to_json_dict()},
          {"content": function_response.to_json_dict()},
          {"content": final_model_response.to_json_dict()},
        ],
      },
      "search_key": user_content.parts[0].text,
    }
    example_store.upsert_examples(examples=[example])
    ```

4. 根据需要重复第 2 步和第 3 步，以编写并上传多个示例。如果模型展示了意外行为，或者上传的示例未涵盖您预期的所有函数、结果或推理，您可以上传更多示例。如需详细了解何时需要上传更多示例，请参阅[上传示例](upload-examples.md)。

## 使用 Gemini 检索和使用示例

根据示例与提示的相似度搜索示例。您随后可以在提示中添加这些示例，引导 LLM 产生预期行为。

### 定义辅助函数以设置示例格式

使用以下代码示例定义一个 `ExampleStorePrompt` 类和一些辅助函数，以便您可以搜索和提取示例。

```python
import abc
import jinja2
import json

from google.protobuf import json_format
# --BOILERPLATE CODE FOR FORMATTING--

EXAMPLES_PREAMBLE = """<EXAMPLES>
The following are examples of user queries and model responses using the available python libraries.

Begin few-shot
"""

EXAMPLES_POSTAMBLE = """
End few-shot

Now, try to follow these examples and complete the following conversation:
</EXAMPLES>
"""

EXAMPLE_PREAMBLE = "EXAMPLE"

TEMPLATE = """
"""

class ExampleStorePrompt:

    def __init__(
          self, template = TEMPLATE, example_preamble = EXAMPLE_PREAMBLE,
          examples_preamble = EXAMPLES_PREAMBLE,
          examples_postamble = EXAMPLES_POSTAMBLE):

        self.template = jinja2.Template(template)
        self.example_preamble = example_preamble
        self.examples_preamble = examples_preamble
        self.examples_postamble = examples_postamble

    @abc.abstractmethod
    def process_function_response(self, function_response):
        return json.dumps(function_response)

    @abc.abstractmethod
    def process_function_call(self, function_call):
        args_list = []
        for key, value in function_call.get("args", []).items():
            if isinstance(value, str):
                # Wrap strings in quotes.
                value = f'"{value}"'
            if isinstance(value, list):
                value = ', '.join(
                    f'"{item}"' if isinstance(item, str)
                    else str(item) for item in value)
                value = f"[{value}]"
            if isinstance(value, dict):
                value = json.dumps(value)
            args_list.append(f'{key}={value}')
        args = ", ".join(args_list)
        return f"```\n{function_call.get('name')}({args})\n```"

    @abc.abstractmethod
    def process_part(self, part):
        if "function_call" in part:
            return self.process_function_call(part["function_call"])
        if "text" in part:
            return part.get("text")
        if "function_response" in part:
            return self.process_function_response(part["function_response"])

    @abc.abstractmethod
    def process_content(self, content):
        response = []
        for part in content.get("parts", []):
            response.append(self.process_part(part))
        return [content.get("role"), response]

    @abc.abstractmethod
    def example_formatter(self, example: dict):
        response = []
        for content in example.get("contents", []):
            response.append(self.process_content(content))
        for content in example.get("expected_contents", []):
            content = content.get("content", {})
            response.append(self.process_content(content))
        return response

    def get_prompt(self, examples: list):
        if not examples:
          return ""
        examples = [self.example_formatter(example) for example in examples]
        return self.template.render(
            examples=examples,
            example_preamble=self.example_preamble,
            examples_preamble=self.examples_preamble,
            examples_postamble=self.examples_postamble
        )
```

### 搜索相关示例

使用以下代码示例搜索与正在进行的 LLM 对话相关的示例。然后，您可以使用[辅助函数](../../index.md#helper-functions)在提示中添加这些示例。

```python
query = "what's the fastest way to get to disney from lax"

# Search for relevant examples.
examples = example_store.search_examples(
  {"stored_contents_example_key": query}, top_k=3)

prompt = ExampleStorePrompt().get_prompt(examples.get("results", []))

model_response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="How do I get to LAX?",
    config=genai_types.GenerateContentConfig(
      system_instruction=prompt,
      tools=[
        genai_types.Tool(function_declarations=[get_current_weather_func])]
  )
)
```

## 以迭代方式提升回答质量

如需使用少样本示例改进 Gemini 的回答模式，请重复执行以下部分中的步骤：

1. [编写示例并将其上传到 Example Store 实例。](../../index.md#author)
2. [使用 Gemini 检索和使用示例](../../index.md#retrieve)

## 清理

如需清理此项目中使用的所有资源，您可以[删除用于本快速入门的 Google Cloud 项目](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#shutting_down_projects)。

否则，您可以按如下所示逐个删除在本教程中创建的资源：

1. 使用以下代码示例删除 Example Store 实例。

   ```python
   example_store.delete()
   ```
2. 删除所有本地创建的文件。

## 后续步骤

- 了解如何[创建 Example Store 实例](create-examplestore.md)。
