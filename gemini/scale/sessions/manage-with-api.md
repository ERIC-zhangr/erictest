---
title: "使用 Google Cloud 控制台或 API 调用管理会话"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-api?hl=zh-cn
---

本部分介绍了如何使用 Agent Platform 会话通过 Google Cloud 控制台或直接 API 调用来管理会话。如果您不想使用 ADK 代理来管理会话，可以使用 Google Cloud 控制台或直接调用 API。

如需使用 ADK 代理管理会话，请参阅[使用智能体开发套件 (ADK) 管理会话](manage-with-adk.md)。

## 创建 Agent Runtime 实例

如需访问 Agent Platform 会话，您首先需要使用 Agent Runtime 实例。您无需部署任何代码即可开始使用会话。如果您之前使用过 Agent Runtime，那么创建 Agent Runtime 实例只需几秒钟，无需部署任何代码。如果您是首次使用 Agent Runtime，则可能需要更长时间。

如果您没有现有的 Agent Runtime 实例，请使用以下代码创建一个：

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION"
)
# If you don't have an Agent Runtime instance already, create an instance.
remote_agent = client.runtimes.create()

# Optionally, print out the Agent Runtime resource name. You will need the
# resource name to interact with Sessions later on.
print(remote_agent.api_resource.name)
```

替换以下内容：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：您的区域。 请参阅会话的[受支持的国家/地区](../../resources/agent-locations.md)。

### 多区域、全球和企业级安全选项

会话支持区域级、多区域级（`us` 和 `eu`）以及全球 (`global`) 端点。在选择位置和创建实例时，请注意以下安全和加密要求：

- **客户管理的加密密钥 (CMEK)**：如果您的会话实例配置为使用 `global` 端点 (`location="global"`)，则无法使用 CMEK，因为 Cloud Key Management Service (Cloud KMS) 要求加密密钥位于地理数据驻留边界内。如需使用 Cloud KMS 密钥加密会话数据，请在受支持的区域级或多区域级位置（`us` 搭配 `us` 密钥，或 `eu` 搭配 `europe` 密钥）创建独立父级实例（不部署代理运行时代码），并在创建父级实例时传递 `encryption_spec`。在 Agent Runtime 上部署智能体的实例仅在单区域位置支持 CMEK。如需了解详情，请参阅[适用于会话的 CMEK](../sessions.md#cmek)。
- **VPC Service Controls (VPC Service Controls)**：如需在服务边界内保护 Sessions 资源或通过 Agent Gateway 路由会话流量，请参阅[适用于 Sessions 的 VPC Service Controls](../sessions.md#vpc-sc)。

## 列出会话

列出与 Agent Runtime 实例关联的会话。

### 控制台

对于已部署的智能体，您可以使用 Google Cloud 控制台列出与智能体关联的会话：

1. 在 Google Cloud 控制台中，前往 Agent Platform **部署**页面。

   [前往“部署”页面](https://console.cloud.google.com/agent-platform/runtimes?hl=zh-cn)

   属于所选项目的 Agent Engine 实例会显示在列表中。您可以使用**过滤条件**字段，按指定列过滤列表。
2. 点击 Agent Engine 实例的名称。
3. 点击**会话**标签页。系统会按 ID 显示会话列表。

### Python

```python
for session in client.sessions.list(
    name=remote_agent.api_resource.name,  # Required
):
    print(session)

# To list sessions for a specific user:
for session in client.sessions.list(
    name=remote_agent.api_resource.name,  # Required
    config={"filter": "user_id=USER_ID"},
):
    print(session)
```

- `USER_ID`：选择您自己的用户 ID，字符数限制为 128。
  例如 `user-123`。

默认情况下，`client.sessions.list` 会返回按创建时间降序排序的会话 (`create_time desc`)。当活跃会话同时更新时，此默认顺序可保持分页稳定。Python SDK 不会公开 `order_by` 选项。如需按其他字段排序，请使用 REST API。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：您在其中创建 Agent Engine 实例的区域。
- `AGENT_ENGINE_ID`：Agent Engine 实例的资源 ID。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions" | Select-Object -Expand Content
```

您应该会看到返回的会话列表。

（可选）如需列出特定用户的会话，您可以添加查询参数 `?filter=user_id=\"USER_ID\"`，其中 `USER_ID` 是您要查询的用户的 ID。

如需对返回的会话进行排序，请添加查询参数 `?orderBy=ORDER_BY`，其中 `ORDER_BY` 为 `create_time`、`update_time` 或 `display_name`。您可以附加 `%20desc` 以按降序排序，例如 `?orderBy=create_time%20desc`。如果您省略 `orderBy`，API 会返回按 `create_time desc` 排序的会话。在并发更新期间对会话进行分页时，请使用 `create_time desc`，这样更新就不会跨页面边界移动会话。

## 创建会话

创建与用户 ID 关联的会话。

### 控制台

对于已部署的代理，您可以使用 Google Cloud 控制台创建会话：

1. 在 Google Cloud 控制台中，前往 Agent Platform **部署**页面。

   [前往“部署”页面](https://console.cloud.google.com/agent-platform/runtimes?hl=zh-cn)

   属于所选项目的 Agent Engine 实例会显示在列表中。您可以使用**过滤条件**字段，按指定列过滤列表。
2. 点击 Agent Engine 实例的名称。
3. 点击**试用区**标签页。
4. 点击**新会话**以创建新会话。

### Python

```python
session = client.sessions.create(
    name=remote_agent.api_resource.name,  # Required
    user_id=USER_ID, # Required
    session_id=SESSION_ID,
)
```

其中，`USER_ID` 是您定义的用户 ID。例如 `user-123`。

对于 `SESSION_ID`，请考虑以下限制，以防止与系统生成的 ID 发生冲突：

- 如果第一个字符是字母，则 ID 的长度最多可为 63 个字符。
  有效字符包括小写字母、数字和连字符 (`[a-z0-9-]`)。最后一个字符必须是字母或数字
- 如果第一个字符是数字，则 ID 最多可包含 9 个字符。
  有效字符为数字 (`[0-9]`)，且不能以零开头。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：您在其中创建 Agent Engine 实例的区域。
- `AGENT_ENGINE_ID`：Agent Engine 实例的资源 ID。
- `USER_ID`：您定义的用户 ID。例如 `sessions-agent`。
- `SESSION_ID`：您定义的会话 ID。例如 `my-custom-session`。

  为防止与系统生成的 ID 发生冲突，请在指定自定义会话 ID 时遵循以下限制：

  HTTP 方法和网址：

  ```
  POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions
  ```

  请求 JSON 正文：

  ```
  {
    "userId": USER_ID
  }
  ```

  如需发送请求，请选择以下方式之一：

  #### curl

  > **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

  将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

  ```
  curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions"
  ```

  #### PowerShell

  > **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

  将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

  ```
  $cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions" | Select-Object -Expand Content
  ```

  您应该会收到一个长时间运行的操作，您可以查询该操作以检查会话的创建状态。

  - 如果第一个字符是字母，则 ID 的长度最多可为 63 个字符。
          有效字符包括小写字母、数字和连字符 (`[a-z0-9-]`)。最后一个字符必须是字母或数字。
  - 如果第一个字符是数字，则 ID 最多可包含 9 个字符。
          有效字符为数字 (`[0-9]`)，且不能以零开头。

### 配置会话存留时间 (TTL)

所有会话都必须有到期时间。您可以在创建或更新会话时定义此到期时间。会话及其子节点事件会在过期时间过后自动删除。您可以直接设置到期时间 (`expire_time`)，也可以设置存留时间 (`ttl`)（以秒为单位）。如果两者都未指定，系统会应用默认 TTL（365 天）。

### 存留时间

如果您设置了存留时间，服务器会将新创建会话的到期时间计算为 `create_time + ttl`，将更新后会话的到期时间计算为 `update_time + ttl`。

```python
client.sessions.create(
    name=remote_agent.api_resource.name,  # Required
    user_id=USER_ID, # Required
    config={
        # Session will be deleted 10 days after creation time.
        "ttl": f"{24 * 60 * 60 * 10}s"
    }
)
```

### 有效期

```python
import datetime

client.sessions.create(
    name=remote_agent.api_resource.name,  # Required
    user_id=USER_ID, # Required
    config={
        # Session will be deleted at the provided time (10 days after current time).
        "expire_time": datetime.datetime.now(tz=datetime.timezone.utc) + datetime.timedelta(seconds=24 * 60 * 60 * 10),
    }
)
```

## 获取会话

获取与 Agent Platform 实例关联的特定会话。

### 控制台

对于已部署的代理，您可以使用 Google Cloud 控制台创建会话：

1. 在 Google Cloud 控制台中，前往 Agent Platform **部署**页面。

   [前往“部署”页面](https://console.cloud.google.com/agent-platform/runtimes?hl=zh-cn)

   属于所选项目的 Agent Engine 实例会显示在列表中。您可以使用**过滤条件**字段，按指定列过滤列表。
2. 点击 Agent Engine 实例的名称。
3. 点击**试用区**标签页。
4. 点击**会话**标签页。系统会按 ID 显示会话列表。
5. 点击要查看其详细信息的会话。

### Python

```python
session = client.sessions.get(
    name='projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID',  # Required
    user_id=USER_ID, # Required
)
# session.name will correspond to
#   'projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID'
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：您在其中创建 Agent Engine 实例的区域。
- `AGENT_ENGINE_ID`：Agent Engine 实例的资源 ID。
- `SESSION_ID`：您要检索的会话的资源 ID。您可以从创建会话时收到的响应中获取会话 ID。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID" | Select-Object -Expand Content
```

在响应中，您应该会看到有关会话的信息。

## 删除会话

删除与 Agent Platform 实例关联的会话。

### 控制台

对于已部署的代理，您可以使用 Google Cloud 控制台删除与代理关联的会话：

1. 在 Google Cloud 控制台中，前往 Agent Platform **部署**页面。

   [前往“部署”页面](https://console.cloud.google.com/agent-platform/runtimes?hl=zh-cn)

   属于所选项目的 Agent Engine 实例会显示在列表中。您可以使用**过滤条件**字段，按指定列过滤列表。
2. 点击 Agent Engine 实例的名称。
3. 点击**会话**标签页。系统会按 ID 显示会话列表。
4. 点击要删除的会话对应的**更多操作**菜单 (more_vert)。
5. 点击**删除**。
6. 点击**删除会话**。

### Python

```python
client.sessions.delete(name=session.name)
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：要在其中创建 Example Store 实例的区域。
- `AGENT_ENGINE_ID`：Agent Engine 实例的资源 ID。
- `SESSION_ID`：您要检索的会话的资源 ID。

HTTP 方法和网址：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X DELETE \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method DELETE `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID" | Select-Object -Expand Content
```

您应该会收到一个成功的状态代码 (2xx) 和一个空响应。

## 列出会话中的事件

列出与 Agent Platform 实例关联的会话中的事件。

### 控制台

对于已部署的代理，您可以使用 Google Cloud 控制台创建会话：

1. 在 Google Cloud 控制台中，前往 Agent Platform **部署**页面。

   [前往“部署”页面](https://console.cloud.google.com/agent-platform/runtimes?hl=zh-cn)

   属于所选项目的 Agent Engine 实例会显示在列表中。您可以使用**过滤条件**字段，按指定列过滤列表。
2. 点击 Agent Engine 实例的名称。
3. 点击**试用区**标签页。
4. 点击**会话**标签页。系统会按 ID 显示会话列表。
5. 点击要查看其详细信息的会话。
6. 点击**事件**标签页，查看与会话关联的事件。

### Python

```python
for session_event in client.sessions.events.list(
    name=session.name,
):
    print(session_event)
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：您在其中创建 Agent Engine 实例的区域。
- `AGENT_ENGINE_ID`：Agent Engine 实例的资源 ID。
- `SESSION_ID`：您要检索的会话的资源 ID。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID/events
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID/events"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID/events" | Select-Object -Expand Content
```

在响应中，您应该会看到与您的会话关联的事件列表。

## 向会话附加事件

将事件附加到与 Agent Platform 实例关联的会话。

### 控制台

对于已部署的代理，您可以使用 Google Cloud 控制台创建会话：

1. 在 Google Cloud 控制台中，前往 Agent Platform **部署**页面。

   [前往“部署”页面](https://console.cloud.google.com/agent-platform/runtimes?hl=zh-cn)

   属于所选项目的 Agent Engine 实例会显示在列表中。您可以使用**过滤条件**字段，按指定列过滤列表。
2. 点击 Agent Engine 实例的名称。
3. 点击**试用区**标签页。
4. 点击**会话**标签页。系统会按 ID 显示会话列表。
5. 点击要查看其详细信息的会话。
6. 点击**事件**标签页，查看与会话关联的事件。
7. **输入消息**，然后按 Enter 键向会话添加新事件。

### Python

```python
import datetime

client.sessions.events.append(
    name=session.name,
    author="user",                                              # Required.
    invocation_id="1",                                          # Required.
    timestamp=datetime.datetime.now(tz=datetime.timezone.utc),  # Required.
    config={
        "content": {
            "role": "user",
            "parts": [{"text": "hello"}]
        },
    },
)
```

或者，您也可以使用 `raw_event` 字段在会话事件中包含任意数据。这对于与其他代理框架的互操作性或存储自定义事件数据非常有用。

```python
client.sessions.events.append(
    name=session.name,
    author="user",                                              # Required.
    invocation_id="1",                                          # Required.
    timestamp=datetime.datetime.now(tz=datetime.timezone.utc),  # Required.
    config={
        "raw_event": {
            "content": "hello",
            "custom_field": "custom_value"
        },
    },
)
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：您在其中创建 Agent Engine 实例的区域。
- `AGENT_ENGINE_ID`：Agent Engine 实例的资源 ID。
- `USER_ID`：您定义的用户 ID。例如 `sessions-agent`。
- `SESSION_ID`：您定义的会话 ID。例如 `my-custom-session`。

  为防止与系统生成的 ID 发生冲突，请在指定自定义会话 ID 时遵循以下限制：

  HTTP 方法和网址：

  ```
  POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions
  ```

  请求 JSON 正文：

  ```
  {
    "userId": USER_ID
  }
  ```

  如需发送请求，请选择以下方式之一：

  #### curl

  > **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

  将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

  ```
  curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions"
  ```

  #### PowerShell

  > **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

  将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

  ```
  $cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions" | Select-Object -Expand Content
  ```

  您应该会收到一个长时间运行的操作，您可以查询该操作以检查会话的创建状态。

  - 如果第一个字符是字母，则 ID 的长度最多可为 63 个字符。
          有效字符包括小写字母、数字和连字符 (`[a-z0-9-]`)。最后一个字符必须是字母或数字。
  - 如果第一个字符是数字，则 ID 最多可包含 9 个字符。
          有效字符为数字 (`[0-9]`)，且不能以零开头。

## 清理

如需清理此项目中使用的所有资源，您可以删除 Agent Platform 实例及其子资源：

```python
remote_agent.delete(force=True)
```
