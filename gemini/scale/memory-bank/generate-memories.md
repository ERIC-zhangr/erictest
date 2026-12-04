---
title: "生成记忆"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories?hl=zh-cn
---

借助 Agent Platform 记忆库，您可以根据用户与智能体之间的对话构建长期记忆。此过程会在触发时自动进行，提取有价值的信息以供未来互动使用。

本文档介绍了记忆生成的工作原理、如何使用主题自定义记忆提取，以及如何触发记忆生成请求。

如需了解如何设置环境，请参阅[为 Memory Bank 进行设置](setup.md)。

## 了解记忆生成

> **重要提示：**并非所有用户代理互动都会导致系统创建或更新记忆。记忆库只会持久保存被认为对未来互动有价值的信息。

> **注意：**虽然记忆库已收到排除敏感或个人数据的指令，但系统并非万无一失。因此，您应该假设系统可能仍会存储一些敏感信息或个人信息，并且不应仅依赖此功能来滤除此类数据。

记忆库会从源数据中提取记忆，并通过不断添加、更新和移除记忆，为特定记忆集合（由 `scope` 定义）自行整理记忆。

触发记忆生成时，记忆库会执行以下操作：

- **提取**：从用户与智能体的对话中提取有关用户的信息。只有与实例的至少一个[记忆主题](../../index.md#memory-topics)匹配的信息才会被持久保存。
- **整合**：根据提取的信息，确定是否应删除或更新具有相同范围的现有记忆。记忆库会检查新记忆是否与现有记忆重复或矛盾，然后再进行合并。如果现有记忆与新信息不重叠，系统会创建新记忆。

  - 默认情况下，记忆库在合并过程中会考虑同一范围内的所有现有记忆。如果您想使用元数据更精细地限制哪些记忆可以合并，请使用 [`REQUIRE_EXACT_MATCH` 元数据合并策略](../../index.md#metadata)。
  - 默认情况下，系统只会使用记忆的最新[修订版本](revisions.md)进行比较。为了更好地识别长期趋势
    并佐证数据，您可以在
    创建 Agent Platform 实例时增加 [`revisions_per_candidate_count` ，以便在整合逻辑中纳入更多历史修订版本。](setup.md#consolidation-customization)

![记忆生成算法](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/memory-bank-generation.png?hl=zh-cn)

您可以检查记忆生成的中间步骤，并使用[记忆修订版本](revisions.md)查看记忆在多个请求中的变化情况。每个修订版本都包含每个记忆生成请求的提取步骤 (`extracted_memories`) 和最终整合步骤 (`fact`) 的中间输出。

```python
list(client.memory_banks.memories.revisions.list(
  name="projects/.../locations/.../reasoningEngines/.../memories/.../revisions/..."))

"""
[
  MemoryRevision(
    name="projects/123/locations/us-central1/reasoningEngines/456/memories/789/revision/456",
    fact="This is my updated fact",
    extracted_memories=[
      IntermediateExtractedMemory(
        fact='This is the output of extraction for a single request.'
      ),
    ],
    ...
  ),
  MemoryRevision(
    name="projects/123/locations/us-central1/reasoningEngines/456/memories/789/revision/123",
    fact="This is my original fact",
    extracted_memories=[
      IntermediateExtractedMemory(
        fact='This is my original fact.'
      ),
    ],
    ...
  )
]
"""
```

### 记忆主题

“记忆主题”用于标识记忆库认为有意义并应作为生成的记忆保留的信息。记忆库支持两种类型的记忆主题：

- **托管式主题**：标签和说明由记忆库定义。您只需提供托管式主题的名称。例如：

  ### 字典

  ```python
  memory_topic = {
      "managed_memory_topic": {
          "managed_topic_enum": "USER_PERSONAL_INFO"
      }
  }
  ```

  ### 基于类

  ```python
  from agentplatform.types import ManagedTopicEnum
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicManagedMemoryTopic as ManagedMemoryTopic

  memory_topic = MemoryTopic(
      managed_memory_topic=ManagedMemoryTopic(
          managed_topic_enum=ManagedTopicEnum.USER_PERSONAL_INFO
      )
  )
  ```
- **自定义主题**：在设置记忆库实例时，您可以自行定义标签和说明。它们将用于记忆库提取步骤的提示中。例如：

  ### 字典

  ```python
  memory_topic = {
      "custom_memory_topic": {
          "label": "business_feedback",
          "description": """Specific user feedback about their experience
          at the coffee shop. This includes opinions on drinks, food,
          pastries, ambiance, staff friendliness, service speed,
          cleanliness, and any suggestions for improvement."""
      }
  }
  ```

  ### 基于类

  ```python
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicCustomMemoryTopic as CustomMemoryTopic

  memory_topic = MemoryTopic(
      custom_memory_topic=CustomMemoryTopic(
          label="business_feedback",
          description="""Specific user feedback about their experience at
          the coffee shop. This includes opinions on drinks, food,
          pastries, ambiance, staff friendliness, service speed,
          cleanliness, and any suggestions for improvement."""
      )
  )
  ```

  使用自定义主题时，建议同时提供[少样本示例](setup.md#configure-few-shots)，以展示应如何从对话中提取记忆。

默认情况下，记忆库会保留以下所有托管式主题：

- **用户信息** (`USER_PERSONAL_INFO`)：与用户相关的重要信息，例如姓名、关系、爱好和重要日期。例如，“我在 Google 工作”或“我的结婚纪念日是 12 月 31 日”。
- **用户偏好** (`USER_PREFERENCES`)：明确或隐含的喜好、厌恶、偏好的风格或图案。例如，“我喜欢中间的座位。”
- **关键对话事件和任务结果** (`KEY_CONVERSATION_DETAILS`)：对话中的重要里程碑或结论。例如，“我预订了从 JFK 机场往返 SFO 机场的机票。我将于 2025 年 6 月 1 日出发，并于 2025 年 6 月 7 日返回。”
- **明确的记忆/忘记指令** (`EXPLICIT_INSTRUCTIONS`)：用户明确要求代理记住或忘记的信息。例如，如果用户说“记住，我主要使用 Python”，记忆库会生成一条记忆，例如“我主要使用 Python”。

这相当于使用以下一组托管式记忆主题：

### 字典

```python
  memory_topics = [
      {"managed_memory_topic": {"managed_topic_enum": "USER_PERSONAL_INFO"}},
      {"managed_memory_topic": {"managed_topic_enum": "USER_PREFERENCES"}},
      {"managed_memory_topic": {"managed_topic_enum": "KEY_CONVERSATION_DETAILS"}},
      {"managed_memory_topic": {"managed_topic_enum": "EXPLICIT_INSTRUCTIONS"}},
  ]
```

### 基于类

```python
from agentplatform.types import ManagedTopicEnum
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicManagedMemoryTopic as ManagedMemoryTopic

memory_topics = [
  MemoryTopic(
      managed_memory_topic=ManagedMemoryTopic(
          managed_topic_enum=ManagedTopicEnum.USER_PERSONAL_INFO)),
  MemoryTopic(
      managed_memory_topic=ManagedMemoryTopic(
          managed_topic_enum=ManagedTopicEnum.USER_PREFERENCES)),
  MemoryTopic(
      managed_memory_topic=ManagedMemoryTopic(
          managed_topic_enum=ManagedTopicEnum.KEY_CONVERSATION_DETAILS)),
  MemoryTopic(
      managed_memory_topic=ManagedMemoryTopic(
          managed_topic_enum=ManagedTopicEnum.EXPLICIT_INSTRUCTIONS)),
]
```

如果您想自定义记忆库保留的主题，请在设置记忆库时，在[自定义配置](setup.md#customization-config)中设置记忆主题。

### 在整合期间使用元数据

您可以将元数据附加到生成的记忆。借助元数据，您可以将结构化信息（字符串、双精度浮点数、布尔值或时间戳）与记忆事实一起存储。这对于[过滤](fetch-memories.md#metadata-filter)或管理记忆的生命周期非常有用。

### 字典

```python
import datetime

client.memory_banks.memories.generate(
    ...,
    config={
        "metadata": {
            "my_string_key": {"string_value": "my_string_value"},
            "my_double_key": {"double_value": 123.456},
            "my_boolean_key": {"bool_value": True},
            "my_timestamp_key": {
                "timestamp_value": datetime.datetime(
                    2027, 1, 1, 12, 30, 00, tzinfo=datetime.timezone.utc
                )
            }
        },
        "metadata_merge_strategy": "MERGE"
    },
)
```

### 基于类

```python
import datetime

from agentplatform import types

client.memory_banks.memories.generate(
    ...,
    config=types.GenerateMemoriesConfig(
        metadata={
            "my_string_key": types.MemoryMetadataValue(string_value="my_string_value"),
            "my_double_key": types.MemoryMetadataValue(double_value=123.456),
            "my_boolean_key": types.MemoryMetadataValue(bool_value=True),
            "my_timestamp_key": types.MemoryMetadataValue(
                timestamp_value=datetime.datetime(
                    2027, 1, 1, 12, 30, 00, tzinfo=datetime.timezone.utc
                )
            ),
        },
        metadata_merge_strategy=types.MemoryMetadataMergeStrategy.MERGE,
    )
)
```

通过使用 `metadata_merge_strategy`，您可以控制新元数据在整合过程中如何与现有记忆交互：

- **`MERGE`**：（默认）将新元数据与现有元数据合并。如果键已存在，则新值会覆盖旧值。
- **`OVERWRITE`**：将更新后的记忆的元数据替换为新元数据。
- **`REQUIRE_EXACT_MATCH`**：仅整合与请求具有完全相同元数据的记忆。如果回忆不具有相同的元数据，则不符合合并条件，也不会更新。

### 正在为部分主题生成回忆

默认情况下，记忆生成功能会提取您在设置记忆库实例时[配置的所有记忆主题](setup.md#configure-memory-topics)的数据。对于特定 `GenerateMemories` 请求，您可以将提取限制为已配置主题的子集。如需配置允许的主题，请使用 `allowed_topics` 字段。

### 字典

```python
client.memory_banks.memories.generate(
    ...,
    config={
        "allowed_topics": [
            {"managed_memory_topic": "USER_PERSONAL_INFO"},
            {"custom_memory_topic_label": "business_feedback"}
        ]
    },
)
```

### 基于类

```python
from agentplatform import types

client.memory_banks.memories.generate(
    ...,
    config=types.GenerateMemoriesConfig(
        allowed_topics=[
            types.MemoryTopicId(
                managed_memory_topic=types.ManagedTopicEnum.USER_PERSONAL_INFO
            ),
            types.MemoryTopicId(
                custom_memory_topic_label="business_feedback"
            )
        ]
    )
)
```

## 正在触发记忆生成

您可以使用以下任一方法触发回忆生成：

- **`GenerateMemories`**：将数据注入记忆库并立即触发记忆生成。如果您想在特定时间点（例如会话结束时或会话中的固定时间间隔）生成记忆，此方法非常有用。
- **`IngestEvents`**：持续将数据提取到记忆库，并在满足触发条件时让记忆库处理这些数据。如果您有持续的事件流，并且希望记忆库自动处理缓冲并根据数量或时间触发记忆生成，则此方法非常有用。如需了解详情，请参阅[注入事件](ingest-events.md)。

记忆生成功能会从来源对话中提取关键上下文，并将其与同一范围内的现有记忆合并。例如，您可以使用 `{"user_id": "123", "session_id": "456"}` 等范围创建会话级记忆。具有相同范围的记忆可以合并并一起[检索](fetch-memories.md#similarity-search)。

`GenerateMemories` 是[长时间运行的操作](../../index.md#background-memory-generation)。操作完成后，`GenerateMemoriesOperation` 会包含生成的记忆列表（如果有）：

```python
GenerateMemoriesOperation(
  name="projects/.../locations/.../reasoningEngines/.../operations/...",
  done=True,
  response=GenerateMemoriesResponse(
    generatedMemories=[
      GenerateMemoriesResponseGeneratedMemory(
        memory=Memory(
          "name": "projects/.../locations/.../reasoningEngines/.../memories/..."
        ),
        action="CREATED",
      ),
      GenerateMemoriesResponseGeneratedMemory(
        memory=Memory(
          "name": "projects/.../locations/.../reasoningEngines/.../memories/..."
        ),
        action="UPDATED",
      ),
      GenerateMemoriesResponseGeneratedMemory(
        memory=Memory(
          "name": "projects/.../locations/.../reasoningEngines/.../memories/..."
        ),
        action="DELETED",
      ),
    ]
  )
)
```

每个生成的记忆都包含对该记忆执行的 `action`：

- `CREATED`：表示添加了新记忆，代表现有记忆未捕获的新概念。
- `UPDATED`：表示现有记忆已更新，如果记忆涵盖的概念与新提取的信息类似，就会发生这种情况。记忆中的事实可能会更新为新信息，也可能保持不变。
- `DELETED`：表示现有记忆已被删除，因为其信息与从对话中提取的新信息相矛盾。

> **注意：**如果 Memory Bank 在用户代理对话中未找到有意义的信息，则不会生成记忆。如果您认为应该生成回忆，请参阅[问题排查指南](../../troubleshooting/memory-bank.md#no-memories-generated)。

对于 `CREATED` 或 `UPDATED` 记忆，您可以使用 `GetMemories` [检索记忆的完整内容](fetch-memories.md#get-memory)。检索 `DELETED` 记忆会导致 404 错误。

### 正在后台生成记忆

`GenerateMemories` 是[长时间运行的操作](../../machine-learning/general/long-running-operations.md)。默认情况下，`client.memory_banks.memories.generate` 是一个屏蔽函数，它会轮询操作，直到操作完成。如果您想手动检查生成的记忆，或通知最终用户生成了哪些记忆，那么以阻塞操作的形式执行记忆生成会很有帮助。

不过，对于生产环境中的智能体，您通常希望在后台以异步进程的形式运行记忆生成。在大多数情况下，客户端不需要使用当前运行的输出，因此无需等待回答而产生额外的延迟。如果您希望记忆生成在后台执行，请将 `wait_for_completion` 设置为 `False`：

```python
client.memory_banks.memories.generate(
    ...,
    config={
        "wait_for_completion": False
    }
)
```

除了异步调用 `GenerateMemories` 之外，您还可以使用 [`IngestEvents`](ingest-events.md)，它会将事件提取与记忆生成分离开来，并默认在后台处理事件。

## 数据源

您可以通过多种方式提供用于生成记忆的源数据：

- [直接在载荷中提供事件](../../index.md#direct-contents-source)。
- [使用 Agent Platform 会话提供事件](../../index.md#sessions-source)。
- [提供预先提取的事实](../../index.md#consolidate-pre-extracted-memories)，以便将其与同一范围内的现有记忆合并。

如果您直接在载荷中提供事件或使用会话，系统会从对话中提取信息，并将其与现有记忆整合。如果您只想从这些数据源中提取信息，可以停用整合功能：

```python
client.memory_banks.memories.generate(
    ...
    config={
        "disable_consolidation": True
    }
)
```

### 使用载荷中的事件作为数据源

如果你想使用直接在载荷中提供的事件来生成记忆，请使用 `direct_contents_source`。系统会从这些事件中提取有意义的信息，并将其与同一范围内的现有信息合并。如果您使用的是与 Agent Platform 会话不同的会话存储，则可以使用此方法。

### 字典

事件应包含 [`Content`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/summary_class?hl=zh-cn#content) 字典。

```python
events =  [
  {
    "content": {
      "role": "user",
      "parts": [
        {"text": "I work with LLM agents!"}
      ]
    }
  }
]

client.memory_banks.memories.generate(
    name=memory_bank.name,
    direct_contents_source={
      "events": EVENTS
    },
    # For example, `scope={"user_id": "123"}`.
    scope=SCOPE,
    config={
        "wait_for_completion": True
    }
)
```

替换以下内容：

- `SCOPE`：一个字典，用于表示生成的记忆的范围。
  例如 `{"session_id": "MY_SESSION"}`。只有范围相同的记忆才会被考虑合并。

### 基于类

这些事件应包含 [`Content`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/summary_class?hl=zh-cn#content) 对象。

```python
from google import genai
from agentplatform import types

events = [
  types.GenerateMemoriesRequestDirectContentsSourceEvent(
    content=genai.types.Content(
      role="user",
      parts=[
        genai.types.Part.from_text(text="I work with LLM agents!")
      ]
    )
  )
]

client.memory_banks.memories.generate(
    name=memory_bank.name,
    direct_contents_source={
      "events": events
    },
    # For example, `scope={"user_id": "123"}`.
    scope=SCOPE,
    config={
        "wait_for_completion": True
    }
)
```

替换以下内容：

- `SCOPE`：一个字典，用于表示生成的记忆的范围。
  例如 `{"session_id": "MY_SESSION"}`。只有范围相同的记忆才会被考虑合并。

### 使用 Agent Platform Sessions 作为数据源

借助会话，记忆库会将这些会话事件作为生成记忆的源对话。

为了限定生成的记忆的范围，记忆库默认会从会话中提取并使用用户 ID。例如，如果[会话的 `user_id`](../../reference/rest/v1beta1/projects.locations.reasoningEngines.sessions.md) 为“123”，则记忆的范围存储为 `{"user_id": "123"}`。您也可以直接提供 `scope`，这会替换使用会话的 `user_id` 作为范围。

### 字典

```python
client.memory_banks.memories.generate(
  name=memory_bank.name,
  vertex_session_source={
      # For example, projects/.../locations/.../reasoningEngines/.../sessions/...
      "session": "SESSION_NAME"
  },
  # Optional when using Sessions. Defaults to {"user_id": session.user_id}.
  scope=SCOPE,
  config={
      "wait_for_completion": True
  }
)
```

替换以下内容：

- `SESSION_NAME`：完全限定的[会话名称](../../reference/rest/v1beta1/projects.locations.reasoningEngines.sessions.md#Session)。
- （可选）`SCOPE`：一个字典，用于表示生成的记忆的范围。例如 `{"session_id": "MY_SESSION"}`。只有具有相同范围的记忆才会被考虑进行整合。如果未提供，则系统会使用 `{"user_id": session.user_id}`。

### 基于类

```python
from agentplatform import types

client.memory_banks.memories.generate(
  name=memory_bank.name,
  vertex_session_source=types.GenerateMemoriesRequestVertexSessionSource(
      # For example, projects/.../locations/.../reasoningEngines/.../sessions/...
      session="SESSION_NAME"
  ),
  # Optional when using Sessions. Defaults to {"user_id": session.user_id}.
  scope=SCOPE,
  config={
      "wait_for_completion": True
  }
)
```

（可选）您可以提供一个时间范围，指明应包含会话中的哪些事件。如果未提供，则会包含会话中的所有事件。

### 字典

```python
import datetime

client.memory_banks.memories.generate(
  name=memory_bank.name,
  vertex_session_source={
      "session": "SESSION_NAME",
      # Extract memories from the last hour of events.
      "start_time": datetime.datetime.now(tz=datetime.timezone.utc) - datetime.timedelta(seconds=24 * 60),
      "end_time": datetime.datetime.now(tz=datetime.timezone.utc)
  },
  scope=SCOPE
)
```

### 基于类

```python
import datetime

from agentplatform import types

client.memory_banks.memories.generate(
  name=memory_bank.name,
  vertex_session_source=types.GenerateMemoriesRequestVertexSessionSource(
      session="SESSION_NAME",
      # Extract memories from the last hour of events.
      start_time=datetime.datetime.now(tz=datetime.timezone.utc) - datetime.timedelta(seconds=24 * 60),
      end_time=datetime.datetime.now(tz=datetime.timezone.utc)
  ),
  scope=SCOPE
)
```

### 正在整合预先提取的记忆

除了使用记忆库的自动提取流程之外，您还可以直接提供预先提取的记忆。直接来源记忆将与同一范围内的现有记忆合并。如果您希望代理或人机协同负责提取记忆，但仍想利用记忆库的整合功能来确保没有重复或矛盾的记忆，那么此功能会非常有用。

```python
client.memory_banks.memories.generate(
    name=memory_bank.name,
    direct_memories_source={"direct_memories": [{"fact": "FACT"}]},
    scope=SCOPE
)
```

替换以下内容：

- `FACT`：应与现有记忆合并的预提取事实。您最多可以提供 5 个预先提取的事实，如下所示：

  ```python
  {"direct_memories": [{"fact": "fact 1"}, {"fact": "fact 2"}]}
  ```
- `SCOPE`：一个字典，用于表示生成的记忆的范围。例如 `{"session_id": "MY_SESSION"}`。系统只会考虑整合具有相同范围的记忆。

## 使用多模态输入

> 如需查看使用多模态输入生成记忆的示例，请在以下任一环境中运行“使用 ADK 在 上构建多模态行程规划师”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/memory_bank/tutorial_get_started_with_multimodal_agents_with_memory_bank.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Fmemory_bank%2Ftutorial_get_started_with_multimodal_agents_with_memory_bank.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Fmemory_bank%2Ftutorial_get_started_with_multimodal_agents_with_memory_bank.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/memory_bank/tutorial_get_started_with_multimodal_agents_with_memory_bank.ipynb)

您可以从多模态输入中提取记忆。不过，系统只会从来源内容中的文本、内嵌文件和文件数据中提取记忆。生成记忆时，系统会忽略所有其他内容，包括函数调用和响应。

记忆可以从用户提供的[图片](../../models/capabilities/image-understanding.md)、[视频](../../models/capabilities/video-understanding.md)和[音频](../../models/capabilities/audio-understanding.md)中提取。如果记忆库认为多模态输入提供的上下文对未来的互动有意义，则可能会创建文本记忆，其中包含从输入中提取的信息。例如，如果用户提供一张金毛寻回犬的图片，并附上文字“这是我的狗”，记忆库会生成一条记忆，例如“我的狗是金毛寻回犬”。

例如，您可以在载荷中提供图片和图片的上下文：

### 字典

```python
with open(file_name, "rb") as f:
    inline_data = f.read()

events =  [
  {
    "content": {
      "role": "user",
      "parts": [
        {"text": "This is my dog"},
        {
          "inline_data": {
            "mime_type": "image/jpeg",
            "data": inline_data
          }
        },
        {
          "file_data": {
            "file_uri": "gs://cloud-samples-data/generative-ai/image/dog.jpg",
            "mime_type": "image/jpeg"
          }
        },
      ]
    }
  }
]
```

### 基于类

```python
from google import genai
from agentplatform import types

with open(file_name, "rb") as f:
    inline_data = f.read()

events = [
  types.GenerateMemoriesRequestDirectContentsSourceEvent(
    content=genai.types.Content(
      role="user",
      parts=[
        genai.types.Part.from_text(text="This is my dog"),
        genai.types.Part.from_bytes(
          data=inline_data,
          mime_type="image/jpeg",
        ),
        genai.types.Part.from_uri(
          file_uri="gs://cloud-samples-data/generative-ai/image/dog.jpg",
          mime_type="image/jpeg",
        )
      ]
    )
  )
]
```

## 后续步骤

        指南

### [提取记忆内容](fetch-memories.md)

了解如何提取生成和上传的回忆。

        指南

### [设置记忆库](setup.md)

了解如何设置记忆库。

        指南

### [检查内存修订版本](revisions.md)

了解如何检查内存修订版本。
