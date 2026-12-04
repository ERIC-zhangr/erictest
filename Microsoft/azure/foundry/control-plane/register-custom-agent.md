# Manage existing custom agents in Microsoft Foundry Control Plane - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/control-plane/register-custom-agent

Important

Microsoft Foundry Control Plane deprecates custom agents on May 7, 2027. You can no longer add new custom agents. Use [external agents](../agents/how-to/register-external-agent.md) instead for evaluation, observability, and optimization use cases in Foundry. For steps to update your existing agent, see [Migrate custom agents to external agents](migrate-custom-to-external-agent.md).

Migration preserves your existing gateway and invocation route. Don't unregister or delete the original custom agent or its API Management API as part of migration.

Microsoft Foundry Control Plane provides centralized management and observability for agents running across different platforms and infrastructures. This article covers management and diagnostic data for existing custom agents.

For the transition steps, see [Migrate custom agents to external agents](migrate-custom-to-external-agent.md).

## Prerequisites

- An Azure account with an active subscription. If you don't have one, create a [free Azure account, which includes a free trial subscription](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A Foundry project. If you don't have one, [create a project](../how-to/create-projects.md).

- An existing custom agent registered in Foundry Control Plane.
- The existing [AI gateway configured in your Foundry resource](../configuration/enable-ai-api-management-gateway-portal.md#create-an-ai-gateway) and the agent's reachable backend endpoint.

Note

This capability is available only in the Foundry (new) portal. Look for ![](https://learn.microsoft.com/en-us/azure/foundry/media/version-banner/new-foundry.png) in the portal banner to confirm you're using Foundry (new).

## Add a custom agent

You can no longer add a new custom agent in Foundry Control Plane. For a new integration, [register an external agent](../agents/how-to/register-external-agent.md). For an existing custom agent, [follow the migration guide](migrate-custom-to-external-agent.md).

## Existing custom agent architecture

Existing custom agents use API Management as a proxy for communications to the agent, so it can control access and monitor activity.

[![Diagram that shows the resulting architecture after a custom agent is registered and configured.](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/register-custom-agent/custom-agent-architecture.png)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/register-custom-agent/custom-agent-architecture.png#lightbox)

### Connect clients to the agent

An existing custom agent registration has a gateway URL for clients to use. Because the gateway acts as a proxy for communications to your agent, it can control access and monitor activity. Keep using this URL during migration to external agent registration.

Use the existing gateway URL configured for your custom agent. Keep using this URL during migration.

In this example, clients use the LangGraph SDK and the existing gateway URL to call a LangGraph agent. This code creates a thread, sends a message asking about the weather, and streams the response back.

```python
import asyncio
from langgraph_sdk import get_client

client = get_client(url="https://apim-my-foundry-resource.azure-api.net/my-custom-agent/")

async def stream_run():
    thread = await client.threads.create()
    input_data = {"messages": [{"role": "human", "content": "What's the weather in LA?"}]}

    async for chunk in client.runs.stream(thread['thread_id'], assistant_id="your_assistant_id", input=input_data):
        print(chunk)

asyncio.run(stream_run())
```

**Expected output**: The agent processes the message and streams back responses as chunks. Each chunk contains partial results from the agent's execution. These results might include tool calls to the weather function and the final response about Los Angeles weather.

Note

Although Foundry acts as a proxy for incoming requests for your agent, the original authorization and authentication schema in the original endpoint still applies. When you consume the new endpoint, *provide the same authentication mechanism as if you're using the original endpoint.*

## Enable diagnostic data for the agent

Foundry uses the OpenTelemetry open standard to understand what agents are doing. If your project has Application Insights configured, Foundry logs requests into Application Insights by default. Foundry also uses this data to compute:

- Runs
- Error rate
- Usage (if available)

To get the best level of fidelity, Foundry expects custom agents to comply with the [semantic conventions for generative AI solutions in the OpenTelemetry standard](https://opentelemetry.io/docs/specs/semconv/gen-ai/).

### View traces and logs sent to Foundry

For the current navigation and investigation steps, see [View traces](how-to-manage-agents.md#view-traces).

The details available in traces depend on the agent's instrumentation. Instrument custom code to collect tool and model spans.

### Instrument custom code agents

If you build your agent by using custom code, instrument your solution to emit traces according to the OpenTelemetry standard and send them to Application Insights. Instrumentation gives Foundry access to detailed information about what your agent is doing.

Send traces to the Application Insights resource of your project by using its instrumentation key. To get the instrumentation key associated with your project, follow the instructions at [Connect Application Insights to your Foundry project](../observability/how-to/trace-agent-setup.md#connect-application-insights-to-your-foundry-project).

In this example, you configure an agent developed with LangGraph to emit traces in the OpenTelemetry standard. The tracer captures all agent operations, including tool calls and model interactions. The tracer then sends the operations to Application Insights for monitoring.

This code uses the [langchain-azure-ai](https://pypi.org/project/langchain-azure-ai) package. For guidance on instrumenting specific solutions with OpenTelemetry, depending on the programming language and framework that your solution uses, see [Language APIs & SDKs](https://opentelemetry.io/docs/languages/).

```bash
pip install -U langchain-azure-ai[opentelemetry]
```

Then, instrument your agent:

```python
from langchain.agents import create_agent
from langchain_azure_ai.callbacks.tracers import AzureAIOpenTelemetryTracer

application_insights_connection_string = "InstrumentationKey=12345678-..."

tracer = AzureAIOpenTelemetryTracer(
    connection_string=application_insights_connection_string,
    enable_content_recording=True,
)

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

agent = create_agent(
    model="openai:gpt-5.1",
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
).with_config({ "callbacks": [tracer] })
```

**Expected output**: The agent runs normally while automatically emitting OpenTelemetry traces to Application Insights. Traces include operation names, durations, model calls, tool invocations, and token usage. You can view these traces in the Foundry portal, in the **Traces** section.

Tip

You can pass the connection string to Application Insights by using the environment variable `APPLICATIONINSIGHTS_CONNECTION_STRING`.

### Instrument platform solutions

If your agent runs on a platform solution that supports OpenTelemetry but doesn't support Application Insights, deploy an OpenTelemetry collector and configure your software to send OTLP data to the collector (standard OpenTelemetry configuration).

Configure the collector with the Azure Monitor exporter to forward data to Application Insights by using your connection string. For details about how to implement it, see [Configure Azure Monitor OpenTelemetry](https://learn.microsoft.com/en-us/azure/azure-monitor/app/opentelemetry-configuration).

### Troubleshoot traces

If you don't see traces, check the following items:

- The project associated with the existing custom agent has Application Insights configured. Application Insights configuration isn't automatically updated after registration. You can no longer register the custom agent again. Follow [Migrate custom agents to external agents](migrate-custom-to-external-agent.md), and don't delete the existing registration or API Management API.
- You configured the agent (running on its infrastructure) to send traces to Application Insights, and you're using the same Application Insights resource that your project uses.
- Instrumentation complies with OpenTelemetry semantic conventions for generative AI.
- Traces include spans with attribute `gen_ai.operation.name="create_agent"` and `gen_ai.agent.id="<agent-id>"` (or `gen_ai.agent.name="<agent-id>"`). In the latter attribute, `"<agent-id>"` is the **OpenTelemetry agent ID** value that you configured during registration.