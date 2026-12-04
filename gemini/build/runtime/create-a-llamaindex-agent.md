---
title: "创建 LlamaIndex Query Pipeline 代理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent?hl=zh-cn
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

借助 Agent Runtime，您可以使用 LlamaIndex Query Pipelines 模板开发和部署智能体。通过使用 `Agent Platform SDK` 中的 `LlamaIndexQueryPipelineAgent` 类，您可以创建专为检索增强生成 (RAG) 设计的智能体。

本文档介绍了如何开发 LlamaIndex Query Pipeline 智能体，包括定义模型、设置检索器和合成回答。

如需详细了解如何管理已部署的代理，请参阅[管理已部署的代理](../../scale/runtime/manage-deployed-agents.md)。

## 准备工作

请确保按照[设置环境](setup.md)中的步骤设置您的环境。

## 定义和配置模型

为 LlamaIndex Query Pipeline 智能体定义并配置要使用的模型：

1. 指定要使用的模型：

   ```python
   model = "gemini-3.5-flash"
   ```
2. 可选：指定[模型参数](../../models/capabilities/image-understanding.md#set_model_parameters)：

   ```python
   model_kwargs = {
       # vertexai_config (dict): By providing the region and project_id parameters,
       # you can enable model usage through Agent Platform.
       "vertexai_config": {
           "project": "PROJECT_ID",
           "location": "LOCATION"
       },
       # temperature (float): The sampling temperature controls the degree of
       # randomness in token selection.
       "temperature": 0.28,
       # context_window (int): The context window of the model.
       # If not provided, the default context window is 200000.
       "context_window": 200000,
       # max_tokens (int): Token limit determines the maximum
       # amount of text output from one prompt. If not provided,
       # the default max_tokens is 256.
       "max_tokens": 256,
   }
   ```
3. 使用以下模型配置创建 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent?hl=zh-cn)：

   ```python
   from vertexai.preview import reasoning_engines

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
       model=model,                # Required.
       model_kwargs=model_kwargs,  # Optional.
   )
   ```
4. 如果您在互动式环境（例如终端或 Colab 笔记本）中运行，可以查询智能体：

   ```python
   response = agent.query(input="What is Paul Graham's life in college?")

   print(response)
   ```

   您应该会收到类似如下所示的响应：

   ```python
   {'message': {'role': 'assistant',
     'additional_kwargs': {},
     'blocks': [{'block_type': 'text',
       'text': "Unfortunately, there's not a lot of publicly available information about Paul Graham's personal life in college. ..."}]},
     'raw': {'content': {'parts': [{'video_metadata': None,
         'thought': None,
         'code_execution_result': None,
         'executable_code': None,
         'file_data': None,
         'function_call': None,
         'function_response': None,
         'inline_data': None,
         'text': "Unfortunately, there's not a lot of publicly available information about Paul Graham's personal life in college. ..."}],
       'role': 'model'},
       'citation_metadata': None,
       'finish_message': None,
       'token_count': None,
       'avg_logprobs': -0.1468650027438327,
       'finish_reason': 'STOP',
       'grounding_metadata': None,
       'index': None,
       'logprobs_result': None,
       'safety_ratings': [{'blocked': None,
         'category': 'HARM_CATEGORY_HATE_SPEECH',
         'probability': 'NEGLIGIBLE',
         'probability_score': 0.022949219,
         'severity': 'HARM_SEVERITY_NEGLIGIBLE',
         'severity_score': 0.014038086},
       {'blocked': None,
         'category': 'HARM_CATEGORY_DANGEROUS_CONTENT',
         'probability': 'NEGLIGIBLE',
         'probability_score': 0.056640625,
         'severity': 'HARM_SEVERITY_NEGLIGIBLE',
         'severity_score': 0.029296875},
       {'blocked': None,
         'category': 'HARM_CATEGORY_HARASSMENT',
         'probability': 'NEGLIGIBLE',
         'probability_score': 0.071777344,
         'severity': 'HARM_SEVERITY_NEGLIGIBLE',
         'severity_score': 0.024047852},
       {'blocked': None,
         'category': 'HARM_CATEGORY_SEXUALLY_EXPLICIT',
         'probability': 'NEGLIGIBLE',
         'probability_score': 0.103515625,
         'severity': 'HARM_SEVERITY_NEGLIGIBLE',
         'severity_score': 0.05102539}],
       'usage_metadata': {'cached_content_token_count': None,
       'candidates_token_count': 222,
       'prompt_token_count': 10,
       'total_token_count': 232}},
     'delta': None,
     'logprobs': None,
     'additional_kwargs': {}}
   ```

> **注意：**`text` 字段中的回答表明，如果没有相关信息，智能体无法回答有关 Paul Graham 大学生活的问题。为了帮助智能体提供更明智的回答，您可以为智能体配备[检索器](../../index.md#define-retriever)。

### 可选：自定义模型

[`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent?hl=zh-cn) 模板默认使用 [`Google GenAI`](https://docs.llamaindex.ai/en/stable/examples/llm/google_genai/)，提供对 Google Cloud中所有可用基础模型的访问权限。如需使用无法通过 `Google GenAI` 获取的模型，请按照如下方式定义 `model_builder=`：

```python
from typing import Optional

def model_builder(
    *,
    model_name: str,                      # Required. The name of the model
    model_kwargs: Optional[dict] = None,  # Optional. The model keyword arguments.
    **kwargs,                             # Optional. The remaining keyword arguments to be ignored.
):
```

如需查看 `LlamaIndexQueryPipeline` 中支持的聊天模型及其功能的列表，请参阅[可用的 LLM 集成](https://docs.llamaindex.ai/en/stable/module_guides/models/llms/modules/)。每种聊天模型都使用自己的一组支持的值 `model=` 和 `model_kwargs=`。

### Google GenAI

当您[设置环境](../../index.md#before-you-begin)时，系统会默认安装 Google GenAI，并且当您省略 `model_builder` 时，系统会在 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent?hl=zh-cn) 中自动使用 Google GenAI。

```python
from vertexai.preview import reasoning_engines

agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
    model=model,                # Required.
    model_kwargs=model_kwargs,  # Optional.
)
```

### Anthropic

1. 按照 [Anthropic 文档](https://docs.llamaindex.ai/en/stable/examples/llm/anthropic/)设置账号并安装 `llama-index-llms-anthropic` 软件包。
2. 定义 `model_builder` 以返回 `Anthropic` 模型：

   ```python
   def model_builder(*, model_name: str, model_kwargs = None, **kwargs):
       from llama_index.llms.anthropic import Anthropic

       return Anthropic(model=model_name, **model_kwargs)
   ```
3. 在 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent?hl=zh-cn) 中使用 Anthropic 模型：

   ```python
   from vertexai.preview import reasoning_engines

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
       model="claude-3-opus-20240229",           # Required.
       model_builder=model_builder,              # Required.
       model_kwargs={
           "api_key": "ANTHROPIC_API_KEY",    # Required.
           "temperature": 0.28,                  # Optional.
       },
   )
   ```

### OpenAILike

您可以将 `OpenAILike` 与 Gemini 的 `ChatCompletions` API 搭配使用。

1. 按照 [`OpenAILike` 文档](https://docs.llamaindex.ai/en/stable/api_reference/llms/openai_like/)安装软件包：

   ```bash
   pip install llama-index-llms-openai-like
   ```
2. 定义一个返回 `OpenAILike` 模型的 `model_builder`：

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
       from llama_index.llms.openai_like import OpenAILike

       # Note: the credential lives for 1 hour by default.
       # After expiration, it must be refreshed.
       creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
       auth_req = google.auth.transport.requests.Request()
       creds.refresh(auth_req)

       if model_kwargs is None:
           model_kwargs = {}

       endpoint = f"https://{location}-aiplatform.googleapis.com"
       api_base = f'{endpoint}/v1beta1/projects/{project}/locations/{location}/endpoints/openapi'

       return OpenAILike(
           model=model_name,
           api_base=api_base,
           api_key=creds.token,
           **model_kwargs,
       )
   ```
3. 在 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent?hl=zh-cn) 中使用该模型：

   ```python
   from vertexai.preview import reasoning_engines

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
       model="google/gemini-3.5-flash",  # Or "meta/llama3-405b-instruct-maas"
       model_builder=model_builder,        # Required.
       model_kwargs={
           "temperature": 0,               # Optional.
           "max_retries": 2,               # Optional.
       },
   )
   ```

## 定义和使用检索器

定义模型后，定义模型用于推理的检索器。[检索器](https://docs.llamaindex.ai/en/stable/module_guides/querying/retriever/)可以基于[索引](https://docs.llamaindex.ai/en/stable/module_guides/indexing/)构建，也可以[全面](https://docs.llamaindex.ai/en/stable/module_guides/querying/retriever/retrievers/#comprehensive-retriever-guides)定义。您应在本地测试检索器。

1. 定义一个返回相关文档和相似度得分的检索器：

   ```python
   def retriever_builder(model, retriever_kwargs=None):
       import os
       import requests
       from llama_index.core import (
           StorageContext,
           VectorStoreIndex,
           load_index_from_storage,
       )
       from llama_index.core import SimpleDirectoryReader
       from llama_index.embeddings.vertex import VertexTextEmbedding
       import google.auth

       credentials, _ = google.auth.default()
       embed_model = VertexTextEmbedding(
           model_name="text-embedding-005", project="PROJECT_ID", credentials=credentials
       )

       data_dir = "data/paul_graham"
       essay_file = os.path.join(data_dir, "paul_graham_essay.txt")
       storage_dir = "storage"

       # --- Simple Download (if needed) ---
       if not os.path.exists(essay_file):
           os.makedirs(data_dir, exist_ok=True)  # Make sure the directory exists
           essay_url = "https://raw.githubusercontent.com/run-llama/llama_index/main/docs/docs/examples/data/paul_graham/paul_graham_essay.txt"
           try:
               response = requests.get(essay_url)
               response.raise_for_status()  # Check for download errors
               with open(essay_file, "wb") as f:
                   f.write(response.content)
               print("Essay downloaded.")
           except requests.exceptions.RequestException as e:
               print(f"Download failed: {e}")

       # --- Build/Load Index ---
       if not os.path.exists(storage_dir):
           print("Creating new index...")
           # --- Load Data ---
           reader = SimpleDirectoryReader(data_dir)
           docs = reader.load_data()

           index = VectorStoreIndex.from_documents(docs, model=model, embed_model=embed_model)
           index.storage_context.persist(persist_dir=storage_dir)
       else:
           print("Loading existing index...")
           storage_context = StorageContext.from_defaults(persist_dir=storage_dir)
           index = load_index_from_storage(storage_context, embed_model=embed_model)

       return index.as_retriever()
   ```
2. 测试检索器：

   ```python
   from llama_index.llms.google_genai import GoogleGenAI

   model = GoogleGenAI(
       model=model,
       **model_kwargs
   )
   retriever = retriever_builder(model)
   retrieved_response = retriever.retrieve("What is Paul Graham's life in College?")
   ```

   检索到的回答应该类似以下内容：

   ```python
   [
     NodeWithScore(
       node=TextNode(
         id_='692a5d5c-cd56-4ed0-8e29-ecadf6eb9933',
         embedding=None,
         metadata={'file_path': '/content/data/paul_graham/paul_graham_essay.txt', 'file_name': 'paul_graham_essay.txt', 'file_type': 'text/plain', 'file_size': 75042, 'creation_date': '2025-03-24', 'last_modified_date': '2025-03-24'},
         excluded_embed_metadata_keys=['file_name', 'file_type', 'file_size', 'creation_date', 'last_modified_date', 'last_accessed_date'],
         excluded_llm_metadata_keys=['file_name', 'file_type', 'file_size', 'creation_date', 'last_modified_date', 'last_accessed_date'],
         relationships={
           <NodeRelationship.SOURCE: '1'>: RelatedNodeInfo(node_id='3e1c4d73-1e1d-4e83-bd16-2dae24abb231', node_type='4', metadata={'file_path': '/content/data/paul_graham/paul_graham_essay.txt', 'file_name': 'paul_graham_essay.txt', 'file_type': 'text/plain', 'file_size': 75042, 'creation_date': '2025-03-24', 'last_modified_date': '2025-03-24'}, hash='0c3c3f46cac874b495d944dfc4b920f6b68817dbbb1699ecc955d1fafb2bf87b'), <NodeRelationship.PREVIOUS: '2'>: RelatedNodeInfo(node_id='782c5787-8753-4f65-85ed-c2833ea6d4d8', node_type='1', metadata={'file_path': '/content/data/paul_graham/paul_graham_essay.txt', 'file_name': 'paul_graham_essay.txt', 'file_type': 'text/plain', 'file_size': 75042, 'creation_date': '2025-03-24', 'last_modified_date': '2025-03-24'}, hash='b8e6463833887a8a2b13f1b5a623672819faedc1b725d9565ba003223628db0e'), <NodeRelationship.NEXT: '3'>: RelatedNodeInfo(node_id='f7d2cb7e-fa0c-40bf-b8e7-b888e36b87f9', node_type='1', metadata={}, hash='db7cc1a67fa3afd1e5f24c8c61583781ce6a00c444da8f25a5374468c17b7de0')
         },
         metadata_template='{key}: {value}',
         metadata_separator='\n',
         text='So I looked around to see what I could salvage from the wreckage of my plans, and there was Lisp...',
         mimetype='text/plain',
         start_char_idx=7166,
         end_char_idx=11549,
         metadata_separator='\n',
         text_template='{metadata_str}\n\n{content}'
       ),
       score=0.7403571819090398
     )
   ]
   ```
3. 如需在 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent?hl=zh-cn) 内使用检索器，请将其添加在 `retriever_builder=` 参数下：

   ```python
   from vertexai.preview import reasoning_engines

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
       model=model,                          # Required.
       model_kwargs=model_kwargs,            # Optional.
       retriever_builder=retriever_builder,  # Optional.
   )
   ```
4. 通过执行测试查询在本地测试智能体：

   ```python
   response = agent.query(
       input="What is Paul Graham's life in College?"
   )
   ```

   回答是带有得分的节点的 JSON 序列化列表。

   ```python
   [{'node': {'id_': '692a5d5c-cd56-4ed0-8e29-ecadf6eb9933',
     'embedding': None,
     'metadata': {'file_path': '/content/data/paul_graham/paul_graham_essay.txt',
       'file_name': 'paul_graham_essay.txt',
       'file_type': 'text/plain',
       'file_size': 75042,
       'creation_date': '2025-03-12',
       'last_modified_date': '2025-03-12'},
     'excluded_embed_metadata_keys': ['file_name',
       'file_type',
       'file_size',
       'creation_date',
       'last_modified_date',
       'last_accessed_date'],
     'excluded_llm_metadata_keys': ['file_name',
       'file_type',
       'file_size',
       'creation_date',
       'last_modified_date',
       'last_accessed_date'],
     'relationships': {'1': {'node_id': '07ee9574-04c8-46c7-b023-b22ba9558a1f',
       'node_type': '1',
       'metadata': {},
       'hash': '44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a',
       'class_name': 'RelatedNodeInfo'},
       '2': {'node_id': 'ac7e54aa-6fff-40b5-a15e-89c5eb234936',
       'node_type': '1',
       'metadata': {'file_path': '/content/data/paul_graham/paul_graham_essay.txt',
         'file_name': 'paul_graham_essay.txt',
         'file_type': 'text/plain',
         'file_size': 75042,
         'creation_date': '2025-03-12',
         'last_modified_date': '2025-03-12'},
       'hash': '755327a01efe7104db771e4e6f9683417884ea6895d878da882d2b21a6b66442',
       'class_name': 'RelatedNodeInfo'},
       '3': {'node_id': '3a04be27-ac46-4acd-a8c6-031689508982',
       'node_type': '1',
       'metadata': {},
       'hash': 'db7cc1a67fa3afd1e5f24c8c61583781ce6a00c444da8f25a5374468c17b7de0',
       'class_name': 'RelatedNodeInfo'}},
     'metadata_template': '{key}: {value}',
     'metadata_separator': '\n',
     'text': 'So I looked around to see what I could salvage from the wreckage of my plans, and there was Lisp...',
     'mimetype': 'text/plain',
     'start_char_idx': 7164,
     'end_char_idx': 11547,
     'metadata_separator': '\n',
     'text_template': '{metadata_str}\n\n{content}',
     'class_name': 'TextNode'},
     'score': 0.25325886336265013,
     'class_name': 'NodeWithScore'}
   ]
   ```

## 定义和使用回答合成器

定义模型和检索器后，定义 [response-synthesizer](https://docs.llamaindex.ai/en/stable/module_guides/querying/response_synthesizers/)，该对象使用用户查询和一组给定的文本块从 LLM 生成回答。您可以使用默认 [get_response_synthesizer](https://docs.llamaindex.ai/en/stable/module_guides/querying/response_synthesizers/#get-started)，也可以配置[回答模式](https://docs.llamaindex.ai/en/stable/module_guides/querying/response_synthesizers/#configuring-the-response-mode)。

1. 定义一个返回答案的回答合成器：

   ```python
   def response_synthesizer_builder(model, response_synthesizer_kwargs=None):
       from llama_index.core.response_synthesizers import SimpleSummarize

       return SimpleSummarize(llm=model)
   ```
2. 测试函数：

   ```python
   response_synthesizer = response_synthesizer_builder(model=model)
   response = response_synthesizer.get_response(
       "What is Paul Graham's life in College?",
       [node.model_dump_json() for node in retrieved_response],
   )
   ```

   响应应该类似以下内容：

   ```python
   "While in a PhD program for computer science, he took art classes and worked on a book about Lisp hacking. He applied to art schools, got accepted to RISD, and later got an invitation to take the entrance exam at the Accademia di Belli Arti in Florence. He was accepted to both. He attended the Accademia, but was disappointed by the lack of instruction."
   ```
3. 如需在 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent?hl=zh-cn) 内使用回答合成器，请将其添加在 `response_synthesizer_builder=` 参数下：

   ```python
   from vertexai.preview import reasoning_engines

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
       model=model,                                                    # Required.
       model_kwargs=model_kwargs,                                      # Optional.
       retriever_builder=retriever_builder,                            # Optional.
       response_synthesizer_builder=response_synthesizer_builder,      # Optional.
   )
   ```
4. 通过运行测试查询在本地测试完整的 RAG 查询流水线：

   ```python
   response = agent.query(
       input="What is Paul Graham's life in College?"
   )
   ```

   响应是一个类似于以下内容的字典：

   ```python
   {
     'response': "While in college, he was drawn to McCarthy's 1960 Lisp, although he didn't fully grasp the reasons for his interest at the time. He also had a brief encounter with surplus Xerox Dandelions in the computer lab but found them too slow for his liking. \n",
     'source_nodes': [
       '{"node":{"id_":"95889c30-53c7-43d0-bf91-930dbb23bde6"...,"score":0.7077213268404997,"class_name":"NodeWithScore"}'
     ],
     'metadata': {
       '95889c30-53c7-43d0-bf91-930dbb23bde6': {
         'file_path': '/content/data/paul_graham/paul_graham_essay.txt',
         'file_name': 'paul_graham_essay.txt',
         'file_type': 'text/plain',
         'file_size': 75042,
         'creation_date': '2025-03-25',
         'last_modified_date': '2025-03-25'
       }
     }
   }
   ```

## 可选：自定义提示模板

提示模板将用户输入转换为模型指令，指导回答以获得与上下文相关且连贯的输出。如需了解详情，请参阅[提示](https://docs.llamaindex.ai/en/stable/module_guides/models/prompts/)。

默认提示模板按顺序分为以下几个部分：

| 部分 | 说明 |
| --- | --- |
| 可选：系统指令 | 有关将应用于所有查询的代理的说明。 |
| 用户输入 | 需要代理响应的用户查询。 |

如果您在创建智能体时未指定自己的提示模板，系统会生成默认提示模板，如下所示：

```python
from llama_index.core import prompts
from llama_index.core.base.llms import types

message_templates = [
  types.ChatMessage(role=types.MessageRole.SYSTEM, content=system_instruction),
  types.ChatMessage(role=types.MessageRole.USER, content="{input}"),
]
prompts.ChatPromptTemplate(message_templates=message_templates)
```

在以下示例中实例化智能体时，您可以使用完整的提示模板：

```python
  from vertexai.preview import reasoning_engines

  system_instruction = "I help to find what is Paul Graham's life in College"

  agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
      model=model,
      system_instruction=system_instruction,
  )
```

您可以使用自己的提示模板替换默认提示模板，并在构建智能体时使用该模板：

```python
prompt_str = "Please answer {question} about {name}"
prompt_tmpl = PromptTemplate(prompt_str)

from vertexai.preview import reasoning_engines
agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
    model = model,
    prompt = prompt_tmpl,
)

agent.query(
    input={
        "name": "Paul Graham",
        "question": "What is the life in college?",
    }
)
```

## 可选：自定义编排

所有 `LlamaIndexQueryPipeline` 组件都实现了[查询组件接口](https://docs.llamaindex.ai/en/stable/api_reference/query_pipeline/#llama_index.core.base.query_pipeline.query.QueryComponent)，该接口为编排提供了输入和输出架构。[`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent?hl=zh-cn) 类需要构建一个可运行对象才能响应查询。默认情况下，[`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent?hl=zh-cn) 使用 [`Query Pipeline`](https://docs.llamaindex.ai/en/stable/module_guides/querying/pipeline/) 构建[顺序链或有向无环图 (DAG)](https://www.llamaindex.ai/blog/introducing-query-pipelines-025dc2bb0537)。

如果您打算执行以下任一操作，可能需要自定义编排：

- 实现一个扩展 RAG 流水线的智能体（例如，将现有的提示、模型、检索器、回答合成器模块扩展为[查询引擎](https://docs.llamaindex.ai/en/stable/module_guides/querying/pipeline/module_usage/#query-engines)、[查询转换器](https://docs.llamaindex.ai/en/stable/module_guides/querying/pipeline/module_usage/#query-transforms)、[输出解析器](https://docs.llamaindex.ai/en/stable/module_guides/querying/pipeline/module_usage/#output-parsers)、[后处理器/重新排名器](https://docs.llamaindex.ai/en/stable/module_guides/querying/pipeline/module_usage/#postprocessorsrerankers)或[自定义查询组件](https://docs.llamaindex.ai/en/stable/module_guides/querying/pipeline/usage_pattern/#defining-a-custom-query-component)）。
- 使用 [ReAct](https://docs.llamaindex.ai/en/stable/examples/agent/react_agent/) 提示智能体执行工具，并为每个步骤添加注释，说明执行该步骤的原因。为此，请在创建 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent?hl=zh-cn) 时替换默认可运行对象，方法是指定 `runnable_builder=` 参数：

  ```python
  from typing import Optional
  from llama_index.core.llms import function_calling

  def runnable_builder(
      model: function_calling.FunctionCallingLLM,
      *,
      system_instruction: Optional[str] = None,
      prompt: Optional[query.QUERY_COMPONENT_TYPE] = None,
      retriever: Optional[query.QUERY_COMPONENT_TYPE] = None,
      response_synthesizer: Optional[query.QUERY_COMPONENT_TYPE] = None,
      runnable_kwargs: Optional[Mapping[str, Any]] = None,
  ):
  ```

  其中：

  - `model` 对应于从 `model_builder` 返回的聊天模型（请参阅[定义和配置模型](../../index.md#custom-model)）。
  - `retriever` 和 `retriever_kwargs` 对应于要使用的检索器和配置（请参阅[定义检索器](../../index.md#define-retriever)）。
  - `response_synthesizer` 和 `response_synthesizer_kwargs` 对应于要使用的回答合成器和配置（请参阅[定义回答合成器](../../index.md#define-response-synthesizer)）。
  - `system_instruction` 和 `prompt` 对应于提示配置（请参阅[自定义提示模板](../../index.md#prompt-template)）。
  - `agent_executor_kwargs` 和 `runnable_kwargs` 是您可以用于自定义可运行对象的关键字参数。

您可以使用自定义流水线或 ReAct 自定义编排逻辑：

### 自定义流水线

如需向代理提供额外的模块（例如后处理器），请替换 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent?hl=zh-cn) 的 `runnable_builder`。

1. 定义后处理器：

   ```python
   def post_processor_builder():
     from llama_index.core.postprocessor import SimilarityPostprocessor

     # similarity postprocessor: filter nodes below 0.7 similarity score
     return SimilarityPostprocessor(similarity_cutoff=0.7)

   def runnable_with_postprocessor_builder(
       model, runnable_kwargs, **kwargs
   ):
     from llama_index.core.query_pipeline import QueryPipeline

     pipeline = QueryPipeline(**runnable_kwargs)
     pipeline_modules = {
         "retriever": retriever_builder(model),
         "postprocessor": post_processor_builder(),
     }
     pipeline.add_modules(pipeline_modules)
     pipeline.add_link("retriever", "postprocessor")

     return pipeline

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
     model=model,
     runnable_builder=runnable_with_postprocessor_builder,
   )
   ```
2. 向智能体提出问题：

   ```python
   result = agent.query(input="What is Paul Graham's life in College?")
   ```

   输出应类似如下所示：

   ```python
   [
     {
       'node': {'id_': 'bb7d2942-213d-4fb3-a7cb-1a664642a7ff',
       'embedding': None,
       'metadata': {
         'file_path': '/content/data/paul_graham/paul_graham_essay.txt',
         'file_name': 'paul_graham_essay.txt',
         'file_type': 'text/plain',
         'file_size': 75042,
         'creation_date': '2025-03-25',
         'last_modified_date': '2025-03-25'
       },
       'excluded_embed_metadata_keys': [
         'file_name',
         'file_type',
         'file_size',
         'creation_date',
         'last_modified_date',
         'last_accessed_date'
       ],
       'excluded_llm_metadata_keys': [
         'file_name',
         'file_type',
         'file_size',
         'creation_date',
         'last_modified_date',
         'last_accessed_date'
       ],
       'relationships': {'1': {'node_id': 'c508cee5-5ef2-4fdf-a33d-0427dcb78b5c',
         'node_type': '4',
         'metadata': {'file_path': '/content/data/paul_graham/paul_graham_essay.txt',
           'file_name': 'paul_graham_essay.txt',
           'file_type': 'text/plain',
           'file_size': 75042,
           'creation_date': '2025-03-25',
           'last_modified_date': '2025-03-25'},
         'hash': '0c3c3f46cac874b495d944dfc4b920f6b68817dbbb1699ecc955d1fafb2bf87b',
         'class_name': 'RelatedNodeInfo'},
         '2': {'node_id': '97a84b41-62bf-4959-acae-cfd4bdfbd4d9',
         'node_type': '1',
         'metadata': {'file_path': '/content/data/paul_graham/paul_graham_essay.txt',
           'file_name': 'paul_graham_essay.txt',
           'file_type': 'text/plain',
           'file_size': 75042,
           'creation_date': '2025-03-25',
           'last_modified_date': '2025-03-25'},
         'hash': 'a7dd352be97e47e8e553ceda3d2d2c9e9d5c54adb298063c94da06167938d583',
         'class_name': 'RelatedNodeInfo'},
         '3': {'node_id': 'b984eea1-f0bc-4880-812e-3f49f1e304b8',
         'node_type': '1',
         'metadata': {},
         'hash': 'db7cc1a67fa3afd1e5f24c8c61583781ce6a00c444da8f25a5374468c17b7de0',
         'class_name': 'RelatedNodeInfo'}},
       'metadata_template': '{key}: {value}',
       'metadata_separator': '\n',
       'text': 'So I looked around to see what I could salvage from the wreckage of my plans, and there was Lisp...',
       'mimetype': 'text/plain',
       'start_char_idx': 7166,
       'end_char_idx': 11549,
       'metadata_separator': '\n',
       'text_template': '{metadata_str}\n\n{content}',
       'class_name': 'TextNode'},
       'score': 0.7403571819090398,
       'class_name': 'NodeWithScore'
     },
     {
       'node': {'id_': 'b984eea1-f0bc-4880-812e-3f49f1e304b8...'}
       'score': 0.7297395567513889,
       'class_name': 'NodeWithScore'
     }
   ]
   ```

### ReAct 智能体

如需使用您自己的 ReAct 代理提供[工具调用行为](https://docs.llamaindex.ai/en/stable/module_guides/deploying/agents/tools/#functiontool)，请替换 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent?hl=zh-cn) 的 `runnable_builder`。

1. 定义一个返回汇率的示例函数：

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
2. 使用工具创建自定义 [ReAct 智能体](https://docs.llamaindex.ai/en/stable/api_reference/agent/react/#llama_index.core.agent.react.ReActAgent)：

   ```python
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
3. 向智能体提出问题：

   ```python
   result = agent.query(input="What is the exchange rate between US and EURO today?")
   ```

   输出应如下所示：

   ```python
   {
     'response': 'The exchange rate between US and EURO today, 2025-03-19, is 1 USD to 0.91768 EUR.',
     'source_nodes': [],
     'metadata': None
   }
   ```

## 后续步骤

        指南

### [部署代理](../../scale/runtime/deploy-an-agent.md)

了解根据开发需求在 Agent Platform Runtime 上部署智能体的五种方式。

        指南

### [使用 LlamaIndex 查询流水线智能体](../../scale/runtime/use-a-llamaindex-agent.md)

将 LlamaIndex Query Pipeline 智能体与 Agent Platform Runtime 搭配使用。

        指南

### [评估智能体](../../optimize/evaluation/evaluate-agents.md)

创建和部署基本智能体，并使用 Gen AI Evaluation Service 评估该智能体

        问题排查

### [排查代理创建问题](../../troubleshooting/agent-creation.md)

了解如何解决创建自定义代理时的常见错误。

        资源

### [获取支持](../../resources/agent-support.md)

查找 Google Agent Platform 的相关资源和支持。
