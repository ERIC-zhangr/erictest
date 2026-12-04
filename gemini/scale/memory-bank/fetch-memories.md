---
title: "提取记忆内容"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories?hl=zh-cn
---

借助 Agent Platform 记忆库，您可以根据需要使用不同的操作检索存储的记忆。您可以提取单条记忆、列出和过滤记忆，或通过相似度搜索执行基于范围的检索。

本文档介绍了如何在 Google Cloud 控制台中或使用 Agent Platform SDK 提取和检查记忆。

如果您使用智能体开发套件 (ADK)，智能体可以自动为您编排这些调用。请参阅[使用 ADK 快速入门](adk-quickstart.md)。

## 准备工作

如需完成本页面中的步骤，您必须先完成[设置记忆库](setup.md)中的步骤。

## 提取操作

您可以通过以下方式获取生成的回忆：

- [获取记忆](../../index.md#get-memory)：使用 Agent Platform SDK 获取单个记忆的完整内容。
- [检索记忆](../../index.md#scope-based)：使用 Agent Platform SDK，通过基于范围的记忆检索功能检索记忆。使用相似度搜索功能检索记忆，或检索范围内的所有记忆。
- [列出记忆](../../index.md#list-memories)：在Google Cloud 控制台中或使用 Agent Platform SDK 列出和过滤记忆。

### 获取记忆内容

使用 `GetMemories` 获取单个记忆的完整内容：

```python
memory = client.memory_banks.memories.get(
    name="MEMORY_NAME")
```

替换以下内容：

- `MEMORY_NAME`：完全限定的记忆名称，格式为“projects/…/locations/…/reasoningEngines/…/memories…”。

### 使用基于范围的检索功能提取记忆

您可以使用 `RetrieveMemories` 检索特定范围内的记忆。系统只会返回与检索请求具有完全相同范围（不考虑顺序）的记忆。例如，您可以使用 `{"user_id": "123"}` 检索范围限定为特定用户的所有记忆。如果未返回任何记忆，则表示记忆库中没有针对所提供范围的任何记忆。

记忆的范围在生成或创建记忆时定义，且不可变。

您可以使用 `RetrieveMemories` 针对特定范围执行以下操作：

- [使用相似度搜索功能检索记忆](../../index.md#similarity-search)
- [检索所有记忆](../../index.md#retrieve-all)

#### 使用相似度搜索功能检索记忆

如果您在特定范围内有许多记忆，则可以通过提供相似性搜索参数，使用相似性搜索仅检索最相似的记忆。执行相似度搜索时，记忆库只会考虑与请求具有完全相同范围的记忆。相似度搜索会比较记忆事实与请求的搜索查询之间的嵌入向量。

返回的记忆按相似度从高（欧几里得距离最短）到低（欧几里得距离最长）排序：

```python
results = client.memory_banks.memories.retrieve(
    name=memory_bank.name,
    scope=SCOPE,
    similarity_search_params={
        "search_query": "QUERY",
        # Optional. Defaults to 3.
        "top_k": 3
    }
)
# RetrieveMemories returns a pager. You can use `page` to retrieve memories.

results.page

"""
Returns:

[
    RetrieveMemoriesResponseRetrievedMemory(
      memory=Memory(
        name="projects/.../locations/.../reasoningEngines/.../memories/...",
        ...
        fact="This is a fact."
      },
      distance=0.5
    ),
    RetrieveMemoriesResponseRetrievedMemory(
      memory=Memory(
        name="projects/.../locations/.../reasoningEngines/.../memories/...",
        ...
        fact="This is another fact."
      },
      distance=0.7
    ),
]
"""
```

替换以下内容：

- `QUERY`：要执行相似度搜索的查询。例如，您可以使用对话中用户的最后一轮发言作为查询。
- `SCOPE`：一个字典，用于表示相似度搜索的范围。例如 `{"user_id": "123"}`。系统只会考虑与请求具有相同范围的记忆。

#### 检索所有记忆

如果未提供相似度搜索参数，`RetrieveMemories` 会返回具有所提供范围的所有记忆，无论它们与当前对话的相似度如何。

> **警告：**在不使用相似度搜索功能的情况下检索所有记忆可能会返回多个页面。对 `RetrieveMemories` 响应调用 `list()` 会触发所有页面的自动分页。对于大型集合，请直接使用 `response.page` 一次提取一页内容，并防止发生意外调用。

```python
results = client.memory_banks.memories.retrieve(
    name=memory_bank.name,
    scope=SCOPE
)
# RetrieveMemories returns a pager. You can use `page` to retrieve up to 100 memories per page.

results.page

"""
Returns:

[
    RetrieveMemoriesResponseRetrievedMemory(
      memory=Memory(
        name="projects/.../locations/.../reasoningEngines/.../memories/...",
        ...
        fact="This is a fact."
      }
    ),
    RetrieveMemoriesResponseRetrievedMemory(
      memory=Memory(
        name="projects/.../locations/.../reasoningEngines/.../memories/...",
        ...
        fact="This is another fact."
      }
    ),
]
"""
```

替换以下内容：

- `SCOPE`：一个字典，用于表示检索范围。例如 `{"user_id": "123"}`。系统只会返回与请求具有相同范围的记忆。

### 列出记忆

您可以在 Google Cloud 控制台中或使用 Agent Platform SDK 列出和检查记忆。

### 控制台

如需在 Google Cloud 控制台中查看和过滤记忆（需要 `aiplatform.memories.list`，包含在 `roles/aiplatform.memoryViewer` 和 `roles/aiplatform.memoryUser` 中），请执行以下操作：

1. 在 Google Cloud 控制台中打开您的实例：

  - **独立记忆库实例**：前往 Agent Platform **记忆库**页面，然后点击您的实例。

    [前往记忆库](https://console.cloud.google.com/agent-platform/memory-bank?hl=zh-cn)
  - **在 Agent Runtime 上部署的智能体**：前往 Agent Platform **Deployments**（部署）页面，然后点击您的智能体。

    [前往“部署”页面](https://console.cloud.google.com/agent-platform/runtimes?hl=zh-cn)

2. 打开**回忆**标签页。默认情况下，**非结构化**视图会显示一个记忆表（**范围**、**资源名称**、**事实**、**创建时间**和**更新时间**）。
3. 可选：过滤或管理回忆：

  - **按范围过滤**：在过滤条件栏中输入 `key:value` 对（例如 `user_id:123`），或点击任意行中的范围条状标签。
  - **查看结构化配置文件**：切换到**结构化**并选择完整范围，或在**非结构化**中应用范围过滤条件，然后点击**搜索结构化记忆**。如需了解详情，请参阅[内存配置文件](profiles.md#inspect-profiles)。
  - **修改、检查修订版本或删除**：点击记忆行中的**更多操作**菜单 (more_vert)，然后选择**修改**、**查看修订版本**或**删除**。

### Agent Platform SDK

> **警告：**对 `ListMemories` 响应调用 `list()` 会触发所有页面的自动分页。对于大型集合，请直接使用 `response.page` 一次提取一页内容，并防止发生意外调用。

使用 `ListMemories` 列出记忆库中的记忆，而不进行基于范围的过滤。对于基于范围的检索，请改用 [`RetrieveMemories`](../../index.md#scope-based)。不建议将 `ListMemories` 用于低延迟检索。

```python
pager = client.memory_banks.memories.list(name=memory_bank.name)
for page in pager:
  print(page)
```

## 过滤回忆

本部分介绍了如何使用过滤条件来限制提取哪些记忆。您可以按以下条件进行过滤：

- 使用 `filter_groups` 属性进行[基于范围的检索](../../index.md#scope-based)的元数据。
- 使用 `filter` 的系统字段。系统字段包括回忆的 `topics`、`create_time`、`update_time` 和 `fact`。

在同一请求中，可以同时使用元数据和系统字段过滤。

### 按元数据过滤

> **注意：**只有[基于范围的检索](../../index.md#scope-based)和[清除记忆](api-quickstart.md#purge-memories)支持按元数据过滤。

在创建、更新或生成记忆时，您可以为存储的记忆应用结构化元数据：

```python
import datetime

from agentplatform import types

metadata = {
    "my_string_key": types.MemoryMetadataValue(string_value="my_string_value"),
    "my_double_key": types.MemoryMetadataValue(double_value=123.456),
    "my_boolean_key": types.MemoryMetadataValue(bool_value=True),
    "my_timestamp_key": types.MemoryMetadataValue(
        timestamp_value=datetime.datetime(
            2027, 1, 1, 12, 30, 00, tzinfo=datetime.timezone.utc
        )
    ),
}

client.memory_banks.memories.create(
  ...,
  config={"metadata": metadata}
)

client.memory_banks.memories.update(
  ...,
  config={"metadata": metadata}
)

client.memory_banks.memories.generate(
  ...,
  config={"metadata": metadata}
)
```

使用 `filter_groups` 属性检索记忆时，您可以根据此元数据进行过滤。元数据过滤器以[析取范式 (DNF)](https://en.wikipedia.org/wiki/Disjunctive_normal_form) 定义，它是 AND 的 OR 逻辑表达式。

例如，以下请求将检索包含元数据（`{"my_string_key": {"string_value": "my_value"}}` 且 `{"my_double_key": {"double": 1.23}}`）或 `{"my_string_key": {"string_value": "other"}}` 的记忆。

### 字典

```python
results = client.memory_banks.memories.retrieve(
  ...,
  config={
    # Each element of `filter_groups` is combined using OR logic.
    "filter_groups": [
      {
        # Each element of `filters` is combined using AND logic.
        "filters": [
          {
            "key": "my_string_key",
            "value": {"string_value": "my_value"}
          },
          {
            "key": "my_double_key",
            "value": {"double_value": 1.23}
          }
        ]
      },
      {
        "filters": [
          {
            "key": "my_string_key",
            "value": {"string_value": "other"}
          }
        ]
      }
    ]
  }
)
```

### 基于类

```python
from agentplatform import types

results = client.memory_banks.memories.retrieve(
  ...,
  config=types.RetrieveMemoriesConfig(
    # Each element of `filter_groups` is combined using OR logic.
    filter_groups=[
      types.MemoryConjunctionFilter(
        # Each element of `filters` is combined using AND logic.
        filters=[
          types.MemoryFilter(
            key="my_string_key",
            value=types.MemoryMetadataValue(string_value="my_value")
          ),
          types.MemoryFilter(
            key="my_double_key",
            value=types.MemoryMetadataValue(double_value=1.23)
          )
        ]
      ),
      types.MemoryConjunctionFilter(
        filters=[
          types.MemoryFilter(
            key="my_string_key",
            value=types.MemoryMetadataValue(string_value="other")
          )
        ]
      )
    ]
  )
)
```

### 按系统字段过滤

您可以使用 `filter` 属性对系统字段进行过滤，该属性需要使用 [EBNF](https://google.aip.dev/assets/misc/ebnf-filtering.txt) 语法的字符串值。系统字段包括 `create_time`、`update_time`、`fact` 和 [`topics`](../../index.md#topic-filter)。

在构建过滤条件字符串时，EBNF 语法有以下要求：

- 如需组合使用过滤条件，请使用 `AND` 和 `OR`。
- 字符串应使用英文双引号 `"`。
- 日期时间字段（如 `create_time`）使用表示 ISO 8601 日期时间的双引号字符串或表示自 Unix 纪元以来的微秒数的数值字段。

例如，以下过滤条件可用于提取 `fact` 包含子字符串“allergies”且 `update_time` 在 2026 年 1 月 1 日之后的记忆。

```python
filter_string = 'fact=~".*allergies.*" AND update_time>="2026-01-01T00:00:00Z"'

client.memory_banks.memories.retrieve(
  ...,
  config={"filter": filter_string}
)

client.memory_banks.memories.list(
  ...,
  config={"filter": filter_string}
)
```

#### 按主题过滤

生成的记忆会自动标记相关的[记忆主题](generate-memories.md#memory-topics)。

如需按受管理的主题进行过滤，请使用 `topics.managed_memory_topic` 作为字段名称，并使用预期的 `ManagedTopicEnum` 作为值，例如 `topics.managed_memory_topic: USER_PREFERENCES`。

如需按自定义主题进行过滤，请使用 `topics.custom_memory_topic_label` 作为字段名称，并使用预期主题的标签作为值，例如 `topics.custom_memory_topic_label: custom-label`。

```python
filter_string = "topics.managed_memory_topic: USER_PREFERENCES " + \
"OR topics.custom_memory_topic_label: custom-label"

client.memory_banks.memories.retrieve(
  ...,
  config={"filter": filter_string}
)

client.memory_banks.memories.list(
  ...,
  config={"filter": filter_string}
)
```
