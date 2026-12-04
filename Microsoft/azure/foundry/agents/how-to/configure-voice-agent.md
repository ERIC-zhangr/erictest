# Configure a voice agent - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent

A voice-based agent in Microsoft Foundry Agent Service is an agent whose `kind` is `voice`. Its definition holds everything the service needs to run a spoken conversation: which model serves the session, what the agent says first, how it listens, how it sounds, and which tools it can call.

This article shows you how to set each part of that definition. Every **create** or **update** action produces a new immutable agent version, so you can change configuration and roll back without changing the agent's endpoint. You can set these values with the Azure AI Projects client library, with `azure.yaml` and the Azure Developer CLI (`azd`), or visually in the Foundry portal playground. Select a configuration method to see the steps for that surface.

For built-in conversation and phone controls, see [Configure system tools](voice-agent-system-tools.md).

Voice agents are generally available, with some features still in preview. See [General availability and preview features](../overview.md#general-availability-and-preview-features).

## Prerequisites

- A [Foundry project](../../how-to/create-projects.md) with access to voice-based agents.
- [Foundry User role](../../concepts/rbac-foundry.md) on the project scope, or permission to create and update agents.

    Important

    The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.
- A voice-based agent to configure. To create one, see [Quickstart: Create a voice-based prompt agent](../quickstarts/prompt-voice-agent.md).
- A voice model that's available to your project. Use a service-managed model such as `gpt-realtime`, or your own Foundry model deployment. This corresponds to `modelType: managed` or, where supported, `modelType: self_deployed` with a bring-your-own-model (BYOM) deployment.
- A client that supports the audio input and output formats you configure.
- A microphone to test a live conversation in the playground.
- To attach a toolbox, an existing [toolbox](tools/toolbox.md) and its immutable version in the same Foundry project.

::: zone pivot="python"

Install version 2.11.0 or later of the Azure AI Projects client library as shown in [Install the packages](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=python#install-the-packages).

Use Python 3.10 or later.

Sign in with `az login`. Set `FOUNDRY_PROJECT_ENDPOINT` and `FOUNDRY_VOICE_AGENT_NAME` as shown in the [quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=python#set-environment-variables).

::: zone-end

::: zone pivot="csharp"

Use the [.NET 8 SDK or later](https://dotnet.microsoft.com/download). Create a console project and install the Azure AI Projects Agents client library, its OpenAI extensions dependency, and Azure Identity:

```dotnetcli
dotnet new console --name ConfigureVoiceAgent --framework net8.0
cd ConfigureVoiceAgent
dotnet add package Azure.AI.Extensions.OpenAI --version 3.0.0
dotnet add package Azure.AI.Projects.Agents --version 3.0.0
dotnet add package Azure.Identity
```

Reference: [Azure AI Projects Agents client library for .NET](https://github.com/Azure/azure-sdk-for-net/tree/main/sdk/ai/Azure.AI.Projects.Agents).

Sign in with `az login`. Set these environment variables in the shell where you run the application:

- `FOUNDRY_PROJECT_ENDPOINT`: your project endpoint, in the form `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`.
- `FOUNDRY_VOICE_AGENT_NAME`: the name of the voice agent to configure.

::: zone-end

::: zone pivot="javascript"

Install version 2.11.0 or later of the Azure AI Projects client library as shown in [Install the packages](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=javascript#install-the-packages).

Use Node.js 22 or later. Configure the project as an ECMAScript module and install the packages:

```bash
npm init --yes
npm pkg set type=module
npm install "@azure/ai-projects@>=2.11.0" @azure/identity
```

Reference: [Voice Agents JavaScript samples](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/javascript/voice-agents).

Sign in with `az login`. Set `FOUNDRY_PROJECT_ENDPOINT` and `FOUNDRY_VOICE_AGENT_NAME` as shown in the [quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=javascript#set-environment-variables).

::: zone-end

::: zone pivot="azure-cli"

To configure the agent with `azure.yaml`, use azd 1.37.0 or later and `azure.ai.agents` 1.0.0 or later. For extension 1.0.0 or 1.1.0, first set the [voice feature switch](install-cli-foundry-extensions.md#enable-voice-agent-commands) in your shell. Sign in with `azd auth login`.

The BYOM deployment and PowerShell cleanup examples also require the [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli), signed in with `az login`. Use PowerShell 7.3 or later for those examples.

::: zone-end

## Understand the voice agent definition

A voice agent definition includes these parts:

| Part | Property | Purpose |
| --- | --- | --- |
| Protocol | `kind`, `sub_protocol` | Use `voice` and `realtime` for both realtime and cascaded voice agents. `live` selects GPT-Live, which is in preview. |
| Model | `model_type`, `model` | Selects which model serves the session. |
| Behavior | `instructions`, `greeting`, `structured_inputs` | Tells the agent what to do and what to say first. |
| Listening | `audio.input` | Sets input format, turn detection, noise reduction, and transcription. |
| Speaking | `audio.output`, `output_modalities` | Sets the voice, locale, speed, and what the agent emits. |
| Soundscape | `soundscape` | Adds background ambience and event cues to telephone calls. |
| Post-call delivery (preview) | `post_call` | Sends session metadata and the transcript to Event Grid or routines when a session ends. |
| Actions | `tools`, `tool_choice`, `parallel_tool_calls` | Defines what the agent can do during a call. |
| Latency | `interim_response` | Fills silence while the agent thinks or waits on a tool. |
| Data | `store` | Controls whether conversations are persisted. |

The values in `audio` and `avatar` are session defaults. A client can override supported fields with a `session.update` event when it connects.

This article describes voice agents that use the real-time protocol, which applies when `sub_protocol` is omitted or set to `realtime`. GPT-Live voice agents support a different set of settings. To run a voice agent on GPT-Live, see [Use GPT-Live in a voice agent](gpt-live-integration.md).

## Choose a managed or self-deployed model

Choose a **managed model** to get started quickly without manually deploying a model or maintaining that deployment. Choose a **self-deployed model** for a broader choice of models, reuse of existing quota or provisioned capacity, or supported model customization.

Both options use Foundry to run the voice agent and its speech pipeline. Self-deployed refers to the model deployment, not to hosting the voice agent yourself.

| Customer need | Managed model | Self-deployed model |
| --- | --- | --- |
| Get started with less setup | Select a model and start building your voice experience without a separate model deployment. | Reuse a compatible deployment you already have. If you don't have one, deploy the model first. |
| Use existing quota or capacity commitments | Use service-managed models when you don't need to reuse your own deployment's capacity. | Use available quota or provisioned throughput units (PTUs) on your model deployment, where supported. |
| Access a broader choice of models | Choose from the service-managed models available to your resource. | Use compatible deployments beyond the managed selection, including Anthropic Claude, Fireworks models, and chat-completion models on managed compute. |
| Customize the model for your scenario | Use the capabilities of the available service-managed models. | Use a supported fine-tuned model or custom weights to meet your application's requirements. |
| Meet model data-processing requirements | Choose this option when the service-managed choices meet your requirements. | Choose supported deployment locations for your model. |
| Customize safety for your voice experience | Configure custom guardrails in the voice-agent settings. | Configure custom guardrails in the voice-agent settings. |
| Minimize ongoing maintenance | Let the service manage the model deployment so you can focus on the voice experience. | Manage model capacity and updates yourself in exchange for more control over the deployment. |

Quota and PTU reuse apply to the model deployment; speech and other voice-agent charges still apply. For billing details, see [Pricing for voice-based agents](../concepts/voice-agent-pricing.md).

Some Voice Live models, such as `azure-realtime` and `microsoft-realtime-flash-1` (preview), are available only as service-managed models.

With a supported deployment in the same Foundry resource as your project, Foundry handles the model connection and authentication. You don't need the additional resource-managed-identity role assignment used by direct Voice Live BYOM. Normal Foundry project and model access permissions still apply.

### Choose the self-deployed model category

Self-deployed models aren't limited to speech-to-speech models. The service derives the voice architecture from the selected model; you don't configure the architecture separately.

| Model deployment | Voice architecture | Choose it when |
| --- | --- | --- |
| Azure OpenAI real-time models, such as `gpt-realtime` | Native speech-to-speech. | You want a real-time model to handle spoken input and output while using your own deployment. |
| Azure OpenAI text models | Cascaded speech recognition, text generation, and speech synthesis. | You want to reuse an existing text model or choose its reasoning and tool-calling capabilities. |
| [Anthropic Claude models in Foundry](../../foundry-models/how-to/use-foundry-models-claude.md) | Cascaded. | You want a supported Claude deployment to handle the conversation. |
| Other compatible chat-completion models, including [Fireworks models](../../how-to/fireworks/enable-fireworks-models.md) | Cascaded. | You need another model provider, an open-source model, or supported custom weights. |
| Chat-completion models on [managed compute](../../concepts/managed-compute-overview.md) | Cascaded. | You want an open-source model on dedicated GPU capacity that you configure in Foundry. |

Managed compute is a model deployment type, not the voice agent's `managed` model option. Select `self_deployed` when you use your own compatible managed compute deployment.

To use a GPT-Live deployment, such as `gpt-live-1`, create a GPT-Live voice agent instead. See [Use GPT-Live in a voice agent](gpt-live-integration.md).

Confirm model availability, deployment type, streaming support, required tools, and compatible speech settings for your project. Not every model or deployment type supports the same capabilities. In particular, a managed compute deployment must expose a compatible chat-completion interface; a non-chat model isn't a conversation model.

Use the deployment name in the configuration examples for your selected SDK or CLI. For complete creation examples with connection, read-back, and cleanup steps, see the [Python self-deployed model quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=python#create-with-a-self-deployed-model) and the [JavaScript self-deployed model quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=javascript#create-with-a-self-deployed-model).

### Reduce latency for self-deployed models

For a cascaded voice agent, time to first token (TTFT) affects how soon speech synthesis can start. Measure time to first audio as well: transcription, turn detection, synthesis, and client playback also affect when the caller hears a response.

- **Prefer nearby processing when available.** To reduce the network contribution to TTFT, evaluate a regional deployment colocated with your voice-agent resource, or a Data Zone deployment in the same geographic zone. Data Zone processing can span multiple regions; it doesn't pin inference to your resource's region. Compare measured latency with Global deployments under the same workload rather than assuming that a deployment type is always faster. Availability varies by model and provider. See [Deployment types](../../foundry-models/concepts/deployment-types.md).
- **Use asynchronous output filtering where supported.** Synchronous content filtering buffers generated text before releasing it, which can delay the first text available for speech synthesis. Review the asynchronous filtering guidance before configuring your deployment.
- **Size capacity for concurrent conversations.** Monitor utilization, throttling, and tail latency at your expected load. Consider provisioned throughput where the model supports it, or an appropriate deployment template and instance count for managed compute. Model capacity doesn't reserve capacity for every stage of the voice pipeline.
- **Keep prompts and responses focused.** Limit instructions, retrieved context, and tool definitions to what the conversation needs. Prefer short spoken answers and a model whose reasoning latency meets your requirements.

Keep the model version, prompts, tools, audio settings, and concurrency the same when comparing deployments. After a deployment or guardrail change finishes applying, start new test sessions and compare both TTFT and time to first audio. See [Voice agent tracing, monitoring, and evaluation](../concepts/voice-agent-observability.md).

### Use asynchronous content safety and guardrails

Both managed and self-deployed models support custom guardrails that you can configure on the voice agent. For configuration steps, see [Assign a guardrail](../../guardrails/how-to-create-guardrails.md#assign-a-guardrail).

For latency-sensitive voice applications, use asynchronous output content filtering where your model supports it and your safety policy permits delayed moderation. This approach is especially important for cascaded models: buffering text for synchronous checks can delay speech even when model inference is fast.

For Azure OpenAI text models, use a content-filtering configuration with **Asynchronous Filter** selected in the **Streaming** settings. Review the guardrail assigned to the voice agent, not only the model deployment's default. For configuration and behavior, see [Asynchronous filtering](../../openai/concepts/content-streaming.md#asynchronous-filtering-for-chat-completions).

For Anthropic, Fireworks, and other providers, check the filtering options supported by that model and deployment. Don't assume that the Azure OpenAI setting applies to every provider. Managed compute has separate [content-filtering limitations](../../concepts/managed-compute-overview.md#limitations); configure the safety controls your application requires rather than assuming built-in filtering is present.

Important

Asynchronous filtering doesn't disable safety checks, but content can be spoken before a delayed policy-violation signal arrives. Spoken content can't be retracted. Keep required safety controls enabled and test how the application handles blocked responses. If your policy requires moderation before any output is heard, use synchronous checks and account for the added latency.

::: zone pivot="python"

## Choose the model

The SDK examples build a single definition. Start with this example, add the configuration snippets you need in the same script, and finish with Save and test the agent. Run the input-audio example before the transcription and output-audio examples, which reuse its configuration objects.

Set `model_type` and `model` together. `model_type` selects how the model is served, and `model` names it:

- `managed`: the service hosts the model. Set `model` to a service-managed model name, such as `gpt-realtime-2.1`, `azure-realtime`, or `microsoft-realtime-flash-1` (preview).
- `self_deployed`: the service uses your own deployment. Set `model` to the Foundry deployment name.

The service derives the architecture, real-time or cascaded, from the model you select. You don't configure it separately. When you select `microsoft-realtime-flash-1` (preview), use an Azure voice type (`azure-standard`, `azure-custom`, `azure-personal`, or `avatar-voice-sync`), and use `azure-speech` or `mai-transcribe` when input transcription is enabled.

```python
from azure.ai.projects.models import VoiceAgentDefinition, VoiceModelType

definition = VoiceAgentDefinition(
    model_type=VoiceModelType.MANAGED,
    model="gpt-realtime-2.1",
    instructions=(
        "You are a friendly voice assistant. Keep replies short and natural."
    ),
)
```

Reference: [Azure AI Projects client library for Python](https://aka.ms/azsdk/azure-ai-projects-v2/python/code).

## Write instructions and a greeting

`instructions` is the system message inserted into the model's context. Write it for speech: short sentences, no markdown, and no lists that a caller can't hear. For detailed guidance, see [Optimize voice agent instructions](optimize-voice-agent-instructions.md).

### Configure a session-start greeting

Set `definition.greeting` to make the agent speak when a session starts, before the caller sends a turn. Choose one of two modes:

- `template`: the agent speaks the exact rendered `text`. Use this mode when the opening line must be predictable or preapproved.
- `llm_generated`: the session model authors the opening turn from a `prompt`. Its `tool_choice` defaults to `none`.

Both modes accept Handlebars placeholders that resolve against `structured_inputs`. Declare one `structured_inputs` entry for every placeholder you use. If a placeholder has no matching entry, the session fails to start.

```python
from azure.ai.projects.models import (
    StructuredInputDefinition,
    VoiceAgentTemplateGreetingConfig,
)

definition.greeting = VoiceAgentTemplateGreetingConfig(
    text=(
        "Welcome to {{company_name}}. I can help with orders and returns. "
        "What do you need today?"
    )
)
definition.structured_inputs = {
    "company_name": StructuredInputDefinition(
        description="The company name spoken in the greeting.",
        schema={"type": "string"},
        default_value="Contoso",
    )
}
```

Reference: [Azure AI Projects client library for Python](https://aka.ms/azsdk/azure-ai-projects-v2/python/code).

Templates render once per session, before the live session starts.

To let the session model write the opening line instead, replace the greeting with a scoped prompt:

```python
from azure.ai.projects.models import VoiceAgentLlmGeneratedGreetingConfig

definition.greeting = VoiceAgentLlmGeneratedGreetingConfig(
    prompt="Greet the caller warmly in one sentence and ask how you can help.",
    tool_choice="none",
)
```

Reference: [Azure AI Projects client library for Python](https://aka.ms/azsdk/azure-ai-projects-v2/python/code).

Set `definition.greeting` to `None` if the agent should wait for the caller instead. After changing the greeting, save and test a new agent version.

The greeting streams through the normal response events; don't send a user message or `response.create` to trigger it. Receive the greeting's response before sending the first user turn, as shown in the [quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=python#talk-to-the-agent).

## Configure input audio

`audio.input` controls how the agent listens.

### Set turn detection

Turn detection decides when the caller stops speaking. Server-side turn detection is on by default. Set `turn_detection` to `None` to disable it, in which case your client must trigger each response.

| Type | Use it when |
| --- | --- |
| `server_vad` | You want straightforward silence-based detection. This type suits most business scenarios. |
| `semantic_vad` | You want the OpenAI semantic end-of-turn model. |
| `azure_semantic_vad` | You want Azure semantic detection with an explicit `languages` list. |
| `azure_semantic_vad_en` | Your callers speak English only. |
| `azure_semantic_vad_multilingual` | Your callers switch languages within a call. |

The Azure semantic types share these options:

| Option | Effect |
| --- | --- |
| `threshold` | Activation sensitivity, from 0 to 1. Raise it in noisy environments. |
| `prefix_padding_ms` | Audio kept before detected speech. |
| `silence_duration_ms` | Silence required before the turn ends. Increase it when callers pause often. |
| `idle_timeout_ms` | Maximum idle time before the detector ends the turn. |
| `speech_duration_ms` | Minimum speech needed to trigger detection. |
| `remove_filler_words` | Drops filler words from transcription. Defaults to `False`. |
| `create_response` | Creates a response automatically when speech stops. Defaults to `True`. |
| `interrupt_response` | Lets caller speech interrupt the agent. Defaults to `True`. |
| `end_of_utterance_detection` | Adds a semantic end-of-utterance model. Set to `None` to disable. |

Set `auto_truncate` to `True` to truncate the input audio buffer automatically when speech stops.

```python
from azure.ai.projects.models import (
    RealtimeAudioFormatsAudioPcm,
    VoiceAgentAudioConfig,
    VoiceAgentAudioInputConfig,
    VoiceAgentServerVadTurnDetection,
)

input_audio = VoiceAgentAudioInputConfig(
    format=RealtimeAudioFormatsAudioPcm(rate=24000),
    turn_detection=VoiceAgentServerVadTurnDetection(
        threshold=0.5,
        prefix_padding_ms=300,
        silence_duration_ms=500,
    ),
)
audio_config = VoiceAgentAudioConfig(input=input_audio)
definition.audio = audio_config
```

Reference: [Azure AI Projects client library for Python](https://aka.ms/azsdk/azure-ai-projects-v2/python/code).

### Reduce noise and echo

Set `noise_reduction.type` based on the noise and speakers in your scenario:

| `type` | Recommended scenario |
| --- | --- |
| `azure_deep_noise_suppression` | General-purpose background-noise suppression. |
| `azure_deep_noise_suppression_headset` | Background speech causes unwanted turns or interruptions, such as in phone calls or headset conversations. |
| `azure_personal_noise_suppression` | The agent needs to focus on one caller while other people speak nearby. |

Test the selected mode with your channel's audio. Set `noise_reduction` to `None` to disable it.

Set `echo_cancellation` when the agent's own output can be picked up by the caller's microphone. `reference_source` defaults to `server`. Use `client` with two interleaved input channels when your client supplies the reference signal.

### Transcribe caller speech

`transcription` runs asynchronous transcription of input audio. Set it to `None` to disable transcription.

Set `model` to a transcription model name, such as `azure-speech`, `whisper-1`, `gpt-4o-transcribe`, or `gpt-4o-mini-transcribe`. This value is a model name, not a Foundry deployment name.

Two Foundry extensions help with domain vocabulary:

- `phrase_list`: phrase hints that bias recognition toward domain terms, such as product names.
- `custom_speech`: your custom speech deployments, keyed by locale.

```python
from azure.ai.projects.models import (
    VoiceAgentInputTranscription,
    VoiceAgentInputTranscriptionModel,
)

input_audio.transcription = VoiceAgentInputTranscription(
    model=VoiceAgentInputTranscriptionModel.AZURE_SPEECH,
    phrase_list=["Contoso Aurora", "SKU 4471"],
)
```

Reference: [Azure AI Projects client library for Python](https://aka.ms/azsdk/azure-ai-projects-v2/python/code).

## Configure output audio

The `audio.output` setting controls how the agent sounds. The `voice_type` setting selects the voice implementation, and it determines which other fields apply:

| `voice_type` | Applicable fields |
| --- | --- |
| `openai` | `voice`, `speed` |
| `azure-standard` | `voice`, `voice_locale`, `speed`, `voice_temperature`, `custom_lexicon_url`, `custom_text_normalization_url`, `prefer_locales`, `style`, `pitch`, `volume` |
| `azure-custom` | The `azure-standard` fields except `style`, plus `custom_voice_endpoint_id` |
| `azure-personal` | The `azure-standard` fields except `style`, plus `personal_voice_model` |
| `avatar-voice-sync` | The `azure-standard` fields except `voice` and `style`, plus `personal_voice_model`. The voice name comes from the avatar. |
| `azure-realtime-native` | `voice`, `speed` |

The `format` and `output_audio_timestamp_types` settings apply to every voice type. Output defaults to 24-kHz PCM. The `speed` setting accepts values from 0.25 through 1.5 and defaults to 1. Set `output_audio_timestamp_types` to `["word"]` when your client needs word-level timing, for example to highlight text as the agent speaks.

```python
from azure.ai.projects.models import VoiceAgentAudioOutputConfig, VoiceType

audio_config.output = VoiceAgentAudioOutputConfig(
    voice="en-US-AvaNeural",
    voice_type=VoiceType.AZURE_STANDARD,
    speed=1.0,
)
```

Reference: [Azure AI Projects client library for Python](https://aka.ms/azsdk/azure-ai-projects-v2/python/code).

The `output_modalities` setting defaults to `["audio"]`. Add `text` when your client also renders the transcript. Use `animation` and `avatar` only when you configure an avatar.

## Configure telephone soundscape

`soundscape` adds background ambience and event cues to telephone calls.

| Track | Playback when configured |
| --- | --- |
| `background` | Loops during caller speech, agent speech, silence, and tool execution. |
| `working` | Loops after a delay while a non-call-control tool is pending and no speech or another cue is queued or playing. |
| `opening` | Plays once before the first agent speech. Caller speech can interrupt it. |
| `transfer` | Plays after announcement speech finishes and before a committed call transfer. |
| `closing` | Plays after farewell speech finishes and before a committed session end. |

Supported built-in sounds are `office`, `call_center`, `busy_street`, `people_talking`, `street_and_metro_station`, `ding1`, and `ding2`. Custom audio sources aren't supported.

`gain` ranges from 0 to 1 (default 1) and controls the track's volume independently of agent speech.

`working.delay_ms` takes a `timedelta` from zero to 10 seconds (default one second). It delays the working sound, not tool execution.

Enable quiet office ambience and a working loop with a one-second delay:

```python
from datetime import timedelta

from azure.ai.projects.models import (
    VoiceAgentSoundscapeConfig,
    VoiceAgentSoundscapeSourceConfig,
    VoiceAgentSoundscapeTrackConfig,
    VoiceAgentSoundscapeWorkingTrackConfig,
)

definition.soundscape = VoiceAgentSoundscapeConfig(
    background=VoiceAgentSoundscapeTrackConfig(
        source=VoiceAgentSoundscapeSourceConfig(name="office"),
        gain=0.1,
    ),
    working=VoiceAgentSoundscapeWorkingTrackConfig(
        source=VoiceAgentSoundscapeSourceConfig(name="call_center"),
        gain=0.2,
        delay_ms=timedelta(milliseconds=1000),
    ),
)
```

Reference: [Azure AI Projects client library for Python](https://aka.ms/azsdk/azure-ai-projects-v2/python/code).

Omit a track to disable it, or set `definition.soundscape = VoiceAgentSoundscapeConfig()` to disable all tracks. Don't use `null` or empty track objects. Setting `gain` to 0 only mutes a track; its scheduling and cue duration still apply.

Save the complete desired definition as a new agent version, then test it with a new [telephone call](voice-agent-telephony-channels.md). Existing calls keep their configuration; `session.update` can't override soundscape.

Browser WebRTC, direct WebSocket, and playground sessions don't render these sounds. Saved conversation recordings don't include them.

## Configure post-call delivery

Set `post_call` to send session metadata and the transcript to Event Grid or a routine when the session ends. Create the destinations first, as described in [Configure post-call delivery](configure-voice-agent-post-call-delivery.md).

Post-call delivery is in preview. Set `definition.post_call` to a `VoiceAgentPostCallConfig`, and create the client with `allow_preview=True` so that `create_version` sends the `VoiceAgents=V1Preview` opt-in. For a complete example, see the [Python post-call example](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent-post-call-delivery?pivots=python#configure-the-voice-agent).

## Attach tools

The `tools` list defines what the agent can do during a call. The service supports four kinds of tools:

| Kind | Executed by | Notes |
| --- | --- | --- |
| `function` | Your client | The service forwards the call over the live session, and your app returns the result. |
| `mcp` | The service | Points at a remote MCP server. |
| `toolbox` | The service | References a versioned Foundry toolbox by `toolbox_name` and `toolbox_version`. |
| `system` | The service | Built-in conversation and telephony actions configured in the agent definition. `end_conversation` lets the agent end the call. |

Attach server-side tools such as web search, Foundry IQ (Azure AI Search), and OpenAPI tools through a toolbox rather than declaring them directly. See [Create and manage a toolbox in Foundry](tools/toolbox.md).

For `mcp` and `toolbox` tools, `response_scheduling` decides when the result turns into speech:

| Value | Behavior |
| --- | --- |
| `when_idle` | Responds when the conversation is idle. This value is the default. |
| `interrupt` | Interrupts the active response. |
| `skip_if_busy` | Responds only when no response is active. |
| `silent` | Doesn't create a follow-up response. |

`tool_choice` defaults to `auto`. Set it to `none` to block tool calls, `required` to force at least one, or name a specific function or MCP tool.

```python
from azure.ai.projects.models import (
    RealtimeFunctionToolParameters,
    VoiceAgentEndConversationSystemTool,
    VoiceAgentFunctionTool,
)

get_order_status = VoiceAgentFunctionTool(
    name="get_order_status",
    description="Look up the status of a customer order.",
    parameters=RealtimeFunctionToolParameters(
        {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "string",
                    "description": "The order number.",
                }
            },
            "required": ["order_id"],
        }
    ),
)

definition.tools = [
    get_order_status,
    VoiceAgentEndConversationSystemTool(),
]
```

Reference: [Azure AI Projects client library for Python](https://aka.ms/azsdk/azure-ai-projects-v2/python/code).

This example registers the function schema. Your realtime client must implement `get_order_status` and return its result when the agent calls it.

### Attach a toolbox

Use `VoiceAgentToolboxTool` to attach an existing toolbox version. Replace `<toolbox-name>` and `<toolbox-version>` with the name and immutable version of a toolbox in your project.

```python
from azure.ai.projects.models import VoiceAgentToolboxTool

definition.tools = [
    VoiceAgentToolboxTool(
        toolbox_name="<toolbox-name>",
        toolbox_version="<toolbox-version>",
        response_scheduling="when_idle",
    ),
]
```

Reference: [Voice agent tools Python sample](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/voice-agents/voice_agent_with_tools.py).

This example replaces the individual tool list with the toolbox. Continue with Save and test the agent, then make a request that uses one of the toolbox's tools.

Important

To reduce latency when you use a toolbox, test your voice agent without tool search first. Exposing the toolbox's tools directly to the model avoids an extra discovery step. Use [tool search](tools/tool-search.md) primarily for larger toolboxes with more than 10–15 tools.

Configure tool search on the toolbox version, not on the voice-agent toolbox reference.

## Cover tool latency with interim responses

Silence during a tool call sounds like a dropped call. By using `interim_response`, the agent can speak while it waits.

Set `triggers` to `latency`, `tool`, or both. The default value for `latency_threshold_ms` is 2,000 milliseconds. Choose one of two modes:

- `static_interim_response`: the service picks from your `texts` list. This mode adds no model latency.
- `llm_interim_response`: a model authors the filler from `instructions`. The default value for `max_completion_tokens` is 50.

```python
from datetime import timedelta

from azure.ai.projects.models import VoiceAgentStaticInterimResponseConfig

definition.interim_response = VoiceAgentStaticInterimResponseConfig(
    triggers=["latency", "tool"],
    texts=["Let me check that for you.", "One moment while I look that up."],
    latency_threshold_ms=timedelta(milliseconds=1500),
)
```

Reference: [Azure AI Projects client library for Python](https://aka.ms/azsdk/azure-ai-projects-v2/python/code).

In Python, `latency_threshold_ms` takes a `datetime.timedelta`. The SDK serializes it as milliseconds.

## Persist conversations

The default value for `store` is `False`, so nothing is persisted. Set it to `True` to persist the conversation, which includes the transcript, the event timeline, and raw audio. There's no separate audio-logging switch: audio is persisted only as part of `store`.

A client can override `store` for a single session by using the `store` query parameter in the connect request. For information about what you can read back afterward, see [Voice agent tracing, monitoring, and evaluation](../concepts/voice-agent-observability.md).

## Limit response length

Set `max_output_tokens` to a token count to cap each response, or to `inf` for no cap. Capping output is an effective way to keep spoken replies short.

Use `include` to add optional fields to service output, such as `item.input_audio_transcription.logprobs` or `item.input_audio_transcription.phrases`.

## Save and test the agent

After applying your selected configuration snippets, create a version for the agent named in `FOUNDRY_VOICE_AGENT_NAME`. The following code uses your project endpoint and credentials:

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
agent_name = os.environ["FOUNDRY_VOICE_AGENT_NAME"]

with (
    DefaultAzureCredential() as credential,
    AIProjectClient(
        endpoint=endpoint, credential=credential
    ) as project_client,
):
    created = project_client.agents.create_version(
        agent_name=agent_name, definition=definition
    )
    print(f"Created voice agent '{agent_name}', version {created.version}")
```

Reference: [Azure AI Projects client library for Python](https://aka.ms/azsdk/azure-ai-projects-v2/python/code).

The agent endpoint is live as soon as the version exists. Connect to it over the voice protocol WebSocket route:

```text
wss://{project-endpoint}/agents/{agent-name}/endpoint/protocols/voice?api-version=v1
```

Authenticate the upgrade with a Microsoft Entra bearer token. To test a version that isn't the active one, pass the version override on the connect request instead of changing the active version.

For an end-to-end walkthrough, see [Quickstart: Create a voice-based prompt agent](../quickstarts/prompt-voice-agent.md).

::: zone-end

::: zone pivot="csharp"

## Choose the model

The SDK examples build a single definition. Start with this example in `Program.cs`, add the configuration snippets you need, and finish with Save and test the agent. Place all `using` directives at the top of the file. Run the input-audio example before the transcription and output-audio examples, which reuse its configuration objects.

Set `ModelType` and `Model` together. `ModelType` selects how the model is served, and `Model` names it:

- `VoiceModelType.Managed`: the service hosts the model. Set `Model` to a service-managed model name, such as `gpt-realtime-2.1`, `azure-realtime`, or `microsoft-realtime-flash-1` (preview).
- `VoiceModelType.SelfDeployed`: the service uses your own deployment. Set `Model` to the Foundry deployment name.

The service derives the architecture, real-time or cascaded, from the model you select. You don't configure it separately. When you select `microsoft-realtime-flash-1` (preview), use an Azure voice type (`AzureStandard`, `AzureCustom`, `AzurePersonal`, or `AvatarVoiceSync`), and use `azure-speech` or `mai-transcribe` when input transcription is enabled.

```csharp
#pragma warning disable AAIP001, OPENAI002

using Azure.AI.Projects.Agents;

VoiceAgentDefinition definition = new()
{
    ModelType = VoiceModelType.Managed,
    Model = "gpt-realtime-2.1",
    Instructions = "You are a friendly voice assistant. " +
        "Keep replies short and natural.",
};
```

Reference: [VoiceAgentDefinition](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentDefinition.cs).

The `#pragma` directive acknowledges that the voice agent types in `Azure.AI.Projects.Agents` 3.0.0 are marked experimental (`AAIP001`), and that the input-audio example uses an experimental OpenAI audio format type (`OPENAI002`). Keep it at the top of `Program.cs`.

## Write instructions and a greeting

`Instructions` is the system message inserted into the model's context. Write it for speech: short sentences, no markdown, and no lists that a caller can't hear. For detailed guidance, see [Optimize voice agent instructions](optimize-voice-agent-instructions.md).

### Configure a session-start greeting

Set `definition.Greeting` to make the agent speak when a session starts, before the caller sends a turn. Choose one of two modes:

- `VoiceAgentTemplateGreetingConfiguration`: the agent speaks the exact rendered `Text`. Use this mode when the opening line must be predictable or preapproved.
- `VoiceAgentLlmGeneratedGreetingConfiguration`: the session model authors the opening turn from a `Prompt`. Its `ToolChoice` defaults to `none`.

Both modes accept Handlebars placeholders that resolve against `StructuredInputs`. Declare one entry for every placeholder you use. If a placeholder has no matching entry, the session fails to start.

```csharp
using System;
using Azure.AI.Projects.Agents;

definition.Greeting = new VoiceAgentTemplateGreetingConfiguration(
    "Welcome to {{company_name}}. I can help with orders and returns. " +
    "What do you need today?");

definition.StructuredInputs["company_name"] = new StructuredInputDefinition
{
    Description = "The company name spoken in the greeting.",
    Schema = { ["type"] = BinaryData.FromObjectAsJson("string") },
    DefaultValue = BinaryData.FromObjectAsJson("Contoso"),
};
```

Reference: [VoiceAgentTemplateGreetingConfiguration](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentTemplateGreetingConfiguration.cs), [StructuredInputDefinition](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/StructuredInputDefinition.cs).

Templates render once per session, before the live session starts.

To let the session model write the opening line instead, replace the greeting with a scoped prompt:

```csharp
using Azure.AI.Projects.Agents;

definition.Greeting = new VoiceAgentLlmGeneratedGreetingConfiguration(
    "Greet the caller warmly in one sentence and ask how you can help.")
{
    ToolChoice = ToolChoiceLiteral.None,
};
```

Reference: [VoiceAgentLlmGeneratedGreetingConfiguration](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentLlmGeneratedGreetingConfiguration.cs).

Set `definition.Greeting` to `null` if the agent should wait for the caller instead. After changing the greeting, save and test a new agent version.

The greeting streams through the normal response events. Receive the greeting's response before sending the first user turn; don't send a user message or `response.create` to trigger it.

## Configure input audio

`Audio.Input` controls how the agent listens.

### Set turn detection

Turn detection decides when the caller stops speaking. Server-side turn detection is on by default. When you turn off turn detection, your client must trigger each response.

| C# type | Use it when |
| --- | --- |
| `VoiceAgentServerVadTurnDetection` | You want straightforward silence-based detection. This type suits most business scenarios. |
| `VoiceAgentSemanticVadTurnDetection` | You want the OpenAI semantic end-of-turn model. |
| `VoiceAgentAzureSemanticVadTurnDetection` | You want Azure semantic detection with an explicit `Languages` list. |
| `VoiceAgentAzureSemanticVadEnTurnDetection` | Your callers speak English only. |
| `VoiceAgentAzureSemanticVadMultilingualTurnDetection` | Your callers switch languages within a call. |

The Azure semantic types share these options:

| Property | Effect |
| --- | --- |
| `Threshold` | Activation sensitivity, from 0 to 1. Raise it in noisy environments. |
| `PrefixPadding` | Audio kept before detected speech. |
| `SilenceDuration` | Silence required before the turn ends. Increase it when callers pause often. |
| `IdleTimeout` | Maximum idle time before the detector ends the turn. |
| `SpeechDuration` | Minimum speech needed to trigger detection. |
| `RemoveFillerWords` | Drops filler words from transcription. Defaults to `false`. |
| `CreateResponseEnabled` | Creates a response automatically when speech stops. Defaults to `true`. |
| `InterruptResponseEnabled` | Lets caller speech interrupt the agent. Defaults to `true`. |
| `EndOfUtteranceDetection` | Adds a semantic end-of-utterance model. |

Turn detection duration properties, such as `PrefixPadding` and `SilenceDuration`, use `TimeSpan`. The SDK serializes them as milliseconds.

Set `AutoTruncate` to `true` on the turn-detection configuration to truncate the input audio buffer automatically when speech stops.

```csharp
using Azure.AI.Projects.Agents;
using OpenAI.Realtime;

VoiceAgentAudioInputConfiguration inputAudio = new()
{
    Format = new RealtimePcmAudioFormat(),
    TurnDetection = new VoiceAgentServerVadTurnDetection
    {
        Threshold = 0.5,
        PrefixPadding = TimeSpan.FromMilliseconds(300),
        SilenceDuration = TimeSpan.FromMilliseconds(500),
    },
};
VoiceAgentAudioConfiguration audioConfig = new() { Input = inputAudio };
definition.Audio = audioConfig;
```

Reference: [VoiceAgentAudioInputConfiguration](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentAudioInputConfiguration.cs), [VoiceAgentServerVadTurnDetection](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentServerVadTurnDetection.cs).

`RealtimePcmAudioFormat` defaults to 24-kHz PCM. Send audio in the configured format.

### Reduce noise and echo

Set `inputAudio.NoiseReduction` to a `VoiceAgentNoiseReduction` instance. Choose `VoiceAgentNoiseReductionType.AzureDeepNoiseSuppression` for general-purpose background-noise suppression, `AzureDeepNoiseSuppressionHeadset` when background speech causes unwanted turns or interruptions, such as in phone calls or headset conversations, or `AzurePersonalNoiseSuppression` when the agent needs to focus on one caller while other people speak nearby.

Set `inputAudio.EchoCancellation` to a `VoiceAgentEchoCancellation` instance when the agent's output can be picked up by the caller's microphone. `ReferenceSource` defaults to `Server`. Use `Client` with two interleaved input channels when your client supplies the reference signal.

### Transcribe caller speech

`Transcription` runs asynchronous transcription of input audio. Set `Model` to a transcription model name, not a Foundry deployment name. Supported names include `azure-speech`, `whisper-1`, `gpt-4o-transcribe`, and `gpt-4o-mini-transcribe`.

Two Foundry extensions help with domain vocabulary:

- `PhraseList`: phrase hints that bias recognition toward domain terms, such as product names.
- `CustomSpeech`: your custom speech deployments, keyed by locale.

```csharp
using Azure.AI.Projects.Agents;

inputAudio.Transcription = new VoiceAgentInputTranscription(
    VoiceAgentInputTranscriptionModel.AzureSpeech)
{
    PhraseList = { "Contoso Aurora", "SKU 4471" },
};
```

Reference: [VoiceAgentInputTranscription](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentInputTranscription.cs).

## Configure output audio

`Audio.Output` controls how the agent sounds. `VoiceType` selects the voice implementation and determines which other properties apply:

| `VoiceType`value | Applicable properties |
| --- | --- |
| `Openai` | `Voice`, `Speed` |
| `AzureStandard` | `Voice`, `VoiceLocale`, `Speed`, `VoiceTemperature`, `CustomLexiconUri`, `CustomTextNormalizationUri`, `PreferLocales`, `Style`, `Pitch`, `Volume` |
| `AzureCustom` | The `AzureStandard` properties except `Style`, plus `CustomVoiceEndpointId` |
| `AzurePersonal` | The `AzureStandard` properties except `Style`, plus `PersonalVoiceModel` |
| `AvatarVoiceSync` | The `AzureStandard` properties except `Voice` and `Style`, plus `PersonalVoiceModel`. The voice name comes from the avatar. |
| `AzureRealtimeNative` | `Voice`, `Speed` |

`Format` and `OutputAudioTimestampTypes` apply to every voice type. Output defaults to 24-kHz PCM. `Speed` accepts values from 0.25 through 1.5 and defaults to 1.

```csharp
using Azure.AI.Projects.Agents;

audioConfig.Output = new VoiceAgentAudioOutputConfiguration
{
    Voice = "en-US-AvaNeural",
    VoiceType = VoiceType.AzureStandard,
    Speed = 1.0f,
};
```

Reference: [VoiceAgentAudioOutputConfiguration](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentAudioOutputConfiguration.cs).

Add `VoiceAgentAudioTimestampType.Word` to `OutputAudioTimestampTypes` when your client needs word-level timing, for example to highlight text as the agent speaks.

`OutputModalities` defaults to audio. To request both audio and text, add `VoiceOutputModality.Audio` and `VoiceOutputModality.Text` to the collection. Use `Animation` and `Avatar` only when you configure an avatar.

## Configure telephone soundscape

`Soundscape` adds background ambience and event cues to telephone calls.

| Property | Playback when configured |
| --- | --- |
| `Background` | Loops during caller speech, agent speech, silence, and tool execution. |
| `Working` | Loops after a delay while a non-call-control tool is pending and no speech or another cue is queued or playing. |
| `Opening` | Plays once before the first agent speech. Caller speech can interrupt it. |
| `Transfer` | Plays after announcement speech finishes and before a committed call transfer. |
| `Closing` | Plays after farewell speech finishes and before a committed session end. |

Choose a `VoiceAgentSoundscapeSound` value: `Office`, `CallCenter`, `BusyStreet`, `PeopleTalking`, `StreetAndMetroStation`, `Ding1`, or `Ding2`. Custom audio sources aren't supported.

`Gain` ranges from 0 to 1 (default 1) and controls the track's volume independently of agent speech.

`Working.Delay` takes a `TimeSpan` from zero to 10 seconds (default one second). It delays the working sound, not tool execution.

Enable quiet office ambience and a working loop with a one-second delay:

```csharp
using System;
using Azure.AI.Projects.Agents;

definition.Soundscape = new VoiceAgentSoundscapeConfiguration
{
    Background = new VoiceAgentSoundscapeTrackConfiguration(
        new VoiceAgentSoundscapeSourceConfiguration(VoiceAgentSoundscapeSound.Office))
    {
        Gain = 0.1,
    },
    Working = new VoiceAgentSoundscapeWorkingTrackConfiguration(
        new VoiceAgentSoundscapeSourceConfiguration(
            VoiceAgentSoundscapeSound.CallCenter))
    {
        Gain = 0.2,
        Delay = TimeSpan.FromMilliseconds(1000),
    },
};
```

Reference: [VoiceAgentSoundscapeConfiguration](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentSoundscapeConfiguration.cs), [VoiceAgentSoundscapeWorkingTrackConfiguration](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentSoundscapeWorkingTrackConfiguration.cs).

Omit a track to disable it, or set `definition.Soundscape = new VoiceAgentSoundscapeConfiguration()` to disable all tracks. Don't send JSON `null` or empty track objects. Setting `Gain` to 0 only mutes a track; its scheduling and cue duration still apply.

Save the complete desired definition as a new agent version, then test it with a new [telephone call](voice-agent-telephony-channels.md). Existing calls keep their configuration; `session.update` can't override soundscape.

Browser WebRTC, direct WebSocket, and playground sessions don't render these sounds. Saved conversation recordings don't include them.

## Configure post-call delivery

Set `PostCall` to send session metadata and the transcript to Event Grid or a routine when the session ends. Create the destinations first, as described in [Configure post-call delivery](configure-voice-agent-post-call-delivery.md).

Post-call delivery is in preview and requires the `VoiceAgents=V1Preview` opt-in. The typed post-call models require `Azure.AI.Projects.Agents` version 3.0.0 or later. For package setup and a complete example, see the [C# post-call example](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent-post-call-delivery?pivots=csharp#configure-the-voice-agent).

## Attach tools

The `Tools` collection defines what the agent can do during a call. The service supports four kinds of tools:

| Kind | Executed by | Notes |
| --- | --- | --- |
| `function` | Your client | The service forwards the call over the live session, and your app returns the result. |
| `mcp` | The service | Points at a remote MCP server. |
| `toolbox` | The service | References a versioned Foundry toolbox. |
| `system` | The service | Built-in conversation and telephony actions configured in the agent definition. `VoiceAgentEndConversationSystemTool` lets the agent end the call. |

Attach server-side tools such as web search, Foundry IQ, and OpenAPI tools through a toolbox rather than declaring them directly. See [Create and manage a toolbox in Foundry](tools/toolbox.md).

For MCP and toolbox tools, `ResponseScheduling` decides when the result turns into speech. Set it to a `VoiceAgentToolResponseScheduling` value:

| Value | Behavior |
| --- | --- |
| `WhenIdle` | Responds when the conversation is idle. This value is the default. |
| `Interrupt` | Interrupts the active response. |
| `SkipIfBusy` | Responds only when no response is active. |
| `Silent` | Doesn't create a follow-up response. |

`ToolChoice` defaults to `auto`. Set it to `ToolChoiceLiteral.None` to block tool calls, or to `ToolChoiceLiteral.Required` to force at least one. To force a specific function, pass its name, for example `new ToolChoiceOption("get_order_status")`.

```csharp
using System;
using System.ClientModel.Primitives;
using Azure.AI.Projects.Agents;

VoiceAgentFunctionTool getOrderStatus = new("get_order_status")
{
    Description = "Look up the status of a customer order.",
    Parameters = ModelReaderWriter.Read<RealtimeFunctionToolParameters>(
        BinaryData.FromObjectAsJson(new
        {
            type = "object",
            properties = new
            {
                order_id = new
                {
                    type = "string",
                    description = "The order number.",
                },
            },
            required = new[] { "order_id" },
        })),
};

definition.Tools.Add(getOrderStatus);
definition.Tools.Add(new VoiceAgentEndConversationSystemTool());
```

Reference: [VoiceAgentFunctionTool](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentFunctionTool.cs), [ModelReaderWriter.Read](https://learn.microsoft.com/en-us/dotnet/api/system.clientmodel.primitives.modelreaderwriter.read).

This example registers the function schema. Your realtime client must implement `get_order_status` and return its result when the agent calls it.

### Attach a toolbox

Use `VoiceAgentToolboxTool` to attach an existing toolbox version. Replace `<toolbox-name>` and `<toolbox-version>` with the name and immutable version of a toolbox in your project.

```csharp
using Azure.AI.Projects.Agents;

definition.Tools.Clear();
definition.Tools.Add(new VoiceAgentToolboxTool(
    toolboxName: "<toolbox-name>",
    toolboxVersion: "<toolbox-version>")
{
    ResponseScheduling = VoiceAgentToolResponseScheduling.WhenIdle,
});
```

Reference: [VoiceAgentToolboxTool](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentToolboxTool.cs).

This example replaces the individual tool list with the toolbox. Continue with Save and test the agent, then make a request that uses one of the toolbox's tools.

Important

To reduce latency when you use a toolbox, test your voice agent without tool search first. Exposing the toolbox's tools directly to the model avoids an extra discovery step. Use [tool search](tools/tool-search.md) primarily for larger toolboxes with more than 10–15 tools.

Configure tool search on the toolbox version, not on the voice-agent toolbox reference.

## Cover tool latency with interim responses

Silence during a tool call sounds like a dropped call. By using `InterimResponse`, the agent can speak while it waits.

Add `VoiceAgentInterimResponseTrigger.Latency`, `Tool`, or both to `Triggers`. The default latency threshold is 2,000 milliseconds. Choose one of two modes:

- `VoiceAgentStaticInterimResponseConfiguration`: the service picks from your `Texts` collection. This mode adds no model latency.
- `VoiceAgentLlmInterimResponseConfiguration`: a model authors the filler from `Instructions`. The default value for `MaxCompletionTokens` is 50.

```csharp
using System;
using Azure.AI.Projects.Agents;

definition.InterimResponse = new VoiceAgentStaticInterimResponseConfiguration
{
    Triggers =
    {
        VoiceAgentInterimResponseTrigger.Latency,
        VoiceAgentInterimResponseTrigger.Tool,
    },
    Texts =
    {
        "Let me check that for you.",
        "One moment while I look that up.",
    },
    LatencyThreshold = TimeSpan.FromMilliseconds(1500),
};
```

Reference: [VoiceAgentStaticInterimResponseConfiguration](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentStaticInterimResponseConfiguration.cs), [VoiceAgentInterimResponseConfiguration](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/Models/VoiceAgentInterimResponseConfiguration.cs).

In C#, `LatencyThreshold` takes a `TimeSpan`. The SDK serializes it as milliseconds.

## Persist conversations

The default value for `Store` is `false`, so nothing is persisted. Set `definition.Store = true` to persist the conversation, which includes the transcript, the event timeline, and raw audio. There's no separate audio-logging switch: audio is persisted only as part of `Store`.

A client can override this setting for a single session by using the `store` query parameter in the connect request. For information about what you can read back afterward, see [Voice agent tracing, monitoring, and evaluation](../concepts/voice-agent-observability.md).

## Limit response length

Set `MaxOutputTokens` to a token count, such as `200`, to cap each response, or to `VoiceAgentMaxOutputTokens.Infinity` for no cap. Capping output is an effective way to keep spoken replies short.

Use `Include` to add optional fields to service output. For example, add `VoiceAgentSessionIncludeOption.InputAudioTranscriptionLogprobs` or `VoiceAgentSessionIncludeOption.InputAudioTranscriptionPhrases`.

## Save and test the agent

After applying your selected configuration snippets, create a version for the agent named in `FOUNDRY_VOICE_AGENT_NAME`. The following code uses your project endpoint and credentials:

```csharp
using System;
using System.ClientModel;
using System.ClientModel.Primitives;
using Azure.AI.Projects.Agents;
using Azure.Identity;

string projectEndpoint =
    Environment.GetEnvironmentVariable("FOUNDRY_PROJECT_ENDPOINT")
    ?? throw new InvalidOperationException("Set FOUNDRY_PROJECT_ENDPOINT.");
string agentName =
    Environment.GetEnvironmentVariable("FOUNDRY_VOICE_AGENT_NAME")
    ?? throw new InvalidOperationException("Set FOUNDRY_VOICE_AGENT_NAME.");

AgentAdministrationClient agentsClient = new(
    new Uri(projectEndpoint), new DefaultAzureCredential());

BinaryData request = ModelReaderWriter.Write(
    new ProjectsAgentVersionCreationOptions(definition));
using BinaryContent content = BinaryContent.Create(request);
ClientResult result = await agentsClient.CreateAgentVersionAsync(
    agentName,
    content);
ProjectsAgentVersion created = ModelReaderWriter.Read<ProjectsAgentVersion>(
    result.GetRawResponse().Content)
    ?? throw new InvalidOperationException("The agent response is empty.");

Console.WriteLine(
    $"Created voice agent '{agentName}', version {created.Version}");
```

Reference: [AgentAdministrationClient](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects.Agents_3.0.0/sdk/ai/Azure.AI.Projects.Agents/src/Generated/AgentAdministrationClient.cs), [Voice agent .NET sample](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects_3.0.0/sdk/ai/Azure.AI.Projects/samples/Sample_VoiceAgent.md).

This example uses the `BinaryContent` overload to preserve function-tool parameter schemas in SDK version 3.0.0. `ModelReaderWriter.Write` uses JSON format by default, which retains those schema properties.

Run the application:

```dotnetcli
dotnet run
```

The application prints the agent name and new version. The agent endpoint is live as soon as the version exists. Connect to it over the voice protocol WebSocket route:

```text
wss://{project-endpoint}/agents/{agent-name}/endpoint/protocols/voice?api-version=v1
```

Authenticate the upgrade with a Microsoft Entra bearer token. To test a version that isn't the active one, pass the version override on the connect request instead of changing the active version.

For a C# client walkthrough, see the [Voice agent .NET sample](https://github.com/Azure/azure-sdk-for-net/blob/Azure.AI.Projects_3.0.0/sdk/ai/Azure.AI.Projects/samples/Sample_VoiceAgent.md). To test a spoken conversation in the playground, see [Quickstart: Create a voice-based prompt agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=portal).

::: zone-end

::: zone pivot="javascript"

## Choose the model

The SDK examples build a single definition. Start with this example, add the configuration snippets you need in the same script, and finish with Save and test the agent. Run the input-audio example before the transcription and output-audio examples, which reuse its configuration objects.

Set `model_type` and `model` together. `model_type` selects how the model is served, and `model` names it:

- `managed`: the service hosts the model. Set `model` to a service-managed model name, such as `gpt-realtime-2.1`, `azure-realtime`, or `microsoft-realtime-flash-1` (preview).
- `self_deployed`: the service uses your own deployment. Set `model` to the Foundry deployment name.

The service derives the architecture, real-time or cascaded, from the model you select. You don't configure it separately. When you select `microsoft-realtime-flash-1` (preview), use an Azure voice type (`azure-standard`, `azure-custom`, `azure-personal`, or `avatar-voice-sync`), and use `azure-speech` or `mai-transcribe` when input transcription is enabled.

```javascript
/** @type {import("@azure/ai-projects").VoiceAgentDefinition} */
const definition = {
    kind: "voice",
    sub_protocol: "realtime",
    model_type: "managed",
    model: "gpt-realtime-2.1",
    instructions: "You are a friendly voice assistant. " +
        "Keep replies short and natural.",
};
```

Reference: [Configure a voice agent JavaScript sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/javascript/voice-agents/configure-voice-agent).

## Write instructions and a greeting

`instructions` is the system message inserted into the model's context. Write it for speech: short sentences, no markdown, and no lists that a caller can't hear. For detailed guidance, see [Optimize voice agent instructions](optimize-voice-agent-instructions.md).

### Configure a session-start greeting

Set `definition.greeting` to make the agent speak when a session starts, before the caller sends a turn. Choose one of two modes:

- `template`: the agent speaks the exact rendered `text`. Use this mode when the opening line must be predictable or preapproved.
- `llm_generated`: the session model authors the opening turn from a `prompt`. Its `tool_choice` defaults to `none`.

Both modes accept Handlebars placeholders that resolve against `structured_inputs`. Declare one `structured_inputs` entry for every placeholder you use. If a placeholder has no matching entry, the session fails to start.

```javascript
definition.greeting = {
    type: "template",
    text: "Welcome to {{company_name}}. I can help with orders and " +
        "returns. What do you need today?",
};
definition.structured_inputs = {
    company_name: {
        description: "The company name spoken in the greeting.",
        schema: { type: "string" },
        default_value: "Contoso",
    },
};
```

Reference: [Manage a voice agent JavaScript sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/javascript/voice-agents/manage-voice-agent).

Templates render once per session, before the live session starts.

To let the session model write the opening line instead, replace the greeting with a scoped prompt:

```javascript
definition.greeting = {
    type: "llm_generated",
    prompt: "Greet the caller warmly in one sentence and ask how you can help.",
    tool_choice: "none",
};
```

Reference: [VoiceAgentLlmGeneratedGreetingConfig](https://learn.microsoft.com/en-us/javascript/api/@azure/ai-projects/voiceagentllmgeneratedgreetingconfig).

Set `definition.greeting` to `undefined` if the agent should wait for the caller instead. After changing the greeting, save and test a new agent version.

The greeting streams through the normal response events; don't send a user message or `response.create` to trigger it. Receive the greeting's response before sending the first user turn, as shown in the [quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=javascript#talk-to-the-agent).

## Configure input audio

`audio.input` controls how the agent listens.

### Set turn detection

Turn detection decides when the caller stops speaking. Server-side turn detection is on by default. Set `turn_detection` to `undefined` to disable it, in which case your client must trigger each response.

| Type | Use it when |
| --- | --- |
| `server_vad` | You want straightforward silence-based detection. This type suits most business scenarios. |
| `semantic_vad` | You want the OpenAI semantic end-of-turn model. |
| `azure_semantic_vad` | You want Azure semantic detection with an explicit `languages` list. |
| `azure_semantic_vad_en` | Your callers speak English only. |
| `azure_semantic_vad_multilingual` | Your callers switch languages within a call. |

The Azure semantic types share these options:

| Option | Effect |
| --- | --- |
| `threshold` | Activation sensitivity, from 0 to 1. Raise it in noisy environments. |
| `prefix_padding_ms` | Audio kept before detected speech. |
| `silence_duration_ms` | Silence required before the turn ends. Increase it when callers pause often. |
| `idle_timeout_ms` | Maximum idle time before the detector ends the turn. |
| `speech_duration_ms` | Minimum speech needed to trigger detection. |
| `remove_filler_words` | Drops filler words from transcription. Defaults to `false`. |
| `create_response` | Creates a response automatically when speech stops. Defaults to `true`. |
| `interrupt_response` | Lets caller speech interrupt the agent. Defaults to `true`. |
| `end_of_utterance_detection` | Adds a semantic end-of-utterance model. Set to `undefined` to disable. |

Set `auto_truncate` to `true` to truncate the input audio buffer automatically when speech stops.

```javascript
/** @type {import("@azure/ai-projects").VoiceAgentAudioInputConfig} */
const inputAudio = {
    format: { type: "audio/pcm", rate: 24000 },
    turn_detection: {
        type: "server_vad",
        threshold: 0.5,
        prefix_padding_ms: 300,
        silence_duration_ms: 500,
    },
};
/** @type {import("@azure/ai-projects").VoiceAgentAudioConfig} */
const audioConfig = { input: inputAudio };
definition.audio = audioConfig;
```

Reference: [Realtime audio JavaScript sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/javascript/voice-agents/realtime-audio).

### Reduce noise and echo

Set `noise_reduction.type` based on the noise and speakers in your scenario:

| `type` | Recommended scenario |
| --- | --- |
| `azure_deep_noise_suppression` | General-purpose background-noise suppression. |
| `azure_deep_noise_suppression_headset` | Background speech causes unwanted turns or interruptions, such as in phone calls or headset conversations. |
| `azure_personal_noise_suppression` | The agent needs to focus on one caller while other people speak nearby. |

Test the selected mode with your channel's audio. Set `noise_reduction` to `undefined` to disable it.

Set `echo_cancellation` when the agent's own output can be picked up by the caller's microphone. `reference_source` defaults to `server`. Use `client` with two interleaved input channels when your client supplies the reference signal.

### Transcribe caller speech

`transcription` runs asynchronous transcription of input audio. Set it to `undefined` to disable transcription.

Set `model` to a transcription model name, such as `azure-speech`, `whisper-1`, `gpt-4o-transcribe`, or `gpt-4o-mini-transcribe`. This value is a model name, not a Foundry deployment name.

Two Foundry extensions help with domain vocabulary:

- `phrase_list`: phrase hints that bias recognition toward domain terms, such as product names.
- `custom_speech`: your custom speech deployments, keyed by locale.

```javascript
inputAudio.transcription = {
    model: "azure-speech",
    phrase_list: ["Contoso Aurora", "SKU 4471"],
};
```

Reference: [VoiceAgentInputTranscription](https://learn.microsoft.com/en-us/javascript/api/@azure/ai-projects/voiceagentinputtranscription).

## Configure output audio

The `audio.output` setting controls how the agent sounds. The `voice_type` setting selects the voice implementation, and it determines which other fields apply:

| `voice_type` | Applicable fields |
| --- | --- |
| `openai` | `voice`, `speed` |
| `azure-standard` | `voice`, `voice_locale`, `speed`, `voice_temperature`, `custom_lexicon_url`, `custom_text_normalization_url`, `prefer_locales`, `style`, `pitch`, `volume` |
| `azure-custom` | The `azure-standard` fields except `style`, plus `custom_voice_endpoint_id` |
| `azure-personal` | The `azure-standard` fields except `style`, plus `personal_voice_model` |
| `avatar-voice-sync` | The `azure-standard` fields except `voice` and `style`, plus `personal_voice_model`. The voice name comes from the avatar. |
| `azure-realtime-native` | `voice`, `speed` |

The `format` and `output_audio_timestamp_types` settings apply to every voice type. Output defaults to 24-kHz PCM. The `speed` setting accepts values from 0.25 through 1.5 and defaults to 1. Set `output_audio_timestamp_types` to `["word"]` when your client needs word-level timing, for example to highlight text as the agent speaks.

```javascript
audioConfig.output = {
    voice: "en-US-AvaNeural",
    voice_type: "azure-standard",
    speed: 1.0,
};
```

Reference: [Configure a voice agent JavaScript sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/javascript/voice-agents/configure-voice-agent).

The `output_modalities` setting defaults to `["audio"]`. Add `text` when your client also renders the transcript. Use `animation` and `avatar` only when you configure an avatar.

## Configure telephone soundscape

`soundscape` adds background ambience and event cues to telephone calls.

| Track | Playback when configured |
| --- | --- |
| `background` | Loops during caller speech, agent speech, silence, and tool execution. |
| `working` | Loops after a delay while a non-call-control tool is pending and no speech or another cue is queued or playing. |
| `opening` | Plays once before the first agent speech. Caller speech can interrupt it. |
| `transfer` | Plays after announcement speech finishes and before a committed call transfer. |
| `closing` | Plays after farewell speech finishes and before a committed session end. |

Supported built-in sounds are `office`, `call_center`, `busy_street`, `people_talking`, `street_and_metro_station`, `ding1`, and `ding2`. Custom audio sources aren't supported.

`gain` ranges from 0 to 1 (default 1) and controls the track's volume independently of agent speech.

`working.delay_ms` is an integer from 0 to 10,000 milliseconds (default 1,000). It delays the working sound, not tool execution.

Enable quiet office ambience and a working loop with a one-second delay:

```javascript
/** @type {import("@azure/ai-projects").VoiceAgentSoundscapeConfig} */
const soundscape = {
    background: {
        source: { type: "built_in", name: "office" },
        gain: 0.1,
    },
    working: {
        source: { type: "built_in", name: "call_center" },
        gain: 0.2,
        delay_ms: 1000,
    },
};
definition.soundscape = soundscape;
```

Reference: [Azure AI Projects client library for JavaScript](https://aka.ms/azsdk/azure-ai-projects-v2/javascript/code).

Omit a track to disable it, or set `definition.soundscape = {}` to disable all tracks. Don't use `null` or empty track objects. Setting `gain` to 0 only mutes a track; its scheduling and cue duration still apply.

Save the complete desired definition as a new agent version, then test it with a new [telephone call](voice-agent-telephony-channels.md). Existing calls keep their configuration; `session.update` can't override soundscape.

Browser WebRTC, direct WebSocket, and playground sessions don't render these sounds. Saved conversation recordings don't include them.

## Configure post-call delivery

Post-call delivery sends session metadata and the transcript to Event Grid or a routine when the session ends. Create the destinations first, as described in [Configure post-call delivery](configure-voice-agent-post-call-delivery.md).

Post-call delivery is in preview. Set `definition.post_call`, and pass `foundryFeatures: "VoiceAgents=V1Preview"` to `agents.createVersion`. For a complete example, see the [JavaScript post-call example](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent-post-call-delivery?pivots=javascript#configure-the-voice-agent).

## Attach tools

The `tools` list defines what the agent can do during a call. The service supports four kinds of tools:

| Kind | Executed by | Notes |
| --- | --- | --- |
| `function` | Your client | The service forwards the call over the live session, and your app returns the result. |
| `mcp` | The service | Points at a remote MCP server. |
| `toolbox` | The service | References a versioned Foundry toolbox by `toolbox_name` and `toolbox_version`. |
| `system` | The service | Built-in conversation and telephony actions configured in the agent definition. `end_conversation` lets the agent end the call. |

Attach server-side tools such as web search, Foundry IQ, and OpenAPI tools through a toolbox rather than declaring them directly. See [Create and manage a toolbox in Foundry](tools/toolbox.md).

For `mcp` and `toolbox` tools, `response_scheduling` decides when the result turns into speech:

| Value | Behavior |
| --- | --- |
| `when_idle` | Responds when the conversation is idle. This value is the default. |
| `interrupt` | Interrupts the active response. |
| `skip_if_busy` | Responds only when no response is active. |
| `silent` | Doesn't create a follow-up response. |

`tool_choice` defaults to `auto`. Set it to `none` to block tool calls, `required` to force at least one, or name a specific function or MCP tool.

```javascript
/** @type {import("@azure/ai-projects").VoiceAgentFunctionTool} */
const getOrderStatus = {
    type: "function",
    name: "get_order_status",
    description: "Look up the status of a customer order.",
    parameters: {
        type: "object",
        properties: {
            order_id: {
                type: "string",
                description: "The order number.",
            },
        },
        required: ["order_id"],
    },
};

definition.tools = [
    getOrderStatus,
    { type: "system", name: "end_conversation" },
];
```

Reference: [Realtime text and tools JavaScript sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/javascript/voice-agents/realtime-text-and-tools).

This example registers the function schema. Your realtime client must implement `get_order_status` and return its result when the agent calls it.

### Attach a toolbox

Add a tool with `type: "toolbox"` to attach an existing toolbox version. Replace `<toolbox-name>` and `<toolbox-version>` with the name and immutable version of a toolbox in your project.

```javascript
definition.tools = [
    {
        type: "toolbox",
        toolbox_name: "<toolbox-name>",
        toolbox_version: "<toolbox-version>",
        response_scheduling: "when_idle",
    },
];
```

Reference: [VoiceAgentToolboxTool interface](https://github.com/Azure/azure-sdk-for-js/blob/main/sdk/ai/ai-projects/src/models/models.ts).

This example replaces the individual tool list with the toolbox. Continue with Save and test the agent, then make a request that uses one of the toolbox's tools.

Important

To reduce latency when you use a toolbox, test your voice agent without tool search first. Exposing the toolbox's tools directly to the model avoids an extra discovery step. Use [tool search](tools/tool-search.md) primarily for larger toolboxes with more than 10–15 tools.

Configure tool search on the toolbox version, not on the voice-agent toolbox reference.

## Cover tool latency with interim responses

Silence during a tool call sounds like a dropped call. By using `interim_response`, the agent can speak while it waits.

Set `triggers` to `latency`, `tool`, or both. The default value for `latency_threshold_ms` is 2,000 milliseconds. Choose one of two modes:

- `static_interim_response`: the service picks from your `texts` list. This mode adds no model latency.
- `llm_interim_response`: a model authors the filler from `instructions`. The default value for `max_completion_tokens` is 50.

```javascript
definition.interim_response = {
    type: "static_interim_response",
    triggers: ["latency", "tool"],
    texts: [
        "Let me check that for you.",
        "One moment while I look that up.",
    ],
    latency_threshold_ms: 1500,
};
```

Reference: [VoiceAgentStaticInterimResponseConfig](https://learn.microsoft.com/en-us/javascript/api/@azure/ai-projects/voiceagentstaticinterimresponseconfig).

In JavaScript, `latency_threshold_ms` takes a numeric value in milliseconds.

## Persist conversations

The default value for `store` is `false`, so nothing is persisted. Set it to `true` to persist the conversation, which includes the transcript, the event timeline, and raw audio. There's no separate audio-logging switch: audio is persisted only as part of `store`.

A client can override `store` for a single session by using the `store` query parameter in the connect request. For information about what you can read back afterward, see [Voice agent tracing, monitoring, and evaluation](../concepts/voice-agent-observability.md).

## Limit response length

Set `max_output_tokens` to a token count to cap each response, or to `inf` for no cap. Capping output is an effective way to keep spoken replies short.

Use `include` to add optional fields to service output, such as `item.input_audio_transcription.logprobs` or `item.input_audio_transcription.phrases`.

## Save and test the agent

After applying your selected configuration snippets, create a version for the agent named in `FOUNDRY_VOICE_AGENT_NAME`. The following code uses your project endpoint and credentials:

```javascript
import { AIProjectClient } from "@azure/ai-projects";
import { DefaultAzureCredential } from "@azure/identity";

const projectEndpoint = process.env.FOUNDRY_PROJECT_ENDPOINT;
const agentName = process.env.FOUNDRY_VOICE_AGENT_NAME;
if (!projectEndpoint || !agentName) {
    throw new Error(
        "Set FOUNDRY_PROJECT_ENDPOINT and FOUNDRY_VOICE_AGENT_NAME.",
    );
}

const project = new AIProjectClient(
    projectEndpoint,
    new DefaultAzureCredential(),
);
const created = await project.agents.createVersion(
    agentName,
    definition,
);
console.log(`Created voice agent '${agentName}', version ${created.version}`);
```

Reference: [Configure a voice agent JavaScript sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/javascript/voice-agents/configure-voice-agent).

The agent endpoint is live as soon as the version exists. Connect to it over the voice protocol WebSocket route:

```text
wss://{project-endpoint}/agents/{agent-name}/endpoint/protocols/voice?api-version=v1
```

Authenticate the upgrade with a Microsoft Entra bearer token. To test a version that isn't the active one, pass the version override on the connect request instead of changing the active version.

For an end-to-end walkthrough, see [Quickstart: Create a voice-based prompt agent](../quickstarts/prompt-voice-agent.md).

::: zone-end

::: zone pivot="azure-cli"

## Configure with azure.yaml and the Azure Developer CLI

Advanced settings are optional for a prompt voice agent. Use them when you need to control the agent's instructions, audio formats, turn detection, transcription, voice, greeting, or tool behavior. Configure these settings in the agent service in `azure.yaml`, and then deploy a new agent version with the Azure Developer CLI (`azd`).

For an existing voice service, edit `azure.yaml` rather than running initialization again to change the voice. The `--voice` initialization option is limited to creating a new prompt voice agent. Other initialization flows reject it.

### Set the model in azure.yaml

Set `modelType` and `model.id` together on the voice agent service. The service accepts both `kind: voice` and the compatibility alias `kind: prompt-voice`.

For a managed model, set `model.id` to a service-managed model name such as `gpt-realtime`, `gpt-realtime-2.1`, `azure-realtime`, or `microsoft-realtime-flash-1` (preview):

```yaml
modelType: managed
model:
  id: gpt-realtime
```

For bring-your-own-model (BYOM), replace these fields with:

```yaml
modelType: self_deployed
model:
  id: <existing-model-deployment-name>
```

Replace `<existing-model-deployment-name>` with the deployment name, which can differ from the model name. BYOM can use a compatible realtime or cascaded text model deployment. Confirm model availability and compatibility for your project.

New prompt voice initialization rejects `--model-deployment`. Configure BYOM through `modelType` and `model.id` in `azure.yaml` instead.

Changing `modelType` and `model.id` doesn't create the BYOM deployment. Create or confirm it in the Foundry resource before running `azd deploy`. For model deployment steps, see [Deploy models](../../how-to/deploy-models-managed.md).

Keep the existing audio and advanced settings compatible with the selected model. For a voice wrapper that delegates conversation logic to a hosted agent, use `conversationEngine` instead of these model fields. See [Deploy a hosted voice agent](deploy-hosted-voice-agent-cli.md).

### Create a BYOM deployment

If you already have a compatible model deployment, use its name in `model.id` and continue to Add the advanced settings. The following path creates a dedicated new project and model deployment. Don't run it against a shared project.

Choose one model path before initializing the agent.

#### Realtime model

Use a realtime deployment for native speech-to-speech:

```powershell
$agentName = "voice-byom-realtime"
$modelName = "gpt-realtime"
$deploymentName = "byom-realtime"
```

Reference: Choose the self-deployed model category.

#### Cascaded text model

Alternatively, use a text-model deployment for speech recognition, text generation, and speech synthesis:

```powershell
$agentName = "voice-byom-cascaded"
$modelName = "gpt-4o-mini"
$deploymentName = "byom-cascaded"
```

Reference: Choose the self-deployed model category.

#### Initialize and deploy the selected model

From an empty directory, initialize the agent with the values for your selected path:

```powershell
azd ai agent init --kind prompt-voice `
    --agent-name $agentName --model $deploymentName
Set-Location $agentName
```

Reference: [Initialize prompt and voice agents](init-agent-project.md#initialize-prompt-and-voice-agents).

Choose **Create a new Foundry project** when prompted. In the generated `azure.yaml`, set the agent service's `modelType` to `self_deployed`. Keep `model.id` set to the selected `$deploymentName`. Preserve the generated `ai-project` service and `uses: [ai-project]`.

Provision the project and read its resource values:

```powershell
azd provision
if ($LASTEXITCODE -ne 0) { throw "Project provisioning failed." }
$resourceGroup = azd env get-value AZURE_RESOURCE_GROUP
$accountName = azd env get-value AZURE_AI_ACCOUNT_NAME
$subscriptionId = azd env get-value AZURE_SUBSCRIPTION_ID
$location = azd env get-value AZURE_LOCATION
az account set --subscription $subscriptionId
az cognitiveservices model list --location $location `
    --subscription $subscriptionId `
    --query "[?model.name=='$modelName'].model" --output json
```

Reference: [azd provision](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference#azd-provision) | [az cognitiveservices model list](https://learn.microsoft.com/en-us/cli/azure/cognitiveservices/model#az-cognitiveservices-model-list).

Choose a returned model version that supports `GlobalStandard`, and confirm available quota in this region. Replace `<available-model-version>` in the following code with that version, not a version from another subscription.

If the model or deployment type isn't available, select a supported region or [deploy a compatible model](../../how-to/deploy-models-managed.md) before continuing.

```powershell
$modelVersion = "<available-model-version>"
az cognitiveservices account deployment create `
    --resource-group $resourceGroup --name $accountName `
    --deployment-name $deploymentName --model-format OpenAI `
    --model-name $modelName --model-version $modelVersion `
    --sku-name GlobalStandard --sku-capacity 1
if ($LASTEXITCODE -ne 0) { throw "Model deployment failed." }
azd deploy $agentName
azd ai agent show $agentName --output json
azd ai agent endpoint show $agentName --output json
```

Reference: [az cognitiveservices account deployment create](https://learn.microsoft.com/en-us/cli/azure/cognitiveservices/account/deployment#az-cognitiveservices-account-deployment-create) | [Manage agents](manage-hosted-agent.md).

Stop if provisioning or model deployment fails. Complete the [spoken-turn check](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=azd#test-the-voice-agent) before adding optional settings.

When you're finished with this dedicated project, delete the agent with `azd ai agent delete $agentName`, then run `azd down`. This command removes the new project's resources, including the BYOM deployment. Don't run `azd down` against shared resources.

### Add the advanced settings

Add the following properties to the prompt voice agent service in `azure.yaml`. Place them at the same indentation level as `kind`, `model`, `modelType`, and `name`. These settings apply to a managed real-time model or a compatible BYOM real-time deployment. Preserve the selected model fields, project service, and `uses` dependencies.

```yaml
instructions: You are {{persona}}, a concise voice assistant.
structuredInputs:
  persona:
    description: Assistant persona
    defaultValue: Ada
    schema:
      type: string
audio:
  input:
    format:
      type: audio/pcm
      rate: 24000
    noiseReduction:
      type: azure_deep_noise_suppression_headset
    turnDetection:
      type: azure_semantic_vad
      threshold: 0.6
      speechDurationMs: 120
      removeFillerWords: true
      createResponse: true
      interruptResponse: true
      languages: [en-US]
      autoTruncate: true
    transcription:
      model: azure-speech
      language: en-US
  output:
    format:
      type: audio/pcm
      rate: 24000
    voice:
      type: azure_standard
      name: en-US-AvaNeural
      locale: en-US
      style: cheerful
    speed: 1
outputModalities: [audio, text]
tools:
  - type: system
    name: end_conversation
greeting:
  type: template
  text: Hello {{persona}}
toolChoice: auto
maxOutputTokens: "inf"
include:
  - item.input_audio_transcription.phrases
```

Important

Prompt voice agents currently don't support `parallelToolCalls`. Don't add this property to the agent definition.

The preceding example configures these behaviors:

| Setting | Behavior |
| --- | --- |
| `instructions` and `structuredInputs` | Define a reusable `persona` input with the default value `Ada`. The instructions and greeting reference it as `{{persona}}`. |
| `audio.input.format` | Accept 24-kHz pulse-code modulation (PCM) audio, which works with browser microphone clients that send this format. |
| `audio.input.noiseReduction` | Use headset-optimized noise suppression to reduce unwanted turns from background speech, such as in phone calls. |
| `audio.input.turnDetection` | Use Azure semantic voice activity detection (VAD), automatically respond when a turn ends, and let user speech interrupt an in-progress response. |
| `audio.input.transcription` | Transcribe `en-US` input with Azure Speech in Foundry Tools. |
| `audio.output` | Return 24-kHz PCM audio with the `en-US-AvaNeural` voice and the `cheerful` style. |
| `outputModalities` | Return both audio and text. |
| `tools` and `toolChoice` | Make the `end_conversation` system tool available and let the service choose when to call it. |
| `greeting` | Start the session with a templated greeting that uses the `persona` input. |
| `maxOutputTokens` | Set the response output token limit to a positive `int32` value, or use the exact string `"inf"`. |
| `include` | Include input-audio transcription phrases in service responses. The `item.input_audio_transcription.phrases` value requires the `azure-speech` or `azure-fast-transcription` transcription model. |

The audio format must match the format that your client sends and receives. Support for advanced settings and combinations can vary by model.

For more information about audio formats and turn detection, see [How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to).

### Add definition fields with an overlay

Use `definitionOverlay` to add service definition fields that aren't exposed as typed CLI properties. Add the reference to the voice agent service at the same indentation level as `modelType`:

```yaml
definitionOverlay:
  $ref: ./voice-overlay.yaml
```

Reference: [Voice service definition overlays](../concepts/azure-yaml-reference.md#definition-overlays).

Create `voice-overlay.yaml` beside `azure.yaml`. This example supplies a static interim response when latency reaches the configured threshold:

```yaml
interim_response:
  type: static_interim_response
  triggers: [latency]
  latency_threshold_ms: 2000
  texts:
    - One moment while I check that.
```

Reference: [Voice service definition overlays](../concepts/azure-yaml-reference.md#definition-overlays).

Overlay fields use service wire names, such as `interim_response`, not CLI camel-case names. The merge only adds missing keys and recursively merges objects. Existing scalar or array values conflict, even if the supplied values match.

New arrays are allowed; null values aren't.

Don't use an overlay to set `kind`, `model_type`, `model`, `conversation_engine`, or `sub_protocol`, including its `subProtocol` alias. These reserved names are case-insensitive; use typed configuration for those fields. Only reference local files you trust; references resolve relative to the file that contains them.

Deploy the agent and run `azd ai agent show <service-name> --output json`. Confirm that `definition.interim_response` contains the configured type, trigger, threshold, and text.

Overlay fields aren't validated against the service's OpenAPI schema, so check the saved definition and test a conversation. A short response might not trigger the latency threshold.

### Attach tools

Use the `tools` list to configure the tools available to your voice agent.

#### Attach a toolbox

Replace the `tools` list in the voice agent service with a toolbox reference. Replace `<toolbox-name>` and `<toolbox-version>` with the name and immutable version of a toolbox in your project.

```yaml
tools:
  - type: toolbox
    toolbox_name: <toolbox-name>
    toolbox_version: "<toolbox-version>"
    response_scheduling: when_idle
```

Reference: [Voice agent service schema](https://github.com/Azure/azure-dev/blob/main/cli/azd/extensions/azure.ai.agents/schemas/azure.ai.agent.json).

Use `tools` with `type: toolbox`; the top-level `toolbox` property isn't supported for voice agents. Keep the field names inside the tool entry in snake case, as shown.

This example replaces the individual tool list with the toolbox and schedules responses when the conversation is idle. Continue with Deploy the updated agent, then test a request that uses one of the toolbox's tools.

Important

To reduce latency when you use a toolbox, test your voice agent without tool search first. Exposing the toolbox's tools directly to the model avoids an extra discovery step. Use [tool search](tools/tool-search.md) primarily for larger toolboxes with more than 10–15 tools.

Configure tool search on the toolbox version, not on the voice-agent toolbox reference.

### Add a telephony binding

A voice service can declare inbound phone bindings in `azure.yaml`. Follow [Connect a number with Azure Developer CLI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/voice-agent-telephony-channels?pivots=azd#connect-a-number-with-azure-developer-cli) for Teams Phone extensibility and Twilio examples, required extension versions, provider setup, deployment, and testing.

To declare an optional transfer destination when you create a binding, add `transferTargets` to the binding entry. This example uses a Twilio binding with an approved support number:

```yaml
telephony:
  bindings:
    - provider: twilio
      identifier: "+14255550123"
      connection: telephony-twilio
      transferTargets:
        - name: support
          description: Transfer to the approved support number.
          destination:
            kind: pstn
            value: "+14255550124"
```

Reference: [Telephony configuration](../concepts/azure-yaml-reference.md#telephony-bindings).

Replace both example numbers with your inbound number and an approved destination in E.164 format. Replace `telephony-twilio` with your existing Foundry project connection name.

The targets apply to the whole agent. Deployment can populate an empty remote list only when it creates a binding, and it doesn't overwrite a different, nonempty list. For more information, see the [telephony configuration reference](../concepts/azure-yaml-reference.md#telephony-bindings).

### Deploy the updated agent

Deploy the agent service after you save `azure.yaml`. Replace the placeholder with the local service key, such as `voice-guide-managed` from the quickstart or the `$agentName` used in the BYOM example:

```powershell
$serviceName = "<service-name-from-azure.yaml>"
azd deploy $serviceName
azd ai agent show $serviceName --output json
azd ai agent endpoint show $serviceName --output json
```

Reference: [Manage agents](manage-hosted-agent.md) | [Manage agent endpoints](update-agent-endpoint-cli.md).

Before deployment, `azd` validates the agent definition locally. The service then performs final validation of the advanced setting values and combinations. If either validation fails, the command returns a validation error. Update the affected setting, and deploy again.

### Test the advanced settings

Use the Foundry playground to test the voice, greeting, interruption, and transcription behavior.

1. Open the [Foundry portal](https://ai.azure.com) and sign in.
2. Select the Foundry project that contains your agent.
3. In the left navigation, select **Build** &gt; **Agents**.
4. Select the voice agent that you configured, and then select **Open in playground**.
5. Start a voice session, and confirm that the default structured input produces the greeting "Hello Ada" in the configured voice.
6. Speak, then pause. Confirm that turn detection starts a response automatically.
7. Speak while the agent responds, and confirm that the agent stops speaking and listens to the new input.
8. Review the transcript, and confirm that the session includes both text and audio responses.

### Remove a telephony binding

To disconnect a number by using Python or REST, see [Disconnect a number](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/voice-agent-telephony-channels?pivots=azd#disconnect-a-number). The following PowerShell alternative uses the same `/agents/{agentName}/telephony/bindings` route with `api-version=v1` and a service-generated binding ID.

Sign in to the project's tenant with `az login`. Replace the endpoint, remote agent name, phone number, and connection in the following example. The helper reads every page before selecting the intended binding:

```powershell
$projectEndpoint = "<project-endpoint>"
$agentName = "<agent-name>"
$phoneNumber = "+14255550123"
$connectionName = "telephony-twilio"
$bindingsUri = $projectEndpoint.TrimEnd("/") + "/agents/" +
    [uri]::EscapeDataString($agentName) + "/telephony/bindings"
$listUri = $bindingsUri + "?api-version=v1&provider=twilio&limit=100"

$token = az account get-access-token `
    --scope https://ai.azure.com/.default --query accessToken -o tsv
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($token)) {
    throw "No access token returned. Sign in to Azure CLI and try again."
}
$headers = @{ Authorization = "Bearer $token" }

function Get-VoiceBindings {
    param([string]$Uri, [hashtable]$Headers)

    $nextUri = $Uri
    $seen = [System.Collections.Generic.HashSet[string]]::new()
    do {
        $page = Invoke-RestMethod -Uri $nextUri -Headers $Headers `
            -ErrorAction Stop
        if ($null -eq $page.data -or $page.has_more -isnot [bool]) {
            throw "Invalid binding list. Stop without deleting anything."
        }
        $page.data
        if (-not $page.has_more) { break }
        $cursor = [string]$page.last_id
        if ([string]::IsNullOrWhiteSpace($cursor) -or
            -not $seen.Add($cursor)) {
            throw "Invalid pagination cursor. Stop without deleting anything."
        }
        $nextUri = $Uri + "&after=" + [uri]::EscapeDataString($cursor)
    } while ($true)
}

$bindings = @(Get-VoiceBindings -Uri $listUri -Headers $headers)
$ownedBindings = @($bindings | Where-Object {
    $_.provider -eq "twilio" -and $_.phone_number -eq $phoneNumber
})
if ($ownedBindings.Count -ne 1 -or
    $ownedBindings[0].connection_name -ne $connectionName) {
    throw "Expected one binding with the intended number and connection."
}
$opaqueId = [string]$ownedBindings[0].id
if ([string]::IsNullOrWhiteSpace($opaqueId)) {
    throw "The binding has no service-generated ID. Stop without deleting it."
}
$bindingId = [uri]::EscapeDataString($opaqueId)
$itemUri = $bindingsUri + "/" + $bindingId + "?api-version=v1"
$response = Invoke-WebRequest -Method Get -Uri $itemUri -Headers $headers `
    -ErrorAction Stop
$binding = $response.Content | ConvertFrom-Json -ErrorAction Stop
if ($binding.provider -ne "twilio" -or
    $binding.phone_number -ne $phoneNumber -or
    $binding.connection_name -ne $connectionName) {
    throw "The binding changed. Stop and review it before deletion."
}
$binding
```

Reference: [Understand telephony bindings](voice-agent-telephony-channels.md#understand-telephony-bindings).

Review the returned binding. After confirming that it belongs to your test, continue in the same PowerShell session. Preserve the current ETag, including its quotes, and require a successful deletion:

```powershell
$etag = [string]($response.Headers["ETag"] | Select-Object -First 1)
if ([string]::IsNullOrWhiteSpace($etag)) {
    $etag = [string]$binding.etag
}
if ($etag -notmatch '^"[^"]+"$') {
    throw "No quoted ETag returned. Stop without deleting the binding."
}
$deleteHeaders = $headers.Clone()
$deleteHeaders["If-Match"] = $etag
$deleted = Invoke-WebRequest -Method Delete -Uri $itemUri `
    -Headers $deleteHeaders -ErrorAction Stop
if ([int]$deleted.StatusCode -ne 204) {
    throw "Binding deletion didn't return 204. Check its current state."
}
$remaining = @(Get-VoiceBindings -Uri $listUri -Headers $headers)
if ($remaining | Where-Object { $_.phone_number -eq $phoneNumber }) {
    throw "A binding for this number still exists. Review it before cleanup."
}
```

Reference: [Disconnect a number](voice-agent-telephony-channels.md#disconnect-a-number).

If deletion returns `412 Precondition Failed`, read and review the binding again before retrying with its current ETag. Don't use `If-Match: *` to bypass the check.

Remove the declaration from `azure.yaml` before your next deployment so that it doesn't recreate the binding. Removing the declaration alone doesn't delete the remote binding. Restore the original Twilio Voice URL and status callback, then delete the test agent if you no longer need it.

Preserve the purchased number, provider connection, shared models, and project. Don't run `azd down` for a shared telephony project.

::: zone-end

::: zone pivot="foundry-portal"

## Configure in the agent playground

After you create a voice-based agent, Foundry opens the agent playground. Use this page to configure how the agent reasons, listens, speaks, calls tools, and appears in a visual session.

### Get familiar with the agent playground

The agent page includes these tabs:

- **Playground**: Configure and test the agent.
- **Details**: Review agent details and saved version information.
- **Traces**: Inspect recorded agent conversations and operations.
- **Monitor**: Review usage, latency, duration, and conversation metrics.
- **Evaluation**: Evaluate saved voice conversations.
- **Channels**: Publish or connect the agent to a supported experience.

The playground contains a configuration panel on the left and a test surface on the right.

| Playground control | What it does |
| --- | --- |
| Version selector | Opens a saved version of the agent. |
| **Save** | Saves the current configuration as the latest agent version. |
| **Publish** | Opens the publishing flow for a saved agent. |
| **Instructions** | Defines the agent's role, goals, speaking behavior, limits, and escalation rules. |
| **Optimize** | Helps refine the instructions for the intended scenario. |
| **AI model** | Selects the model that reasons over the conversation and creates responses. |
| **Voice** | Selects and previews the voice that users hear. |
| **Advanced settings** | Configures transcription, incoming audio, turn detection, and conversational behavior. |
| **Tools** | Adds one or more individual MCP tools or attaches one toolbox. |
| **Avatar** | Adds a visual speaker to supported browser experiences. |
| **Chat** | Starts an interactive test conversation in the browser. |
| **YAML** | Displays the agent configuration in YAML. |
| **Call agent** | Provides code and endpoint guidance for calling the saved agent. |
| **Metrics** | Opens live measurements for the current test session. |
| Microphone menu | Selects the browser audio-input device. |
| Avatar video control | Shows or hides the visual avatar during a supported session. |
| **Start** | Starts the voice session with the latest saved settings. |

Important

Voice sessions use the latest saved agent settings. Select **Save** before selecting **Start**. Configuration controls are disabled while a session is active, so stop the session before making another change.

### Review and optimize the instructions

If you select **Optimize instructions for your use case** during agent creation, the portal generates use-case instructions as the starting preset in the playground.

Review the preset before testing. Instructions for a spoken experience should tell the agent to:

- Use short sentences and ask one question at a time.
- Confirm important names, numbers, dates, and actions.
- Avoid reading long URLs, tables, or code aloud.
- Explain when it's checking information or performing an action.
- Ask for clarification instead of guessing when speech is unclear.
- Explain escalation, transfer, and failure behavior in plain language.

Select **Optimize** to refine the instructions further. Optimization gives you a starting point; it doesn't replace testing with realistic users and audio.

### Choose an AI model

Open **AI model**. Foundry groups the available models into **Native speech-to-speech models** and **Native text models**.

#### Native speech-to-speech models

These models process speech input directly and are designed for responsive, natural spoken interaction.

Current portal options include:

| Model | Approximate latency | Tier |
| --- | --- | --- |
| `gpt-realtime-2.1` | 800 ms | Pro |
| `azure-realtime` | 500 ms | Pro |
| `gpt-realtime-1.5` | 700 ms | Pro |
| `gpt-realtime-2.1-mini` | 1,100 ms | Standard |
| `gpt-realtime-mini` | 400 ms | Standard |
| `microsoft-realtime-flash-1` (preview) | 1,100 ms | Lite |

#### Native text models

These models use a composed speech pipeline:

1. A transcription model converts your speech to text.
2. The selected text model reviews the transcript and generates text.
3. Speech synthesis converts the response to the selected voice.

This separation provides more direct control over transcription and synthesized voice settings.

Current portal options include:

| Model | Approximate latency | Tier |
| --- | --- | --- |
| `gpt-5.4` | 1,500 ms | Pro |
| `gpt-5.3-chat` | Not shown | Pro |
| `gpt-5-mini` | 1,400 ms | Standard |
| `gpt-5-nano` | Not shown | Lite |

Note

Model availability and metadata are loaded for your Foundry resource and can change by region and release stage. The portal is the source of truth.

#### Understand the model indicators

Each model row can display:

- **Preview**, when the model is offered as a preview capability.
- An approximate model latency, such as `~500 ms` or `~1.5 s`.
- A **Pro**, **Standard**, or **Lite** tier.

Latency in the menu is a comparison aid, not a guaranteed end-to-end response time. Transcription, speech synthesis, tool calls, network conditions, and avatar rendering can add time.

#### Understand what changes with the model

Changing the model can change:

- Which voices are compatible.
- Whether a separate **User transcript model** appears.
- Which advanced speech and conversation settings are available.
- Whether interim responses are available.
- Whether the model supports tools.

If the selected voice isn't compatible with the new model, Foundry selects a compatible default. Review **Voice** and **Advanced settings** after every model change.

### Choose and tune the voice

In **Voice**, preview and select the voice that users hear. Depending on the model and resource, **Browse all voices** can include:

- **Realtime native** voices.
- **Azure standard** voices.
- Eligible **Azure custom** voices.

Use the language and capability filters to narrow the list. Choose a voice that's clear over the intended channel and correctly pronounces important names and terms.

Select the advanced options icon next to **Voice** to configure supported output controls.

| Setting | What it changes | Guidance |
| --- | --- | --- |
| **Voice temperature** | Controls output variation for supported Neural HD voices from 0 through 1. | Use lower values for predictable transactional speech and higher values for more variation. |
| **Playback speed** | Controls speaking rate from 0.5 through 1.5. | Test comprehension with realistic users and telephone-quality audio. |
| **Custom lexicon** | Uses a lexicon URL to define pronunciation. | Add brand names, medical terms, abbreviations, and other commonly mispronounced words. |

Changing the voice resets advanced voice options to defaults supported by the new voice. Voice temperature appears only for supported Neural HD voices.

For lexicon authoring guidance, see [Improve synthesis with the Speech Synthesis Markup Language](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup).

### Configure every advanced setting

Select **Advanced settings**. The drawer organizes the controls into **Input**, **Automatic turn detection**, and, when supported, **Conversational behavior**.

Select **Select** in the drawer to apply the settings to the agent draft. Then select the main **Save** action to persist the agent version. **Reset** restores the drawer defaults.

#### Input settings

##### User transcript model

For supported native speech-to-speech models, this setting selects the model that creates the readable transcript of what the user says. Options depend on the selected real-time model and can include:

- **Azure Speech**
- **Whisper**
- **GPT-4o Transcribe**
- **GPT-4o Mini Transcribe**
- **GPT-4o Transcribe Diarize**

The transcript model creates the conversation transcript. It doesn't replace the speech-to-speech model's direct audio processing.

##### Language

Select **Auto-detect** when you don't know the spoken language before the session. Otherwise, select up to 10 expected languages. A short, accurate list reduces the set of languages the recognizer must distinguish.

Test accents and code-switching that are common for your users.

##### Phrase list

Turn on **Phrase list**, and enter values separated by commas or semicolons. Use it to improve recognition of:

- Product and organization names.
- People and locations.
- Industry terminology.
- Alphanumeric identifiers.

Phrase lists aren't supported by every real-time model combination. The portal hides or ignores controls that the selected model doesn't support.

##### Audio enhancement

**Audio enhancement** is on by default. It reduces background noise and improves incoming-audio clarity. When enabled, you can independently configure:

- **Noise suppression**, on by default, to reduce background noise.
- **Echo cancellation**, on by default, to reduce speaker feedback.

Keep both enabled for typical browser speakerphone use. Test carefully with contact-center equipment or devices that already apply their own audio processing.

#### Automatic turn detection

Turn detection decides when the user finishes speaking. Tune it to avoid interrupting users or leaving unexplained silence.

##### Azure semantic

**Azure semantic** is the default. It uses semantic understanding of spoken content to detect the start and end of speech.

| Setting | Default | What it does |
| --- | --- | --- |
| **Type** | Multilingual | Selects **Multilingual** or **English** semantic detection. |
| **Remove user filler words** | On | Removes filler words such as "um" and "uh" from the transcript. |
| **End of utterance (EOU)** | Off, when available | Uses a model to determine whether the user completed a thought instead of relying only on silence. |

Use Azure semantic for conversational scenarios in which users pause while thinking or speak in complete phrases.

##### Basic

**Basic** detects speech from audio volume and exposes direct tuning controls.

| Setting | Default | Range | What it does |
| --- | --- | --- | --- |
| **Threshold** | 0.8 | 0 through 1 | Higher values require louder audio to trigger speech detection. |
| **Prefix padding** | 0.8 seconds | 0 through 1 second | Preserves audio immediately before detection so the beginning of a word isn't lost. |
| **Speech duration** | 0.8 seconds | 0 through 1 second | Sets the minimum speech duration treated as a user turn. |
| **Silence duration** | 0.8 seconds | 0 through 1 second | Sets how much silence ends the user's turn. |
| **End of utterance (EOU)** | Off, when available | On or off | Adds model-based end-of-thought detection. |

Lower **Threshold** for quiet speakers. Increase **Silence duration** if the agent interrupts users who pause. Decrease it if the agent waits too long.

#### Conversational behavior

Conversational behavior appears only for supported model and voice combinations. It isn't shown for realtime-native output voices.

##### Interim response

Turn on **Interim response** to play a brief spoken acknowledgment when a response takes longer to prepare. Choose:

- **LLM-generated messages** for a context-aware acknowledgment.
- **Static messages** for up to three controlled phrases. You must provide at least one phrase.

**Response threshold** specifies how long Foundry waits before playing the interim response. The default is 500 milliseconds; valid values are 10 through 10,000 milliseconds.

Use static messages when you need to control the wording. Don't use wording that implies a tool action succeeded before the tool result is available.

### Add an MCP tool or a toolbox

The **Tools** section provides **Add a MCP tool** and **Add a toolbox**. For a voice-based agent, a toolbox is the preferred way to provide tools because it supports reuse, versioning, centralized governance, and tool search. **Add a MCP tool** is the only way to attach a standalone tool directly to the agent. Use it when a required remote MCP server isn't managed through a toolbox.

#### Add a MCP tool

Select **Add a MCP tool** to connect the agent directly to a remote Model Context Protocol (MCP) server. Enter a unique **Name**, the **Remote MCP Server endpoint**, an **Authentication** method, and the required credential key-value pairs. Then select **Connect**.

Use least-privilege credentials and review approval requirements for write or irreversible actions. During a conversation, the agent waits for the MCP result before responding, so tool latency becomes conversation latency.

To use an MCP server that's reachable only from your virtual network, see [Configure tools behind a virtual network](tools/toolbox-network-isolation.md#configure-tools-behind-a-virtual-network).

#### Add a toolbox

A toolbox is a reusable, versioned collection of tools and policies presented through one MCP-compatible interface. Open **Add a toolbox** to select an existing project toolbox, or select **Create a toolbox**.

Important

To reduce latency when you use a toolbox, test your voice agent without tool search first. Exposing the toolbox's tools directly to the model avoids an extra discovery step. Use [tool search](tools/tool-search.md) primarily for larger toolboxes with more than 10–15 tools.

Configure tool search on the toolbox version, not on the voice-agent toolbox reference.

Use a toolbox when:

- Multiple agents should share the same governed capabilities.
- A central owner manages authentication, policies, and tool definitions.
- The collection contains many tools and tool search can reduce unnecessary tool definitions in model input.
- Changes need controlled, auditable versions.

Important

A voice-based agent can have individual tools or one toolbox, but not both. Attaching a toolbox replaces the agent's individual tools list.

##### Attach an existing toolbox

1. In **Tools**, select **Add a toolbox**.
2. Select a toolbox from the project list.
3. Confirm that the toolbox name and endpoint appear in the **Tools** section.
4. Select the main **Save** action before starting a voice session.

Selecting another toolbox replaces the currently attached toolbox. Use the toolbox row's actions menu to manage the attachment when those actions are available.

##### Create a toolbox and add an information source

The following example adds a Foundry IQ index so the agent can retrieve information from indexed customer content.

1. Select **Add a toolbox** &gt; **Create a toolbox**.
2. Under **Basic info**, enter a unique **Name** and a description that tells project members what information or operations the toolbox provides.
3. Under **Included**, select **Add** &gt; **Add tool**.
4. Find and select **Foundry IQ**.
5. In **Description**, explain what the selected index contains and when the agent should search it. For example: "Search the approved product support articles for setup requirements and troubleshooting steps."
6. Select an existing **Foundry IQ connection**. If none is available, select **Connect to new resource** and create the project connection.
7. Select one search index from the list. The list shows each index name and its available fields. If necessary, select **Create a new index** first.
8. Select **Add**.
9. Choose whether to turn on **Tool search**. This option lets the agent discover relevant tools during execution instead of including every tool definition in the model input.
10. Review any toolbox guardrail policy, and then select **Publish**.

You need at least one tool or skill before you can publish the toolbox. The toolbox creation flow uses project permissions; a user without permission to create or update toolboxes must ask an administrator for the **Foundry User** role.

After you publish the toolbox from the playground, Foundry attaches the newly created toolbox to the agent. Confirm that it appears in **Tools**, and then select the main **Save** action to save the agent configuration.

Note

To read a Foundry IQ index, the Foundry project managed identity needs the **Search Index Data Reader** role on the Foundry IQ resource. Creating an index also requires **Search Service Contributor**.

##### Help the agent use the information correctly

The tool description helps the model decide whether the tool is relevant. The agent instructions should define the broader response behavior. For example, tell the agent to:

- Search the toolbox before answering questions covered by the indexed source.
- Base the answer on the returned information instead of guessing.
- Say that the information wasn't found when the search returns no relevant result.
- Ask a clarifying question when the request is too broad for a reliable search.
- Never describe a lookup or action as successful before the tool returns.

Foundry IQ starts with **Simple** query type and returns up to five results by default. When supported by the index, use the tool's settings to select another search type or change the number of returned results from 1 through 50. More results can improve recall but add content, processing, and latency to the spoken turn.

##### Test retrieval in the playground

1. Select **Save**, and then start a new voice session.
2. Ask a question whose answer is present in the selected index.
3. Confirm that the agent invokes the toolbox and answers from the returned information.
4. Ask a question that isn't covered by the index. Confirm that the agent doesn't invent an answer.
5. Open the conversation in **Traces** and verify the tool-call span, tool arguments, returned result, status, and duration.

Also test unclear requests, denied access, empty results, timeouts, and tool failures. Tool execution adds conversation latency, so consider an interim response for lookups that commonly take longer.

Toolbox versions are immutable. Adding, editing, or removing a tool publishes a new version. Verify which version the agent uses after a toolbox update.

For more information, see [Model Context Protocol (MCP) tools](tools/model-context-protocol.md).

### Configure an avatar

Turn on **Enable avatar** to add a visual speaker to supported browser experiences.

To select an avatar:

1. Turn on **Enable avatar**.
2. Select a suggested full-length or portrait avatar, such as **Lisa**, or select **Browse all avatars**.
3. In the browser, filter by **Portrait** or **Full-length**.
4. Select the avatar, and then select **Select**.
5. Select the main **Save** action.
6. Start a new voice session.

The selected avatar appears in the visual session and speaks with the agent's configured voice. Availability can depend on region, and photo avatars might not be available in every region.

Important

If the playground displays **Save the agent before starting**, save the agent before you select **Start**. A running session doesn't receive an unsaved avatar, voice, model, or advanced-setting change.

Selecting an avatar can incur separate charges. Review [Speech pricing](https://azure.microsoft.com/pricing/details/cognitive-services/speech-services/) before enabling it.

Avatars apply to supported visual browser or WebRTC experiences. Telephone callers receive audio only, even when an avatar is configured.

For current availability and requirements, see [Use real-time text-to-speech avatar](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/real-time-synthesis-avatar).

### Add knowledge

Use **Knowledge bases** for project-managed information that grounds the agent's answers. Knowledge differs from a tool:

- Knowledge supplies content for answering questions.
- Tools retrieve live information or perform actions.

Tell the agent when to use grounded knowledge, when to call a tool, and what to do when neither source can answer safely.

### Start and test a session

In **Chat**:

1. Select **Save**.
2. Select the microphone from the audio-device menu.
3. Turn avatar video on or off, if an avatar is configured.
4. Optionally open **Metrics**.
5. Select **Start** and allow browser microphone access.

Test the greeting, accents, interruptions, long pauses, background noise, tool success and failure, important pronunciations, and the experience with and without an avatar.

Stop the session before changing the configuration. Save the new version and start another session to test it.

::: zone-end