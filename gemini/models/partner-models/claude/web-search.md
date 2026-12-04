---
title: "使用 Anthropic Claude 模型进行网络搜索"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/web-search?hl=zh-cn
---

网页搜索是一项功能，可让 Claude 模型利用来自网络的实时数据来扩充其知识。Claude 模型使用第三方搜索服务提供商来实现网页搜索功能。对于需要准确引用来源的 RAG（检索增强生成）应用，网页搜索功能尤其强大。

网页搜索功能非常适合以下应用场景：

- **检索最新的技术文档**：软件开发者可以向 Claude 询问最新的 API 文档或技术规格，Claude 可以直接从源文档中检索和合成信息。
- **收集业务和市场信息**：业务分析师可以收集当前的市场数据、公司信息或行业新闻，以支持其决策流程
- **协助研究**：知识工作者可以将 Claude 用作研究助理，让它从多个网站来源查找、整合和解释信息，同时保持准确的引用
- **为客户提供支持**：客户服务应用可以从公司网站访问最新的产品信息、价格或支持文档

## 支持的模型

Gemini Enterprise Agent Platform 支持针对以下 Anthropic Claude 模型进行网页搜索：

- [Google Cloud 上的 Anthropic Claude Sonnet 5.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Fable 5.2](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Fable 5.1](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-1?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Sonnet 5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Opus 5.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Opus 5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Fable 5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Opus 4.8](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-8?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Opus 4.7](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-7?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Opus 4.6](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-6?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Sonnet 4.6](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-6?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Opus 4.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Sonnet 4.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Haiku 5.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-5-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Haiku 4.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-4-5?hl=zh-cn)

## 控制对网页搜索功能的访问权限

网页搜索功能需要公共互联网访问权限。对于属于组织的
项目，`constraints/vertexai.allowedPartnerModelFeatures` 组织政策限制条件会默认停用网页搜索。如果网页搜索被停用，包含 `web_search_20250305` 工具的请求会失败并返回 `HTTP 400 FAILED_PRECONDITION` 错误，而不使用网页搜索的请求则不受影响。

如需启用网页搜索，具有 Organization Policy Administrator 角色 (`roles/orgpolicy.policyAdmin`) 的管理员必须在限制条件中将 `publishers/anthropic:web_search` 或 `publishers/anthropic/models/MODEL_NAME:web_search` 添加到 `allowedValues`。

此外，您还可以配置 `constraints/vertexai.allowedModels` 组织政策限制条件，以限制对 Claude 模型的访问。

> **重要提示：**对于以下模型版本，自 2026 年 12 月 2 日起，系统将默认拒绝网页搜索：
>
>
> - Claude Opus 4.5 (`claude-opus-4-5`)
> - Claude Sonnet 4.5 (`claude-sonnet-4-5`)
> - Claude Haiku 4.5 (`claude-haiku-4-5`)

如需确保在 2026 年 12 月 2 日当天或之后继续使用这些模型版本的网页搜索功能，请在 2026 年 12 月 2 日之前配置 `constraints/vertexai.allowedPartnerModelFeatures` 组织政策以允许网页搜索。

如需详细了解如何配置组织政策限制条件，请参阅[控制对 Model Garden 模型的访问权限](../../control-model-access.md#enable-web-search)。

## 使用网页搜索

> **重要提示：**您可以使用 `web_search_20250305` 工具调用网页搜索功能。如果配置了 [VPC-SC](../../../machine-learning/general/vpc-service-controls.md)，则使用 `web_search_20250305` 工具的所有请求都会被屏蔽。

通过在 API 请求中提供 Anthropic 网页搜索工具定义 (`web_search_20250305`) 来启用网页搜索。

例如，以下代码段使用网页搜索来检索实时天气信息：

```python
response = await client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=1024,
    messages=[{
        "role": "user",
        "content": "What is the weather in San Francisco?"
    }],
    tools=[{
        "type": "web_search_20250305",
        "name": "web_search",
        "max_uses": 5
    }]
)
```

您还可以使用可选字段来指定允许和屏蔽的网域。例如：

```python
tools=[{
  ...
  # Only one of allowed_domains and blocked_domains can be provided.
  # allowed_domains excludes everything except the specified domains
    "allowed_domains": ["example.com", "example.org"],

  # blocked_domains includes everything except the specified domains
  # Use the `NOT site:` search operator
    "blocked_domains": ["example.net"],
}]
```

如需详细了解可选字段，请参阅 [Claude 网页搜索工具文档](https://docs.claude.com/en/docs/agents-and-tools/tool-use/web-search-tool#tool-definition)

当模型确定需要进行网页搜索时，API 会调用网页搜索工具，直到不再需要进行工具调用为止。响应包含有关中间搜索的详细信息，结果已加密。

以下代码段是包含网页搜索的回答示例：

```javascript
{
  ...
  "role": "assistant",
  "content": [
    // Initial output from the model
    {
      "type": "text",
      "text": "I need to search the web to answer this question about the weather in San Francisco."
    },
    {
      "type": "server_tool_use",
      "id": "srvtoolu_9a90a390a",
      "name": "web_search",
      "input": {
        "query": "What is the weather in San Francisco?",
      }
    },
    // API sees an `</antml:function_calls>` stop sequence here, sees that
    // the tool use is for a server-side tool, and then runs that
    // tool. If there is a mix of client and server-side, the API would
    // need to return to the client and let it pass back client tool results
    // before continuing with server tools.
    {
      "type": "web_search_tool_result",
      // "name": "web_search", use this to determine what types of blocks are inside `content`
      "tool_use_id": "srvtoolu_9a90a390a",
      "content": [
        {
          "type": "web_search_result",
          "uri": "https://weather.com",
          "title": "National and Local Weather",
          "encrypted_content": "eyJlbmNyeXB0ZWRfa2V5Ijoic2VjcmV0LW...", // encrypted list of snippets from the web search provider
        },
        {
          "type": "web_search_result",
          "uri": "https://accuweather.com",
          "title": "San Francisco, CA Hourly Weather",
          "encrypted_content": "yaJlbmNyeXB0ZWRfa2V5Ijoic2VjcmV0LW...", // encrypted list of snippets from the web search provider
        },
      ],
    },
    // Server starts a new sampling run with the above content appended (unencrypted)
    // to the original request. Everything below is completion content from the
    // second sampling run.
    {
      "type": "text",
      "text": "The current weather in San Francisco, CA is 65 degrees Fahrenheit and partly cloudy."
    }
  ],
  // Server output is no longer 1-to-1 with a single sampling run. From the
  // user's perspective, there is just one "Message" with a single id
  "id": "msg_a930390d3",
  "usage": {
    "input_tokens": 3029,
    "output_tokens": 6039,
    "server_tool_use": {
      "web_search_requests": 2
    }
  },
  "stop_reason": "end_turn"
}
```

## 通过网页搜索进行流式传输

启用流式传输后，模型会返回搜索事件作为流的一部分。例如：

```javascript
// Claude's decision to search

event: content_block_start
data: {"type": "content_block_start", "index": 1, "content_block": {"type": "server_tool_use", "id": "srvtoolu_xyz789", "name": "web_search"}}

// Search query streamed
event: content_block_delta
data: {"type": "content_block_delta", "index": 1, "delta": {"type": "input_json_delta", "partial_json": "{\"query\":\"latest quantum computing breakthroughs 2025\"}"}}

// Pause while search executes

// Search results streamed
event: content_block_start
data: {"type": "content_block_start", "index": 2, "content_block": {"type": "web_search_tool_result", "tool_use_id": "srvtoolu_xyz789", "content": [{"type": "web_search_result", "title": "Quantum Computing Breakthroughs in 2025", "url": "https://example.com"}]}}
```

使用情况按用量计费，并包含在 `message_delta` 消息中，其中包括 `web_search` 项的累计数量。例如：

```javascript
event: message_delta
data: {"type":"message_delta","delta":{"stop_reason":"end_turn","stop_sequence":null},"usage":{"input_tokens":10682,"cache_creation_input_tokens":0,"cache_read_input_tokens":0,"output_tokens":510,"server_tool_use":{"web_search_requests":1}}}
```

## 启用 Google 网页搜索的请求的数据治理

Claude 4.0 及更新型号的网页搜索功能是 Anthropic Claude 模型的一项可选功能。您可以在请求中提供[网页搜索工具](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/web-search-tool#how-to-use-web-search)来启用它。启用此功能后，您即指示 Gemini Enterprise Agent Platform 允许 Claude 模型将从您的请求中派生的搜索查询发送给 Anthropic 选择的第三方搜索服务提供商。Google 对此第三方提供商的数据处理实践不承担任何责任。搜索查询传输完成后，该数据的处理将受第三方的服务条款和隐私权政策（而非 Google 的服务条款和隐私权政策）约束。

启用网页搜索功能会直接影响您的数据治理和安全状况。Gemini Enterprise Agent Platform 的其他承诺（例如客户管理的加密密钥 [CMEK] 和数据驻留）不适用于第三方搜索服务提供商处理的数据。如果您的消费项目位于 VPC-SC 边界内，VertexAI 将拒绝请求，并显示以下错误消息：

```
{
  "error": {
    "code": 400,
    "message": "The requested model does not serve requests restricted by VPCSC",
    "status": "FAILED_PRECONDITION"
  }
}
```

此功能仅适用于 Claude 4.0 及后续模型，不适用于 Gemini Enterprise Agent Platform 上的旧版 Claude 模型。如果使用网页搜索功能，Anthropic 网页搜索功能可以调用的第三方搜索服务列表：

- [Brave 搜索](https://search.brave.com/)

## 价格

网页搜索的价格是标准消息 API 用量的附加费用，具体取决于网页请求量。由于额外的抽样调用，用户还需要为额外的输入 token 付费。

如需了解详情，请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn#anthropics-claude-models)。
