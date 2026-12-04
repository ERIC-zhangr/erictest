---
title: "使用 ADK 智能体"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent?hl=zh-cn
---

## 准备工作

本教程假定您已阅读并遵循以下说明：

- [创建智能体开发套件 (ADK) 智能体](../../build/runtime/create-an-adk-agent.md)：将 `agent` 作为 [`AdkApp`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp?hl=zh-cn) 的实例进行创建。
- [用户身份验证](../../build/runtime/setup.md#authentication)，以用户身份进行身份验证，以便查询智能体。
- [导入并初始化 SDK](../../build/runtime/setup.md#sdk-import)：初始化客户端，以获取已部署的实例（如有需要）。

## 获取代理的实例

如需查询 [`AdkApp`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp?hl=zh-cn)，您需要先[创建新实例](deploy-an-agent.md#create-agent-platform-instance)或[获取现有实例](manage-deployed-agents.md#get)。

如需获取与特定资源 ID 对应的 [`AdkApp`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp?hl=zh-cn)，请执行以下操作：

### Agent Platform SDK

运行以下代码：

```python
import agentplatform

client = agentplatform.Client(  # For service interactions via client.runtimes
    project="PROJECT_ID",
    location="LOCATION",
)

adk_app = client.runtimes.get(name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID")

print(adk_app)
```

其中

- `PROJECT_ID` 是您在其中[创建](../../build/runtime/create-an-agent.md)和[部署](deploy-an-agent.md)代理的 Google Cloud [项目 ID](../../build/runtime/setup.md#project)。
- `LOCATION` 是[支持的区域](../../resources/agent-locations.md)之一。
- `RESOURCE_ID` 是所部署智能体的 ID，以 [`reasoningEngine` 资源](../../reference/rest/v1/projects.locations.reasoningEngines.md)的形式表示。

### Python 请求库

运行以下代码：

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests

def get_identity_token():
    credentials, _ = google_auth.default()
    auth_request = google_requests.Request()
    credentials.refresh(auth_request)
    return credentials.token

response = requests.get(
f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID",
    headers={
        "Content-Type": "application/json; charset=utf-8",
        "Authorization": f"Bearer {get_identity_token()}",
    },
)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID
```

使用 Agent Platform SDK 时，`adk_app` 对象对应于包含以下内容的 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime?hl=zh-cn) 类：

- 包含所部署智能体相关信息的 [`adk_app.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine?hl=zh-cn)。您还可以调用 `adk_app.operation_schemas()` 来返回 `adk_app` 所支持操作的列表。如需了解详情，请参阅[支持的操作](../../index.md#supported-operations)。
- 允许同步服务交互的 [`adk_app.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes?hl=zh-cn)
- 允许异步服务交互的 [`adk_app.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes?hl=zh-cn)

本部分的其余内容假定您有一个名为 `adk_app` 的 `AgentRuntime` 实例。

## 支持的操作

`AdkApp` 支持以下操作：

- [`async_stream_query`](../../index.md#stream-responses)：用于对查询的响应进行流式传输。
- [`async_create_session`](../../index.md#create-session)：用于创建新会话。
- [`async_list_sessions`](../../index.md#list-sessions)：用于列出可用的会话。
- [`async_get_session`](../../index.md#get-session)：用于检索特定会话。
- [`async_delete_session`](../../index.md#delete-session)：用于删除特定会话。
- [`async_add_session_to_memory`](../../index.md#add-session-to-memory)：用于生成会话的记忆。
- [`async_search_memory`](../../index.md#search-memory)：用于检索记忆。

如需列出所有受支持的操作，请执行以下操作：

### Agent Platform SDK

运行以下代码：

```python
adk_app.operation_schemas()
```

### Python 请求库

运行以下代码：

```python
import json

json.loads(response.content).get("spec").get("classMethods")
```

### REST API

以 `spec.class_methods` 形式表示，来自对 curl 请求的响应。

## 管理会话

在您将智能体部署到 Agent Platform 后，`AdkApp` 使用基于云的托管式会话。本部分介绍了如何使用托管式会话。

> **注意**：这些说明假定您在开发智能体时未使用 `session_service_builder` [自定义数据库](../../build/runtime/create-an-adk-agent.md#manage-sessions)。

### 创建会话

如需为用户创建会话，请使用 [`AdkApp.async_create_session`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp?hl=zh-cn#vertexai_agent_engines_AdkApp_async_create_session) 方法：

### Agent Platform SDK

```python
session = await adk_app.async_create_session(user_id="USER_ID")

print(session)
```

### Python 请求库

运行以下代码：

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests
import json

def get_identity_token():
  credentials, _ = google_auth.default()
  auth_request = google_requests.Request()
  credentials.refresh(auth_request)
  return credentials.token

response = requests.post(
  f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query",
  headers={
    "Content-Type": "application/json; charset=utf-8",
    "Authorization": f"Bearer {get_identity_token()}",
  },
  data=json.dumps({
    "class_method": "async_create_session",
    "input": {"user_id": "USER_ID"},
  }),
)
print(response.content)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query -d '{"class_method": "async_create_session", "input": {"user_id": "USER_ID"},}'
```

- `USER_ID`：选择您自己的用户 ID，字符数限制为 128。
   例如 `user-123`。

会话以 [ADK 会话对象](https://google.github.io/adk-docs/sessions/session/#the-session-object)的字典表示形式创建。

### 列出会话

如需列出用户的会话，请使用 [`AdkApp.async_list_sessions`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp?hl=zh-cn#vertexai_agent_engines_AdkApp_async_list_sessions) 方法：

### Agent Platform SDK

```python
response = await adk_app.async_list_sessions(user_id="USER_ID"):
for session in response.sessions:
    print(session)
```

### Python 请求库

运行以下代码：

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests
import json

def get_identity_token():
  credentials, _ = google_auth.default()
  auth_request = google_requests.Request()
  credentials.refresh(auth_request)
  return credentials.token

response = requests.post(
  f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query",
  headers={
    "Content-Type": "application/json; charset=utf-8",
    "Authorization": f"Bearer {get_identity_token()}",
  },
  data=json.dumps({
    "class_method": "async_list_sessions",
    "input": {"user_id": "USER_ID"},
  }),
)
print(response.content)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query -d '{"class_method": "async_list_sessions", "input": {"user_id": "USER_ID"},}'
```

其中，`USER_ID` 是您定义的用户 ID。例如 `user-123`。

如果返回了任何会话，它们会使用 [ADK 会话对象](https://google.github.io/adk-docs/sessions/session/#the-session-object)的字典形式。

### 获取会话

如需获取特定会话，请使用 [`AdkApp.async_get_session`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp?hl=zh-cn#vertexai_agent_engines_AdkApp_async_get_session) 方法：

### Agent Platform SDK

```python
session = await adk_app.async_get_session(user_id="USER_ID", session_id="SESSION_ID")

print(session)
```

### Python 请求库

运行以下代码：

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests
import json

def get_identity_token():
  credentials, _ = google_auth.default()
  auth_request = google_requests.Request()
  credentials.refresh(auth_request)
  return credentials.token

response = requests.post(
  f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query",
  headers={
    "Content-Type": "application/json; charset=utf-8",
    "Authorization": f"Bearer {get_identity_token()}",
  },
  data=json.dumps({
    "class_method": "async_get_session",
    "input": {"user_id": "USER_ID", "session_id": "SESSION_ID"},
  }),
)
print(response.content)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query -d '{"class_method": "async_get_session", "input": {"user_id": "USER_ID", "session_id": "SESSION_ID"},}'
```

`session` 是 [ADK 会话对象](https://google.github.io/adk-docs/sessions/session/#the-session-object)的字典表示。

### 删除会话

如需删除会话，请使用 [`AdkApp.async_delete_session`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp?hl=zh-cn#vertexai_agent_engines_AdkApp_async_delete_session) 方法：

### Agent Platform SDK

```python
await adk_app.async_delete_session(user_id="USER_ID", session_id="SESSION_ID")
```

### Python 请求库

运行以下代码：

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests
import json

def get_identity_token():
  credentials, _ = google_auth.default()
  auth_request = google_requests.Request()
  credentials.refresh(auth_request)
  return credentials.token

response = requests.post(
  f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query",
  headers={
    "Content-Type": "application/json; charset=utf-8",
    "Authorization": f"Bearer {get_identity_token()}",
  },
  data=json.dumps({
    "class_method": "async_delete_session",
    "input": {"user_id": "USER_ID", "session_id": "SESSION_ID"},
  }),
)
print(response.content)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query -d '{"class_method": "async_delete_session", "input": {"user_id": "USER_ID", "session_id": "SESSION_ID"},}'
```

## 对查询的响应进行流式传输

> **注意**：`streamQuery` 请求的最长时长为 15 分钟。对于需要更长执行时间的工作流，请改用[长时间运行的查询作业](../../index.md#long-running-query-jobs)。

如需在会话中从代理流式传输响应，请使用 [`AdkApp.async_stream_query`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp?hl=zh-cn#vertexai_agent_engines_AdkApp_async_stream_query) 方法：

### Agent Platform SDK

```python
async for event in adk_app.async_stream_query(
    user_id="USER_ID",
    #session_id="SESSION_ID",  # Optional
    message="What is the exchange rate from US dollars to SEK today?",
):
  print(event)
```

### Python 请求库

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import json
import requests

def get_identity_token():
    credentials, _ = google_auth.default()
    auth_request = google_requests.Request()
    credentials.refresh(auth_request)
    return credentials.token

requests.post(
    f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:streamQuery?alt=sse",
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {get_identity_token()}",
    },
    data=json.dumps({
        "class_method": "async_stream_query",
        "input": {
            "user_id": "USER_ID",
            #"session_id": "SESSION_ID",
            "message": "What is the exchange rate from US dollars to SEK today?",
        },
    }),
    stream=True,
)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:streamQuery?alt=sse -d '{
  "class_method": "async_stream_query",
  "input": {
    "user_id": "USER_ID",
    "message": "What is the exchange rate from US dollars to SEK today?"
  }
}'
```

> **注意**：`session_id=` 参数是可选的。如果未指定，系统会自动创建新会话并将其用于提供相应查询的结果。如果提供的会话 ID 不存在，则会返回空响应。如果您只是检查代理是否可访问，建议您忽略此参数。

如果您使用的是 Agent Platform SDK，应该会收到类似如下字典序列的连续对话：

```python
{'author': 'currency_exchange_agent',
 'content': {'parts': [{'function_call': {'args': {'currency_date': '2025-04-03',
                                                   'currency_from': 'USD',
                                                   'currency_to': 'SEK'},
                                          'id': 'adk-2b9230a6-4b92-4a1b-9a65-b708ff6c68b6',
                                          'name': 'get_exchange_rate'}}],
             'role': 'model'},
 'id': 'bOPHtzji',
 # ...
}
{'author': 'currency_exchange_agent',
 'content': {'parts': [{'function_response': {'id': 'adk-2b9230a6-4b92-4a1b-9a65-b708ff6c68b6',
                                              'name': 'get_exchange_rate',
                                              'response': {'amount': 1.0,
                                                           'base': 'USD',
                                                           'date': '2025-04-03',
                                                           'rates': {'SEK': 9.6607}}}}],
             'role': 'user'},
 'id': '9AoDFmiL',
 # ...
}
{'author': 'currency_exchange_agent',
 'content': {'parts': [{'text': 'The exchange rate from USD to SEK on '
                                '2025-04-03 is 1 USD to 9.6607 SEK.'}],
             'role': 'model'},
 'id': 'hmle7trT',
 # ...
}
```

### 处理流式传输错误

如果在流式传输开始之前发生错误，`:streamQuery` 会返回标准的非 `200` HTTP 错误响应。智能体平台开始流式传输事件后，HTTP `200 OK` 状态标头便已发送且无法更改。如果流式传输过程中发生错误（例如未处理的异常、下游速率限制或未经授权的出站请求），智能体平台会写入最终的 JSON 错误块（终端错误帧）并关闭流：

```json
{
  "code": 429,
  "message": "429 RESOURCE_EXHAUSTED...",
  "errorCode": "429",
  "errorMessage": "429 RESOURCE_EXHAUSTED..."
}
```

解析响应时，请区分数据流中可能出现的两种错误类型：

- **终端运行时错误帧**：仅包含使用 `camelCase`（`errorCode` 和 `errorMessage`，以及可选的 `code` 和 `message`）的错误字段，不包含事件元数据。在此帧之后，数据流将关闭。
- **ADK 事件错误**：在标准 ADK 事件对象中使用 `snake_case`（`error_code` 和 `error_message`）以及 `id`、`invocation_id` 和 `author` 等元数据字段。

如果您使用 `requests` 或 `curl` 直接调用 `:streamQuery`，请检查每个解析的块是否存在终端错误帧，而不是假设 HTTP `200 OK` 表示查询成功。如需详细了解终端错误帧格式和重试指南，请参阅[处理流式传输错误](use-a-custom-agent.md#handle-streaming-errors)。

### 使用多模态内容查询智能体

如需向智能体发送非文本或多模态内容（例如图片、视频、音频或文档），请将表示 [`types.Content`](https://googleapis.github.io/python-genai/genai.html#google.genai.types.Content) 对象的字典传递给 `async_stream_query` 的 `message=` 参数（或在 `types.Content` 实例上调用 `content.model_dump(exclude_none=True, mode="json")`）。对于存储在 Cloud Storage 中的文件，请在 `parts` 中指定 `file_data` 以及 `file_uri` 和 `mime_type`：

### Agent Platform SDK

```python
video_message = {
    "role": "user",
    "parts": [
        {
            "file_data": {
                "file_uri": "gs://cloud-samples-data/generative-ai/video/pixel8.mp4",
                "mime_type": "video/mp4",
            },
        },
        {
            "text": "Describe the attached media in 5 words!",
        },
    ],
}

async for event in adk_app.async_stream_query(
    user_id="USER_ID",
    #session_id="SESSION_ID",  # Optional
    message=video_message,
):
  print(event)
```

### Python 请求库

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import json
import requests

def get_identity_token():
    credentials, _ = google_auth.default()
    auth_request = google_requests.Request()
    credentials.refresh(auth_request)
    return credentials.token

requests.post(
    f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:streamQuery?alt=sse",
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {get_identity_token()}",
    },
    data=json.dumps({
        "class_method": "async_stream_query",
        "input": {
            "user_id": "USER_ID",
            #"session_id": "SESSION_ID",
            "message": {
                "role": "user",
                "parts": [
                    {
                        "file_data": {
                            "file_uri": "gs://cloud-samples-data/generative-ai/video/pixel8.mp4",
                            "mime_type": "video/mp4",
                        },
                    },
                    {
                        "text": "Describe the attached media in 5 words!",
                    },
                ],
            },
        },
    }),
    stream=True,
)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:streamQuery?alt=sse -d '{
  "class_method": "async_stream_query",
  "input": {
    "user_id": "USER_ID",
    "message": {
      "role": "user",
      "parts": [
        {
          "file_data": {
            "file_uri": "gs://cloud-samples-data/generative-ai/video/pixel8.mp4",
            "mime_type": "video/mp4"
          }
        },
        {
          "text": "Describe the attached media in 5 words!"
        }
      ]
    }
  }
}'
```

如需查看 Gemini 支持的 MIME 类型列表，请参阅相应类型的文档：

- [Image](../../models/capabilities/image-understanding.md#supported-models)
- [视频](../../models/capabilities/video-understanding.md#supported-models)
- [音频](../../models/capabilities/audio-understanding.md#supported-models)
- [文档](../../models/capabilities/document-understanding.md)

## 长时间运行的查询作业

对于可能需要很长时间才能完成的查询（最长 7 天），您可以将其作为长时间运行的作业运行。这些作业以异步方式运行。您可以稍后查看作业状态并检索结果。

> **注意：**您只能在 2026 年 4 月 22 日或之后创建的 `reasoningEngine` 资源上运行长时间运行的作业。您无法更新之前创建的 `reasoningEngine` 资源来运行长时间运行的作业。

### 部署智能体以进行异步查询

如需部署代理，请按照[部署代理](deploy-an-agent.md)中的一般说明操作。对于基于来源的部署，请将 `deploymentSpec.agentFramework` 字段设置为 `google-adk`。

如果您通过构建自己的容器映像来使用自定义 API 端点，则必须在使用 SDK 创建智能体时添加以下环境变量：

```json
"env_vars" = {
    "API_ENDPOINT_PREFIX": "/api/myendpoint"
}
```

### 启动长时间运行的查询作业

作为前提条件，请向智能体配置的运行时身份（首选隔离的[智能体身份](agent-identity.md)或专用[自定义服务账号](../../build/runtime/setup.md#custom-service-account)；仅当智能体使用默认服务代理运行时，才使用默认 AI Platform Reasoning Engine Service Agent `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）授予对存储桶的 `roles/storage.objectCreator`（用于写入输出）和 `roles/storage.objectViewer`（用于读取暂存的输入查询）权限（如果输入和输出共享一个存储桶），或者分别授予对输入存储桶的 `roles/storage.objectViewer` 权限和对输出存储桶的 `roles/storage.objectCreator` 权限（如果输入和输出使用不同的存储桶）。（仅当使用默认 `gcp-sa-aiplatform-re` 服务代理时，`roles/storage.objectCreator` 才足以在同一存储桶设置中使用，该代理在其项目中已具有 `storage.objects.get`。）

> **注意：**如果您的智能体使用默认的 `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com` 服务代理，请注意，该服务代理会在项目中所有未配置智能体身份或自定义服务账号的智能体之间共享。任何有权在项目中部署或更新智能体的账号都可以访问授予该智能体的资源，因此请仅在专用存储桶上授予存储桶角色，而不要在项目级层授予。

如需启动长时间运行的查询作业，请执行以下操作：

### Agent Platform SDK

```python
import agentplatform

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
)

response = client.runtimes.run_query_job(
    name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID",
    config={
        "query": '{"input":{"user_id":"USER_ID", "message":"What is the exchange rate from US dollars to SEK today?"}}',
        "output_gcs_uri": "gs://GCS_BUCKET_NAME/OUTPUT_FILE",
    },
)
print(response)
```

使用 SDK 时，`output_gcs_uri` 可以是目录或文件名。如果该参数是文件名，系统会使用此文件来存储响应。如果该路径是目录，系统会自动为响应生成一个文件。在这两种情况下，输入查询都存储在与输出文件相同的目录中，并具有相同的文件名前缀。

### REST

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:asyncQuery -d \
'{
  "input_gcs_uri": "gs://GCS_BUCKET_NAME/INPUT_FILE",
  "output_gcs_uri": "gs://GCS_BUCKET_NAME/OUTPUT_FILE"
}'
```

对于 REST API 调用，`input_gcs_uri` 字段必须指向包含查询的文件。文件内容必须是 JSON 对象，其 `input` 字段与 `QueryReasoningEngineRequest` 的 `input` 字段（例如 `{ "input": { "user_id": "hello", "message":"$QUERY"} }`）匹配。如果此输入文件与输出位置位于不同的存储桶中（或者如果您的代理使用隔离的[代理身份](agent-identity.md)或专用[自定义服务账号](../../build/runtime/setup.md#custom-service-account)，而不是默认的 `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com` 服务代理），请确保代理配置的运行时身份对输入文件所在的存储桶具有 `roles/storage.objectViewer` 角色。

`output_gcs_uri` 必须是文件名。

### 检查长时间运行的查询作业的状态

如需检查长时间运行的查询作业的状态并检索其结果，请执行以下操作：

### Agent Platform SDK

```python
response = client.runtimes.check_query_job(
    name="JOB_NAME",
    config={
        "retrieve_result": True,
    },
)
print(response)
```

### 取消长时间运行的查询作业

如需取消长时间运行的查询作业，您必须具有长时间运行的查询作业返回的 LRO 资源名称。

### Agent Platform SDK

```python
response = client.runtimes.cancel_query_job(
    name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID",
    config={
        "operation_name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
    },
)
```

### REST

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:cancelAsyncQuery -d \
'{
  "name": "projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID",
  "operation_name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID"
}'
```

取消操作是异步的。取消请求一经接受便会返回，但作业可能会继续从 `check_query_job` 报告 `RUNNING` 状态，直到已在进行中的工作（例如阻塞工具调用）完成。

作业取消后，其操作会完成，并显示错误代码 `1` (`CANCELLED`) 和消息 `Cancelled by user.`。请注意，`check_query_job` 会将每个因错误而完成的操作报告为 `FAILED` 状态，因此已取消的作业会报告为 `FAILED`，而不是通过单独的已取消状态报告。检查错误代码，以区分取消和真正的失败。

## 管理回忆

如果您在[代理定义](../../build/runtime/create-an-adk-agent.md#manage-memories)中添加 `PreloadMemoryTool` 并将代理部署到 Agent Platform，则 `AdkApp` 会使用 [Memory Bank](../memory-bank.md)。本部分介绍了如何通过 [ADK 记忆服务](https://google.github.io/adk-docs/sessions/memory/#vertex-ai-memory-bank)的默认实现，从智能体生成和检索记忆。

如需了解记忆生成回调、检索工具和其他运行时，请参阅[将记忆库与 ADK 搭配使用](../memory-bank/use-with-adk.md)。

### 将对话添加到记忆

如需在会话中保留有意义的信息（可在未来的会话中使用），请使用 [`async_add_session_to_memory`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp?hl=zh-cn#vertexai_agent_engines_AdkApp_async_add_session_to_memory) 方法：

### Agent Platform SDK

```python
await adk_app.async_add_session_to_memory(session="SESSION_DICT")
```

其中，`SESSION_DICT` 是 [ADK 会话对象](https://google.github.io/adk-docs/sessions/session/#the-session-object)的字典形式。

### 搜索回忆

如需搜索智能体的记忆，您可以使用 [`async_search_memory`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp?hl=zh-cn#vertexai_agent_engines_AdkApp_async_search_memory) 方法：

### Agent Platform SDK

```python
response = await adk_app.async_search_memory(
    user_id="USER_ID",
    query="QUERY",
)
print(response)
```

其中

- `USER_ID` 是相关记忆的范围。
- `QUERY` 是要对其执行相似度搜索的查询。

## 后续步骤

- [使用代理](use-an-agent.md)。
- [评估智能体](../../optimize/evaluation/agent-evaluation.md)。
- [管理已部署的智能体](manage-deployed-agents.md)。
- [获取支持](../../resources/agent-support.md)。
