---
title: "双向流式传输"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/bidirectional-streaming?hl=zh-cn
---

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  正式发布前产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

Agent Runtime 上的双向流式传输可在应用与智能体之间实现持久的双向通信，从而超越传统的请求-响应模式。本文档介绍了如何针对音频或视频互动等实时用例开发、测试和部署双向流式传输代理。

> 如需查看在 Agent Runtime 中使用双向流式传输的示例，请在以下任一环境中运行“在 Agent Runtime 中开始使用 Live API”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_get_started_with_live_api_on_agent_engine.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Ftutorial_get_started_with_live_api_on_agent_engine.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Ftutorial_get_started_with_live_api_on_agent_engine.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_get_started_with_live_api_on_agent_engine.ipynb)

## 概览

双向流式传输在应用和智能体之间提供了一个持久的双向通信渠道，让您能够超越基于轮次的请求-响应模式。双向流式传输适用于智能体需要持续处理信息并做出响应的应用场景，例如以低延迟与音频或视频输入进行互动。

Agent Runtime 的双向流式传输支持多模态 Live API 的交互式实时代理用例和数据交换。所有框架都支持双向流式传输，并且可以通过[注册自定义方法](../../index.md#register-methods)来使用自定义双向流式传输方法。您可以使用双向流式传输直接与 [Gemini Live API](../../models/live-api.md) 交互，也可以在 Agent Platform 上使用智能体开发套件 (ADK) 与其交互。

[Google Gen AI SDK](../../models/sdks/overview.md) 很好地支持部署具有双向查询方法的远程代理。如需部署支持双向通信的智能体，请在使用 SDK 或调用 Agent Platform API 时设置 `EXPERIMENTAL` 智能体服务器模式。

## 开发代理

在开发智能体时，请按照以下步骤实现双向流式传输：

- [定义双向流式传输查询方法](../../index.md#bidirectional-stream-query)
- [测试双向流式传输查询方法](../../index.md#test-bidi-streaming)
- [注册自定义方法](../../index.md#register-methods)（可选）

### 定义双向流式传输查询方法

如需让智能体具备“双向功能”，您需要定义一个 `bidi_stream_query` 方法，该方法以异步方式将流式请求作为输入，并输出流式回答。例如，以下模板扩展了[基本模板](../../build/runtime/create-a-custom-agent.md#basic-example)以流式传输请求和响应，并且可在 Gemini Enterprise Agent Platform 上部署：

```python
import asyncio
from typing import Any, AsyncIterable

class BidiStreamingAgent(StreamingAgent):

    async def bidi_stream_query(
        self,
        request_queue: asyncio.Queue[Any]
    ) -> AsyncIterable[Any]:
        from langchain.load.dump import dumpd

        while True:
            request = await request_queue.get()
            # This is just an illustration, you're free to use any termination mechanism.
            if request == "END":
                break
            for chunk in self.graph.stream(request):
                yield dumpd(chunk)

agent = BidiStreamingAgent(
    model=model,                # Required.
    tools=[get_exchange_rate],  # Optional.
    project="PROJECT_ID",
    location="LOCATION",
)
agent.set_up()
```

使用双向流式传输 API 时，请注意以下几点：

- **`asyncio.Queue`**：您可以将任何数据类型放入此请求队列中，等待发送到模型 API。
- **最长超时时间**：双向流式传输查询的最长超时时间为 10 分钟。如果您的智能体需要更长的处理时间，请考虑将任务分解为较小的部分，并使用会话或记忆功能来保持状态。
- **限制内容使用**：在使用双向流中的内容时，请务必管理智能体处理传入数据的速率。如果代理使用数据的速度过慢，可能会导致服务器端延迟时间增加或内存压力增大等问题。实现相关机制，以便在代理准备好处理数据时主动拉取数据，并避免可能会停止消耗内容的阻塞操作。
- **限制内容生成**：如果您遇到背压问题（即提供方生成数据的速度快于使用方处理数据的速度），则应限制内容生成速率。这有助于防止缓冲区溢出，并确保流畅的流式传输体验。

### 测试双向流式传输查询方法

您可以通过调用 `bidi_stream_query` 方法并迭代结果来在本地测试双向流式传输查询：

```python
import asyncio
import pprint
import time

request_queue = asyncio.Queue()

async def generate_input():
    # This is just an illustration, you're free to use any appropriate input generator.
    request_queue.put_nowait(
        {"input": "What is the exchange rate from US dolloars to Swedish currency"}
    )
    time.sleep(5)
    request_queue.put_nowait(
        {"input": "What is the exchange rate from US dolloars to Euro currency"}
    )
    time.sleep(5)
    request_queue.put_nowait("END")

async def print_query_result():
    async for chunk in agent.bidi_stream_query(request_queue):
        pprint.pprint(chunk, depth=1)

input_task = asyncio.create_task(generate_input())
output_task = asyncio.create_task(print_query_result())

await asyncio.gather(input_task, output_task, return_exceptions=True)
```

同一个双向查询连接可以处理多个请求和响应。对于队列中的每个新请求，以下示例会生成一个分块流，其中包含有关响应的不同信息：

```python
{'actions': [...], 'messages': [...]}
{'messages': [...], 'steps': [...]}
{'messages': [...], 'output': 'The exchange rate from US dollars to Swedish currency is 1 USD to 10.5751 SEK. \n'}
{'actions': [...], 'messages': [...]}
{'messages': [...], 'steps': [...]}
{'messages': [...], 'output': 'The exchange rate from US dollars to Euro currency is 1 USD to 0.86 EUR. \n'}
```

### 可选：注册自定义方法

操作可以注册为标准（以空字符串 `""` 表示）、流式传输 (`stream`) 或双向流式传输 (`bidi_stream`) 执行模式。

> **注意：**双向流式传输功能目前处于预览版阶段，仅在 `EXPERIMENTAL` 服务器模式下可用。

```python
from typing import AsyncIterable, Iterable

class CustomAgent(BidiStreamingAgent):

    # ... same get_state and get_state_history function definition.

    async def get_state_bidi_mode(
        self,
        request_queue: asyncio.Queue[Any]
    ) -> AsyncIterable[Any]:
        while True:
            request = await request_queue.get()
            if request == "END":
                break
            yield self.graph.get_state(request)._asdict()

    def register_operations(self):
        return {
            # The list of synchrounous operations to be registered
            "": ["query", "get_state"]
            # The list of streaming operations to be registered
            "stream": ["stream_query", "get_state_history"]
            # The list of bidi streaming operations to be registered
            "bidi_stream": ["bidi_stream_query", "get_state_bidi_mode"]
        }
```

## 部署代理

将智能体开发为 `live_agent` 后，您可以通过创建 Agent Platform 实例，将智能体部署到 Agent Platform。

请注意，使用 GenAI SDK 时，所有部署配置（其他软件包和自定义资源控制）在创建 Agent Platform 实例时都会作为 `config` 的值进行分配。

初始化 GenAI 客户端：

```python
import agentplatform
from agentplatform import types as agentplatform_types

client = agentplatform.Client(project=PROJECT, location=LOCATION)
```

将代理部署到 Agent Platform。请注意，支持双向流式传输的智能体需要 `EXPERIMENTAL` `agent_server_mode`：

```python
remote_live_agent = client.runtimes.create(
    agent=live_agent,
    config={
        "staging_bucket": STAGING_BUCKET,
        "requirements": [
            "google-cloud-agentplatform[runtimes,adk]==2.0.1",
            "cloudpickle==3.0",
            "websockets"
        ],
        "agent_server_mode": agentplatform_types.AgentServerMode.EXPERIMENTAL,
    },
)
```

如需了解部署期间在后台执行的步骤，请参阅[创建 Agent Runtime 实例](deploy-an-agent.md#create-agent-engine)。

获取智能体资源 ID：

```python
remote_live_agent.api_resource.name
```

## 使用代理

如果您在开发代理时定义了 `bidi_stream_query` 操作，则可以使用 Python 版 GenAI SDK 以异步方式对代理进行双向流式传输查询。

您可以使用代理可识别的任何数据修改以下示例，并对输入流和输出流使用任何适用的终止逻辑：

```python
async with client.aio.live.runtimes.connect(
        runtime=remote_live_agent.api_resource.name,
        config={"class_method": "bidi_stream_query"}
        ) as connection:
    while True:
        #
        input_str = input("Enter your question: ")
        if input_str == "exit":
            break
        await connection.send({"input": input_str})

        while True:
            response = await connection.receive()
            print(response)
            if response["bidiStreamOutput"]["output"] == "end of turn":
                break
```

Agent Runtime 会以迭代生成的对象序列的形式流式传输回答。例如，第一轮中的一组两个响应可能如下所示：

```
Enter your next question: Weather in San Diego?
{'bidiStreamOutput': {'output': "FunctionCall: {'name': 'get_current_weather', 'args': {'location': 'San Diego'}}\n"}}
{'bidiStreamOutput': {'output': 'end of turn'}}

Enter your next question: exit
```

### 使用智能体开发套件智能体

如果您使用智能体开发套件 (ADK) 开发了智能体，则可以使用双向流式传输与 [Gemini Live API](../../models/live-api.md) 进行交互。

以下示例创建了一个对话智能体，该智能体可接收用户文本问题并接收 Gemini Live API 响应音频数据：

```python
import numpy as np
from google.adk.agents.live_request_queue import LiveRequest
from google.adk.events import Event
from google.genai import types

def prepare_live_request(input_text: str) -> LiveRequest:
    part = types.Part.from_text(text=input_text)
    content = types.Content(parts=[part])
    return LiveRequest(content=content)

async with client.aio.live.runtimes.connect(
        runtime=remote_live_agent.api_resource.name,
        config={
            "class_method": "bidi_stream_query",
            "input": {"input_str": "hello"},
        }) as connection:
    first_req = True
    while True:
        input_text = input("Enter your question: ")
        if input_text == "exit":
            break
        if first_req:
            await connection.send({
                "user_id": USER_ID,
                "live_request": prepare_live_request(input_text).dict()
            })
            first_req = False
        else:
            await connection.send(prepare_live_request(input_text).dict())
        audio_data = []
        while True:
            async def receive():
                return await connection.receive()

            receiving = asyncio.Task(receive())
            done, _ = await asyncio.wait([receiving])
            if receiving not in done:
                receiving.cancel()
                break
            event = Event.model_validate(receiving.result()["bidiStreamOutput"])
            part = event.content and event.content.parts and event.content.parts[0]

            if part.inline_data and part.inline_data.data:
                chunk_data = part.inline_data.data
                data = np.frombuffer(chunk_data, dtype=np.int16)
                audio_data.append(data)
            else:
                print(part)
        if audio_data:
            concatenated_audio = np.concatenate(audio_data)
            display(Audio(concatenated_audio, rate=24000, autoplay=True))
```

## 后续步骤
