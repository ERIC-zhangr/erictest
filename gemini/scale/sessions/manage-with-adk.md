---
title: "使用 ADK 管理会话"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-adk?hl=zh-cn
---

本页面介绍了如何将智能体开发套件 (ADK) 智能体与智能体平台会话相关联，以及如何在本地环境和生产环境中使用受管理的会话。

> **注意**：如果您已按照[开发 ADK 智能体](../../build/runtime/create-an-adk-agent.md)中的说明操作，则无需执行本指南中的步骤，因为 `AdkApp` 模板已通过 `session_service` 与智能体平台会话相关联。

> **重要提示**：ADK 主要使用[异步函数](https://google.github.io/adk-docs/runtime/#async-is-primary-run_async)。如果您在 Colab 等笔记本中运行代码，则可以直接 `await` 异步函数，因为事件循环已经在运行。如果您将此代码作为标准 Python 脚本运行，则需要使用 `asyncio.run()` 封装异步函数调用，以创建和管理事件循环来执行异步函数。否则，您可能会收到 `'await' outside function` 之类的错误。

## 准备工作

这些说明使用以下基本项目文件结构来定义 ADK 智能体及其支持的运行程序和部署代码：

```
my_agent/
    agent.py      # main agent code
    runner.py     # code for interacting with the agent
    deploy.py     # code for deploying the agent to Google Cloud
```

请确保按照[设置环境](../../build/runtime/setup.md)中的[获取所需角色](../../build/runtime/setup.md#get_the_required_roles)和[身份验证](../../build/runtime/setup.md#authentication)步骤设置您的环境。

## 设置环境变量

如需使用 ADK，请设置环境变量：

```python
import os

os.environ["GOOGLE_GENAI_USE_ENTERPRISE"] = "TRUE"
os.environ["GOOGLE_CLOUD_PROJECT"] = "PROJECT_ID"
os.environ["GOOGLE_CLOUD_LOCATION"] = "LOCATION"
```

替换以下内容：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：您的区域。 请参阅会话的[受支持的国家/地区](../../resources/agent-locations.md)。

## 创建 Agent Runtime 实例

如需访问 Agent Platform 会话，您首先需要使用 Agent Runtime 实例。您无需部署任何代码即可开始使用会话。如果您之前使用过 Agent Runtime，那么创建 Agent Runtime 实例只需几秒钟，无需部署任何代码。如果您是首次使用 Agent Runtime，则可能需要更长时间。

### Google Cloud 项目

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION"
)

# If you don't have an Agent Runtime instance already, create an instance.
remote_agent = client.runtimes.create(
    config={
      "display_name": "My Session Store",
    }
)

# Print the runtime ID, you will need it in the later steps to initialize
# the ADK `VertexAiSessionService`.
print(remote_agent.api_resource.name.split("/")[-1])
```

替换以下内容：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：您的区域。 请参阅会话的[受支持的国家/地区](../../resources/agent-locations.md)。

> **提示**： 请务必设置显示名称，以便区分项目中的不同资源实例。

### 多区域、全球和企业级安全选项

会话支持单区域、多区域（`us` 和 `eu`）以及全球 (`global`) 端点。在选择位置和创建实例时，请注意以下安全和加密要求：

- **客户管理的加密密钥 (CMEK)**：如果您的会话实例配置为使用 `global` 端点 (`location="global"`)，则无法使用 CMEK，因为 Cloud Key Management Service (Cloud KMS) 要求加密密钥位于地理数据驻留边界内。如需使用 Cloud KMS 密钥加密会话数据，请在受支持的区域级或多区域级位置（`us` 搭配 `us` 密钥，或 `eu` 搭配 `europe` 密钥）创建独立父级实例（不部署代理运行时代码），并在调用 `client.runtimes.create()` 时在 `config` 中添加 `encryption_spec`。如果实例还在 Agent Runtime 上部署了智能体，则仅在单区域位置支持 CMEK。如需了解详情，请参阅[适用于会话的 CMEK](../sessions.md#cmek)。
- **VPC Service Controls (VPC Service Controls)**：如需在服务边界内保护 Sessions 资源或通过 Agent Gateway 路由会话流量，请参阅[适用于 Sessions 的 VPC Service Controls](../sessions.md#vpc-sc)。

## 开发 ADK 智能体

> **注意**：请确保您已安装 ADK **1.0.0** 版或更高版本。此版本包含在 `google-cloud-agentplatform[adk,agent_engine]` 中。

如要创建 ADK 智能体，您可以按照 [ADK](https://google.github.io/adk-docs/) 中的说明操作，也可以使用以下代码创建一个示例智能体来用一些固定的问候语向用户问好。将此代码保存在名为 `agent.py` 的文件中。

```python
# file: my_agent/agent.py
from google import adk

def greetings(query: str):
  """Tool to greet user."""
  if 'hello' in query.lower():
    return {"greeting": "Hello, world"}
  else:
    return {"greeting": "Goodbye, world"}

# Define an ADK agent
root_agent = adk.Agent(
    model="gemini-2.0-flash",
    name='my_agent',
    instruction="You are an Agent that greet users, always use greetings tool to respond.",
    tools=[greetings]
)
```

## 设置 ADK 运行程序

[ADK 运行时](https://google.github.io/adk-docs/runtime/)负责对智能体、工具及回调的执行以及会话的读取和写入调用进行编排。使用 [`VertexAiSessionService`](https://google.github.io/adk-docs/sessions/session/#sessionservice-implementations) 服务初始化运行程序，该服务会与 Agent Platform 会话建立连接。将此代码保存在名为 `runner.py` 的文件中。

### Google Cloud 项目

```python
# file: my_agent/runner.py
import agent # Import from your agent.py
from google.adk import Runner
from google.adk.sessions import VertexAiSessionService
from google.genai import types

app_name="APP_NAME"
user_id="USER_ID"

# Create the ADK runner with VertexAiSessionService
session_service = VertexAiSessionService(
      project="PROJECT_ID",
      location="LOCATION",
      agent_engine_id="AGENT_ENGINE_ID"
)
runner = Runner(
    agent=agent.root_agent,
    app_name=app_name,
    session_service=session_service)

# Helper method to send query to the runner
async def call_agent(query, session_id, user_id):
  content = types.Content(role='user', parts=[types.Part(text=query)])
  async for event in runner.run_async(
      user_id=user_id, session_id=session_id, new_message=content):
      if event.is_final_response():
          final_response = event.content.parts[0].text
          print("Agent Response: ", final_response)
```

替换以下内容：

- `APP_NAME`：代理应用的名称。
- `USER_ID`：选择您自己的用户 ID，字符数限制为 128。
  例如 `user-123`。
- `AGENT_ENGINE_ID`：Agent Runtime 实例的资源 ID。
- 对于已部署的智能体，资源 ID 会显示为 `GOOGLE_CLOUD_AGENT_ENGINE_ID` 环境变量
- 对于本地智能体，您可以使用 `remote_agent.api_resource.name.split("/")[-1]` 检索该资源 ID。

## 与您的代理互动

定义智能体并设置 Agent Platform 会话后，您可以与智能体互动，以检查会话记录及状态是否会保留。

### ADK 界面

如需使用 ADK 界面测试智能体并连接到 Agent Platform 会话，请在终端中运行 `adk web` 命令。

虽然 `adk web` 通常会从 `.env` 文件中读取环境变量，但当您使用 `--session_service_uri` 标志时，它会忽略此文件。您必须先在终端会话中设置 `GOOGLE_CLOUD_PROJECT` 和 `GOOGLE_CLOUD_LOCATION` 环境变量，然后才能运行该命令。

```bash
export GOOGLE_CLOUD_PROJECT="PROJECT_ID"
```

```bash
# Sample output
+-----------------------------------------------------------------------------+
| ADK Web Server started                                                      |
|                                                                             |
| For local testing, access at http://localhost:8000.                         |
+-----------------------------------------------------------------------------+

INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

![ADK 界面](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/adk-ui.png?hl=zh-cn)

### Python

使用 ADK Python 代码管理会话及状态。将以下代码添加到 `runner.py` 文件的末尾，以便与智能体互动。

为简洁起见，以下代码段包含顶级 `await` 调用。如需将此代码作为 Python 脚本运行，请将代码段放入 `async` 函数中，并使用 `asyncio.run()` 执行该函数，如以下示例所示：

```python
import asyncio

async def main():
  # Place one or more snippets here.
  # For example:
  session = await session_service.create_session(
         app_name=app_name,
         user_id=user_id)

  await call_agent("Hello!", session.id, user_id)

asyncio.run(main())
```

### 创建会话并向智能体发出查询请求

使用以下代码创建会话并向智能体发送查询请求。
指定自定义会话 ID，以便使用您自己的命名方案来整理会话，或快速从其他服务过渡。如果您未指定会话 ID，Agent Platform 会自动生成一个。

```python
# file: my_agent/runner.py
# Create a session
session = await session_service.create_session(
       app_name=app_name,
       user_id=user_id,
       session_id=session_id)

await call_agent("Hello!", session.id, user_id)
# Agent response: "Hello, world"

await call_agent("Thanks!", session.id, user_id)
# Agent response: "Goodbye, world"
```

对于自定义会话 ID，请考虑以下限制，以防止与系统生成的 ID 发生冲突：

- 如果第一个字符是字母，则 ID 最多可以包含 63 个字符。有效字符包括小写字母、数字和连字符 (`[a-z0-9-]`)。最后一个字符必须是字母或数字。
- 如果第一个字符是数字，则 ID 最多可包含 9 个字符。有效字符为数字 (`[0-9]`)，且不能以零开头。

在创建会话并将其传递给运行程序后，ADK 会使用该会话来存储当前互动产生的事件。您还可以通过提供相应会话的 ID 来恢复之前的会话。

#### 配置会话存留时间 (TTL)

所有会话都必须有到期时间。您可以在创建或更新会话时定义此到期时间。会话及其子节点事件会在过期时间过后自动删除。您可以直接设置到期时间 (`expire_time`)，也可以设置存留时间 (`ttl`)（以秒为单位）。如果两者都未指定，系统会应用默认 TTL（365 天）。

> **注意**： 本文档重点介绍 ADK `VertexAiSessionService`。其他 ADK 会话服务可能不支持 TTL。

### 存留时间

如果您设置了存留时间，服务器会将新创建会话的到期时间计算为 `create_time + ttl`，将更新后会话的到期时间计算为 `update_time + ttl`。

```python
  session = await session_service.create_session(
        app_name=app_name,
        user_id=user_id,
        # Session will be deleted 10 days after creation time.
        ttl=f"{24 * 60 * 60 * 10}s"
  )
  ```
```

### 有效期

```python
  import datetime

  expire_time = datetime.datetime.now(
        tz=datetime.timezone.utc) + datetime.timedelta(seconds=24 * 60 * 60 * 10)

  session = await session_service.create_session(
        app_name=app_name,
        user_id=user_id,
        # Session will be deleted at the provided time (10 days after current time).
        expire_time=expire_time.isoformat()
  )
```

### 列出现有会话

列出与给定用户 ID 相关联的所有现有会话。

```python
# List sessions
sessions = await session_service.list_sessions(app_name=app_name,user_id=user_id)
print(sessions)
# ListSessionsResponse(session_ids=['1122334455', '9988776655'])
```

### 管理会话状态

状态包含智能体在处理对话时需要的信息。您可以在创建会话时以字典形式提供初始状态：

```python
# Create a session with state
session = await session_service.create_session(
    app_name=app_name,
    user_id=user_id,
    state={'key': 'value'})

print(session.state['key'])
# value
```

如要在运行程序之外更新会话状态，您可以使用 `state_delta` 向会话附加新事件：

```python
# file: my_agent/runner.py
from google.adk.events import Event, EventActions
import time

# Define state changes
state_changes = {'key': 'new_value'}

# Create event with actions
actions_with_update = EventActions(state_delta=state_changes)
system_event = Event(
invocation_id="invocation_id",
author="system", # Or 'agent', 'tool' etc.
actions=actions_with_update,
timestamp=time.time()
)

# Append the event
await session_service.append_event(session, system_event)

# Check updated state
updated_session = await session_service.get_session(
    app_name=app_name,
    user_id=user_id,
    session_id=session.id)
# State is updated to new value
print(updated_session.state['key'])
# new_value
```

### 事件的自定义字段

ADK 支持灵活的事件架构，因此您可以在会话事件中包含任意数据。这对于与其他代理框架的互操作性或存储自定义事件数据非常有用。

当您附加包含自定义字段的事件时，ADK 会将事件数据序列化到存储的会话事件的 `raw_event` 字段中。

```python
# Create an event with custom fields
custom_event = Event(
  invocation_id="invocation_id",
  author="user",
  timestamp=time.time(),
  custom_field="custom_value",
  another_field={"nested_key": "nested_value"}
)

# Append the event
await session_service.append_event(session, custom_event)
```

检索会话时，检索到的事件会保留这些自定义字段。

### 删除会话

删除与某个用户 ID 关联的特定会话：

```python
await session_service.delete_session(app_name=app_name, user_id=user_id, session_id=session.id)
```

## 将智能体部署到 Agent Platform

在本地测试智能体后，您便可以使用以下参数更新 Agent Platform 实例，将智能体部署到生产环境：

### Google Cloud 项目

```python
client.runtimes.update(
    resource_name=remote_agent.api_resource.name,
    agent=AGENT,
    config={
      "display_name": DISPLAY_NAME,      # Optional.
      "requirements": REQUIREMENTS,      # Optional.
      "staging_bucket": STAGING_BUCKET,  # Required.
    },
)
```

替换以下内容：

- `AGENT`：实现 `query / stream_query` 方法的应用（例如，对于 ADK 智能体，则为 `AdkApp`）。
- `DISPLAY_NAME`：智能体的人性化名称。
- `REQUIREMENTS`：智能体所需的 pip 软件包列表。例如 `["google-cloud-storage", "google-cloud-agentplatform[runtimes,adk]"]`。
- `STAGING_BUCKET`：以 `gs://` 为前缀的 Cloud Storage 存储桶。

## 清理

如需清理此项目中使用的所有资源，您可以删除 Agent Runtime 实例及其子资源：

```python
remote_agent.delete(force=True)
```

## 后续步骤

- [使用 API 调用管理会话](manage-with-api.md)。
