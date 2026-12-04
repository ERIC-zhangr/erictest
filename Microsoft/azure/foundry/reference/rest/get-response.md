# Retrieve a model response | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/get-response

microsoft-foundry.rest.security.o-auth2-auth 

Responses

# Retrieve a model response

GET/openai/v1/responses/{response\_id}

Retrieves a model response with the given ID.

## Path parameters

response\_idstringrequired

The response id path parameter.

## Query parameters

include[]OpenAI.IncludeEnum[]

The includables query parameter.

streamboolean

The stream query parameter.

starting\_afterinteger

The sequence number of the event after which to start streaming.

## Header parameters

x-ms-user-identitystring

Opaque per-user identity string used to scope endpoint-scoped data to a specific end user. The caller must have the `agents/endpoints/UserIdentityImpersonation/action` RBAC permission.

## Responses

The request has succeeded.

### Headers

x-agent-session-idstring

Session ID for this request. Only present for hosted agent responses. Returns the provided session ID or an auto-generated one if not provided in the request.

### Body

Content-Type: application/json

metadataOpenAI.Metadata | null

Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

[key: string]string

top\_logprobsinteger | null

temperaturenumber | null

top\_pnumber | null

userstring | null

This field is being replaced by `safety_identifier` and `prompt_cache_key`. Use `prompt_cache_key` instead to maintain caching optimizations. A stable identifier for your end-users. Used to boost cache hit rates by better bucketing similar requests and to help OpenAI detect and prevent abuse. [Learn more](https://developers.openai.com/api/docs/guides/safety-best-practices#implement-safety-identifiers).

safety\_identifierstring | null

prompt\_cache\_keystring | null

prompt\_cache\_retentionenum

in\_memory24h

previous\_response\_idstring | null

modelstring

The model deployment to use for the creation of this response.

backgroundboolean | null

max\_tool\_callsinteger | null

textOpenAI.ResponseTextParam

Configuration options for a text response from the model. Can be plain text or structured JSON data. Learn more: - [Text inputs and outputs](https://developers.openai.com/api/docs/guides/text) - [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)

formatjson\_schema | text | json\_object

An object specifying the format that the model must output. Configuring `{ "type": "json_schema" }` enables Structured Outputs, which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs). The default format is `{ "type": "text" }` with no additional options. *Not recommended for gpt-4o and newer models:*\* Setting to `{ "type": "json_object" }` enables the older JSON mode, which ensures the message the model generates is valid JSON. Using `json_schema` is preferred for models that support it.

 One of the following: 

json\_schemaOpenAI.TextResponseFormatJsonSchema

JSON Schema response format. Used to generate structured JSON responses. Learn more about [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs).

typeenumrequired

The type of response format being defined. Always `json_schema`.

json\_schema

descriptionstring

A description of what the response format is for, used by the model to determine how to respond in the format.

namestringrequired

The name of the response format. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64.

schemaOpenAI.ResponseFormatJsonSchemaSchemarequired

The schema for the response format, described as a JSON Schema object. Learn how to build JSON schemas [here](https://json-schema.org/).

strictboolean | null

textOpenAI.TextResponseFormatConfigurationResponseFormatText

Default response format. Used to generate text responses.

typeenumrequired

The type of response format being defined. Always `text`.

text

json\_objectOpenAI.TextResponseFormatConfigurationResponseFormatJsonObject

JSON object response format. An older method of generating JSON responses. Using `json_schema` is recommended for models that support it. Note that the model will not generate JSON without a system or user message instructing it to do so.

typeenumrequired

The type of response format being defined. Always `json_object`.

json\_object

verbosityenum

Constrains the verbosity of the model's response. Lower values will result in more concise responses, while higher values will result in more verbose responses. Currently supported values are `low`, `medium`, and `high`. The default is `medium`.

lowmediumhigh

toolsOpenAI.Tool[]

An array of tools the model may call while generating a response. You can specify which tool to use by setting the `tool_choice` parameter. We support the following categories of tools: - **Built-in tools**: Tools that are provided by OpenAI that extend the model's capabilities, like [web search](https://developers.openai.com/api/docs/guides/tools-web-search) or [file search](https://developers.openai.com/api/docs/guides/tools-file-search). Learn more about [built-in tools](https://developers.openai.com/api/docs/guides/tools). - **MCP Tools**: Integrations with third-party systems via custom MCP servers or predefined connectors such as Google Drive and SharePoint. Learn more about [MCP Tools](https://developers.openai.com/api/docs/guides/tools-connectors-mcp). - **Function calls (custom tools)**: Functions that are defined by you, enabling the model to call your own code with strongly typed arguments and outputs. Learn more about [function calling](https://developers.openai.com/api/docs/guides/function-calling). You can also use custom tools to call your own code.

tool\_choiceenum | OpenAI.ToolChoiceParam

 One of the following: 

enum

Controls which (if any) tool is called by the model. `none` means the model will not call any tool and instead generates a message. `auto` means the model can pick between generating a message or calling one or more tools. `required` means the model must call one or more tools.

noneautorequired

 One of the following: 

functionOpenAI.ToolChoiceFunction

Use this option to force the model to call a specific function.

typeenumrequired

For function calling, the type is always `function`.

function

namestringrequired

The name of the function to call.

mcpOpenAI.ToolChoiceMCP

Use this option to force the model to call a specific tool on a remote MCP server.

typeenumrequired

For MCP tools, the type is always `mcp`.

mcp

server\_labelstringrequired

The label of the MCP server to use.

namestring | null

allowed\_toolsOpenAI.ToolChoiceAllowed

Constrains the tools available to the model to a pre-defined set.

typeenumrequired

Allowed tool configuration type. Always `allowed_tools`.

allowed\_tools

modeenumrequired

Constrains the tools available to the model to a pre-defined set. `auto` allows the model to pick from among the allowed tools and generate a message. `required` requires the model to call one or more of the allowed tools.

autorequired

toolsobject[]required

A list of tool definitions that the model should be allowed to call. For the Responses API, the list of tool definitions might look like: `json [ { "type": "function", "name": "get_weather" }, { "type": "mcp", "server_label": "deepwiki" }, { "type": "image_generation" } ] `

customOpenAI.ToolChoiceCustom

Use this option to force the model to call a specific custom tool.

typeenumrequired

For custom tool calling, the type is always `custom`.

custom

namestringrequired

The name of the custom tool to call.

programmatic\_tool\_callingOpenAI.SpecificProgrammaticToolCallingParam

typeenumrequired

The tool to call. Always `programmatic_tool_calling`.

programmatic\_tool\_calling

apply\_patchOpenAI.SpecificApplyPatchParam

Forces the model to call the apply\_patch tool when executing a tool call.

typeenumrequired

The tool to call. Always `apply_patch`.

apply\_patch

shellOpenAI.SpecificFunctionShellParam

Forces the model to call the shell tool when a tool call is required.

typeenumrequired

The tool to call. Always `shell`.

shell

file\_searchOpenAI.ToolChoiceFileSearch

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

file\_search

web\_search\_previewOpenAI.ToolChoiceWebSearchPreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview

computer\_use\_previewOpenAI.ToolChoiceComputerUsePreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use\_preview

web\_search\_preview\_2025\_03\_11OpenAI.ToolChoiceWebSearchPreview20250311

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview\_2025\_03\_11

image\_generationOpenAI.ToolChoiceImageGeneration

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

image\_generation

code\_interpreterOpenAI.ToolChoiceCodeInterpreter

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

code\_interpreter

computerOpenAI.ToolChoiceComputer

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer

computer\_useOpenAI.ToolChoiceComputerUse

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use

promptOpenAI.Prompt

Reference to a prompt template and its variables. [Learn more](https://developers.openai.com/api/docs/guides/text?api-mode=responses#version-prompts-in-code).

idstringrequired

The unique identifier of the prompt template to use.

versionstring | null

variablesOpenAI.ResponsePromptVariables | null

Optional map of values to substitute in for variables in your prompt. The substitution values can either be strings, or other Response input types like images or files.

[key: string]string | OpenAI.InputTextContent | OpenAI.InputImageContent | OpenAI.InputFileContent

 Any of the following: 

string

typeenumrequired

The type of the input item. Always `input_text`.

input\_text

textstringrequired

The text input to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_image`.

input\_image

image\_urlstring | null

file\_idstring | null

detailenumrequired

lowhighautooriginal

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_file`.

input\_file

file\_idstring | null

filenamestring

The name of the file to be sent to the model.

file\_datastring

The content of the file to be sent to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

file\_urlstring

The URL of the file to be sent to the model.

detailenum

autolowhigh

imageOpenAI.ResolvedImageOptions

context\_compressionenumrequired

enableddisabled

service\_tierenum

Specifies the processing type used for serving the request. - If set to 'auto', then the request will be processed with the service tier configured in the Project settings. Unless otherwise configured, the Project will use 'default'. - If set to 'default', then the request will be processed with the standard pricing and performance for the selected model. - If set to '[flex](https://developers.openai.com/api/docs/guides/flex-processing)', then the request will be processed with the Flex Processing service tier. - To opt-in to [Fast mode](https://developers.openai.com/api/docs/guides/fast-mode) at the request level, include the `service_tier=fast` or `service_tier=priority` parameter for Responses or Chat Completions. The response will show `service_tier=priority` regardless of if you specify `service_tier=fast` or `priority` in your request. - If set to 'ultrafast', then the request will be processed with the access-controlled Ultrafast Processing service tier. This tier is currently available for `gpt-5.6-sol`; a response served through it will show `service_tier=ultrafast`. - When not set, the default behavior is 'auto'. When the `service_tier` parameter is set, the response body will include the `service_tier` value based on the processing mode actually used to serve the request. This response value may be different from the value set in the parameter.

autodefaultflexscalepriorityfastultrafast

truncationenum

autodisabled

idstringrequired

Unique identifier for this Response.

objectenumrequired

The object type of this resource - always set to `response`.

response

statusenum

The status of the response generation. One of `completed`, `failed`, `in_progress`, `cancelled`, `queued`, or `incomplete`.

completedfailedin\_progresscancelledqueuedincomplete

access\_programsOpenAI.AccessProgramsBody | nullrequired

cyberenumrequired

standarddaybreak\_bluedaybreak\_red

created\_atintegerrequired

Unix timestamp (in seconds) of when this Response was created.

completed\_atinteger | null

errorOpenAI.ResponseError | nullrequired

An error object returned when the model fails to generate a Response.

typestring | null

The original error type, or null if it was not recorded.

paramstring | null

The request parameter associated with the error, or null if none was recorded.

codeenumrequired

The error code for the response.

server\_errorrate\_limit\_exceededinvalid\_promptdata\_residency\_mismatchbio\_policymisalignment\_policy\_violationvector\_store\_timeoutinvalid\_imageinvalid\_image\_formatinvalid\_base64\_imageinvalid\_image\_urlimage\_too\_largeimage\_too\_smallimage\_parse\_errorimage\_content\_policy\_violationinvalid\_image\_modeimage\_file\_too\_largeunsupported\_image\_media\_typeempty\_image\_filefailed\_to\_download\_imageimage\_file\_not\_found

messagestringrequired

A human-readable description of the error.

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

incomplete\_detailsOpenAI.ResponseIncompleteDetails | nullrequired

reasonenum

max\_output\_tokensmax\_messagescontent\_filtersteered

outputOpenAI.OutputItem[]required

An array of content items generated by the model. - The length and order of items in the `output` array is dependent on the model's response. - Rather than accessing the first item in the `output` array and assuming it's an `assistant` message with the content generated by the model, you might consider using the `output_text` property where supported in SDKs.

reasoningOpenAI.Reasoning | null

Configuration options for [reasoning models](https://developers.openai.com/api/docs/guides/reasoning).

modestring | enum

 Any of the following: 

string

enum

standardpro

effortstring | enum | null

Constrains effort on reasoning for reasoning models. Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max`. Reducing reasoning effort can result in faster responses and fewer tokens used on reasoning in a response. Not all reasoning models support every value. See the [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) for model-specific support.

 Any of the following: 

string

enum

noneminimallowmediumhighxhighmax

summaryenum

autoconcisedetailed

contextenum

autocurrent\_turnall\_turns

generate\_summaryenum

autoconcisedetailed

instructionsstring | OpenAI.InputItem[] | nullrequired

 Any of the following: 

string

OpenAI.InputItem[]

output\_textstring | null

usageOpenAI.ResponseUsage | null

Represents token usage details including input tokens, output tokens, a breakdown of output tokens, and the total tokens used.

input\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ResponseUsageInputTokensDetailsrequired

cached\_tokensintegerrequired

cache\_write\_tokensintegerrequired

cache\_write\_tokens\_detailsOpenAI.CacheWriteTokensDetails

ttl\_30m\_tokensintegerrequired

ttl\_12h\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ResponseUsageOutputTokensDetailsrequired

reasoning\_tokensintegerrequired

total\_tokensintegerrequired

tool\_usageOpenAI.ResponseToolUsage

Aggregated usage details for billable tools that ran while generating the response.

image\_genOpenAI.ImageGenToolUsagerequired

Token usage for image generation tool calls in a response.

input\_tokensintegerrequired

total\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ImageGenOutputTokensDetails

The output token details for the image generation.

image\_tokensintegerrequired

text\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ImageGenInputUsageDetailsrequired

The input tokens detailed information for the image generation.

text\_tokensintegerrequired

image\_tokensintegerrequired

cached\_tokensinteger

cached\_tokens\_detailsOpenAI.CachedUsageDetails

cached\_text\_tokensintegerrequired

cached\_image\_tokensintegerrequired

web\_searchOpenAI.WebSearchUsagerequired

Usage details for web search requests that ran while generating the response.

num\_requestsintegerrequired

prompt\_cache\_optionsOpenAI.PromptCacheOptions

The prompt-caching options that were applied to the response. Supported for `gpt-5.6` and later models.

ttlenumrequired

The minimum lifetime applied to each cache breakpoint.

30m12h

modeenumrequired

implicitexplicit

comparison\_response\_idstring | null

prompt\_cache\_diagnosticscache\_miss | cache\_hit | comparison\_response\_not\_found | unavailable

Prompt cache diagnostics requested for this response.

 One of the following: 

cache\_missOpenAI.PromptCacheMissDiagnosticsBody

typeenumrequired

cache\_miss

reasonenumrequired

model\_changedprompt\_cache\_key\_changedtools\_changedtext\_format\_changedreasoning\_effort\_changedverbosity\_changedcontext\_compactedinput\_changedservice\_tier\_changed

cache\_missed\_tokensintegerrequired

comparison\_reusable\_tokensinteger

cache\_hitOpenAI.PromptCacheHitDiagnosticsBody

typeenumrequired

cache\_hit

comparison\_response\_not\_foundOpenAI.PromptCacheComparisonResponseNotFoundDiagnosticsBody

typeenumrequired

comparison\_response\_not\_found

unavailableOpenAI.PromptCacheUnavailableDiagnosticsBody

typeenumrequired

unavailable

moderationOpenAI.Moderation | null

Moderation results or errors for the response input and output.

inputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

outputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

parallel\_tool\_callsbooleanrequired

Whether to allow the model to run tool calls in parallel.

conversationOpenAI.ResponseConversation | null

The conversation that this response belonged to. Input items and output items from this response were automatically added to this conversation.

idstringrequired

The unique ID of the conversation that this response was associated with.

max\_output\_tokensinteger | null

agent\_referenceAgentReference | nullrequired

The agent used for this response

typeenumrequired

agent\_reference

namestringrequired

The name of the agent.

versionstring

The version identifier of the agent.

model\_selection\_detailsModelSelectionDetails

Model selection metadata providing visibility into routing decisions.

model\_router\_detailsModelRouterDetailsrequired

Routing decision metadata from Model Router.

modestring | enumrequired

The routing mode used by Model Router for the request.

 Any of the following: 

string

enum

balancedcostquality

session\_affinitySessionAffinityDetails

Effective Model Router session affinity metadata for a request.

strategystring | enumrequired

Effective strategies reported for Model Router session affinity.

 Any of the following: 

string

enum

stickyadaptivenone

sourcestring | enum

Conversation identifier sources supported by Model Router session affinity.

 Any of the following: 

string

enum

session\_id\_payloadsession\_id\_headernot\_availablederived\_fingerprint

decisionstring | enum

Final outcomes reported for Model Router session affinity.

 Any of the following: 

string

enum

initializeretainswitch

routing\_traceRoutingTraceEntry[]required

Ordered trace of routing decisions. Contains one entry for Chat Completions, and may contain multiple entries for Responses API or agent scenarios where multiple inference turns occur.

content\_filtersContentFilterResult[]

The content filter evaluation results.

Content-Type: text/event-stream

 Any of the following: 

typeenumrequired

The type of the event. Always `response.audio.delta`.

response.audio.delta

sequence\_numberintegerrequired

deltastringrequired

A chunk of Base64 encoded response audio bytes.

typeenumrequired

The type of the event. Always `response.audio.transcript.delta`.

response.audio.transcript.delta

deltastringrequired

The partial transcript of the audio response.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.code_interpreter_call_code.delta`.

response.code\_interpreter\_call\_code.delta

output\_indexintegerrequired

item\_idstringrequired

The unique identifier of the code interpreter tool call item.

deltastringrequired

The partial code snippet being streamed by the code interpreter.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.code_interpreter_call.in_progress`.

response.code\_interpreter\_call.in\_progress

output\_indexintegerrequired

item\_idstringrequired

The unique identifier of the code interpreter tool call item.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.code_interpreter_call.interpreting`.

response.code\_interpreter\_call.interpreting

output\_indexintegerrequired

item\_idstringrequired

The unique identifier of the code interpreter tool call item.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.content_part.added`.

response.content\_part.added

item\_idstringrequired

The ID of the output item that the content part was added to.

output\_indexintegerrequired

content\_indexintegerrequired

partoutput\_text | refusal | reasoning\_textrequired

 One of the following: 

output\_textOpenAI.OutputContentOutputTextContent

A text output from the model.

typeenumrequired

The type of the output text. Always `output_text`.

output\_text

textstringrequired

The text output from the model.

annotationsOpenAI.Annotation[]

The annotations of the text output.

logprobsOpenAI.LogProb[]

refusalOpenAI.OutputContentRefusalContent

A refusal from the model.

typeenumrequired

The type of the refusal. Always `refusal`.

refusal

refusalstringrequired

The refusal explanation from the model.

reasoning\_textOpenAI.OutputContentReasoningTextContent

Reasoning text from the model.

typeenumrequired

The type of the reasoning text. Always `reasoning_text`.

reasoning\_text

textstringrequired

The reasoning text from the model.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.created`.

response.created

responseOpenAI.Responserequired

metadataOpenAI.Metadata | null

Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

[key: string]string

top\_logprobsinteger | null

temperaturenumber | null

top\_pnumber | null

userstring | null

This field is being replaced by `safety_identifier` and `prompt_cache_key`. Use `prompt_cache_key` instead to maintain caching optimizations. A stable identifier for your end-users. Used to boost cache hit rates by better bucketing similar requests and to help OpenAI detect and prevent abuse. [Learn more](https://developers.openai.com/api/docs/guides/safety-best-practices#implement-safety-identifiers).

safety\_identifierstring | null

prompt\_cache\_keystring | null

prompt\_cache\_retentionenum

in\_memory24h

previous\_response\_idstring | null

modelstring

The model deployment to use for the creation of this response.

backgroundboolean | null

max\_tool\_callsinteger | null

textOpenAI.ResponseTextParam

Configuration options for a text response from the model. Can be plain text or structured JSON data. Learn more: - [Text inputs and outputs](https://developers.openai.com/api/docs/guides/text) - [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)

formatjson\_schema | text | json\_object

An object specifying the format that the model must output. Configuring `{ "type": "json_schema" }` enables Structured Outputs, which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs). The default format is `{ "type": "text" }` with no additional options. *Not recommended for gpt-4o and newer models:*\* Setting to `{ "type": "json_object" }` enables the older JSON mode, which ensures the message the model generates is valid JSON. Using `json_schema` is preferred for models that support it.

 One of the following: 

json\_schemaOpenAI.TextResponseFormatJsonSchema

JSON Schema response format. Used to generate structured JSON responses. Learn more about [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs).

typeenumrequired

The type of response format being defined. Always `json_schema`.

json\_schema

descriptionstring

A description of what the response format is for, used by the model to determine how to respond in the format.

namestringrequired

The name of the response format. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64.

schemaOpenAI.ResponseFormatJsonSchemaSchemarequired

The schema for the response format, described as a JSON Schema object. Learn how to build JSON schemas [here](https://json-schema.org/).

strictboolean | null

textOpenAI.TextResponseFormatConfigurationResponseFormatText

Default response format. Used to generate text responses.

typeenumrequired

The type of response format being defined. Always `text`.

text

json\_objectOpenAI.TextResponseFormatConfigurationResponseFormatJsonObject

JSON object response format. An older method of generating JSON responses. Using `json_schema` is recommended for models that support it. Note that the model will not generate JSON without a system or user message instructing it to do so.

typeenumrequired

The type of response format being defined. Always `json_object`.

json\_object

verbosityenum

Constrains the verbosity of the model's response. Lower values will result in more concise responses, while higher values will result in more verbose responses. Currently supported values are `low`, `medium`, and `high`. The default is `medium`.

lowmediumhigh

toolsOpenAI.Tool[]

An array of tools the model may call while generating a response. You can specify which tool to use by setting the `tool_choice` parameter. We support the following categories of tools: - **Built-in tools**: Tools that are provided by OpenAI that extend the model's capabilities, like [web search](https://developers.openai.com/api/docs/guides/tools-web-search) or [file search](https://developers.openai.com/api/docs/guides/tools-file-search). Learn more about [built-in tools](https://developers.openai.com/api/docs/guides/tools). - **MCP Tools**: Integrations with third-party systems via custom MCP servers or predefined connectors such as Google Drive and SharePoint. Learn more about [MCP Tools](https://developers.openai.com/api/docs/guides/tools-connectors-mcp). - **Function calls (custom tools)**: Functions that are defined by you, enabling the model to call your own code with strongly typed arguments and outputs. Learn more about [function calling](https://developers.openai.com/api/docs/guides/function-calling). You can also use custom tools to call your own code.

tool\_choiceenum | OpenAI.ToolChoiceParam

 One of the following: 

enum

Controls which (if any) tool is called by the model. `none` means the model will not call any tool and instead generates a message. `auto` means the model can pick between generating a message or calling one or more tools. `required` means the model must call one or more tools.

noneautorequired

 One of the following: 

functionOpenAI.ToolChoiceFunction

Use this option to force the model to call a specific function.

typeenumrequired

For function calling, the type is always `function`.

function

namestringrequired

The name of the function to call.

mcpOpenAI.ToolChoiceMCP

Use this option to force the model to call a specific tool on a remote MCP server.

typeenumrequired

For MCP tools, the type is always `mcp`.

mcp

server\_labelstringrequired

The label of the MCP server to use.

namestring | null

allowed\_toolsOpenAI.ToolChoiceAllowed

Constrains the tools available to the model to a pre-defined set.

typeenumrequired

Allowed tool configuration type. Always `allowed_tools`.

allowed\_tools

modeenumrequired

Constrains the tools available to the model to a pre-defined set. `auto` allows the model to pick from among the allowed tools and generate a message. `required` requires the model to call one or more of the allowed tools.

autorequired

toolsobject[]required

A list of tool definitions that the model should be allowed to call. For the Responses API, the list of tool definitions might look like: `json [ { "type": "function", "name": "get_weather" }, { "type": "mcp", "server_label": "deepwiki" }, { "type": "image_generation" } ] `

customOpenAI.ToolChoiceCustom

Use this option to force the model to call a specific custom tool.

typeenumrequired

For custom tool calling, the type is always `custom`.

custom

namestringrequired

The name of the custom tool to call.

programmatic\_tool\_callingOpenAI.SpecificProgrammaticToolCallingParam

typeenumrequired

The tool to call. Always `programmatic_tool_calling`.

programmatic\_tool\_calling

apply\_patchOpenAI.SpecificApplyPatchParam

Forces the model to call the apply\_patch tool when executing a tool call.

typeenumrequired

The tool to call. Always `apply_patch`.

apply\_patch

shellOpenAI.SpecificFunctionShellParam

Forces the model to call the shell tool when a tool call is required.

typeenumrequired

The tool to call. Always `shell`.

shell

file\_searchOpenAI.ToolChoiceFileSearch

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

file\_search

web\_search\_previewOpenAI.ToolChoiceWebSearchPreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview

computer\_use\_previewOpenAI.ToolChoiceComputerUsePreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use\_preview

web\_search\_preview\_2025\_03\_11OpenAI.ToolChoiceWebSearchPreview20250311

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview\_2025\_03\_11

image\_generationOpenAI.ToolChoiceImageGeneration

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

image\_generation

code\_interpreterOpenAI.ToolChoiceCodeInterpreter

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

code\_interpreter

computerOpenAI.ToolChoiceComputer

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer

computer\_useOpenAI.ToolChoiceComputerUse

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use

promptOpenAI.Prompt

Reference to a prompt template and its variables. [Learn more](https://developers.openai.com/api/docs/guides/text?api-mode=responses#version-prompts-in-code).

idstringrequired

The unique identifier of the prompt template to use.

versionstring | null

variablesOpenAI.ResponsePromptVariables | null

Optional map of values to substitute in for variables in your prompt. The substitution values can either be strings, or other Response input types like images or files.

[key: string]string | OpenAI.InputTextContent | OpenAI.InputImageContent | OpenAI.InputFileContent

 Any of the following: 

string

typeenumrequired

The type of the input item. Always `input_text`.

input\_text

textstringrequired

The text input to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_image`.

input\_image

image\_urlstring | null

file\_idstring | null

detailenumrequired

lowhighautooriginal

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_file`.

input\_file

file\_idstring | null

filenamestring

The name of the file to be sent to the model.

file\_datastring

The content of the file to be sent to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

file\_urlstring

The URL of the file to be sent to the model.

detailenum

autolowhigh

imageOpenAI.ResolvedImageOptions

context\_compressionenumrequired

enableddisabled

service\_tierenum

Specifies the processing type used for serving the request. - If set to 'auto', then the request will be processed with the service tier configured in the Project settings. Unless otherwise configured, the Project will use 'default'. - If set to 'default', then the request will be processed with the standard pricing and performance for the selected model. - If set to '[flex](https://developers.openai.com/api/docs/guides/flex-processing)', then the request will be processed with the Flex Processing service tier. - To opt-in to [Fast mode](https://developers.openai.com/api/docs/guides/fast-mode) at the request level, include the `service_tier=fast` or `service_tier=priority` parameter for Responses or Chat Completions. The response will show `service_tier=priority` regardless of if you specify `service_tier=fast` or `priority` in your request. - If set to 'ultrafast', then the request will be processed with the access-controlled Ultrafast Processing service tier. This tier is currently available for `gpt-5.6-sol`; a response served through it will show `service_tier=ultrafast`. - When not set, the default behavior is 'auto'. When the `service_tier` parameter is set, the response body will include the `service_tier` value based on the processing mode actually used to serve the request. This response value may be different from the value set in the parameter.

autodefaultflexscalepriorityfastultrafast

truncationenum

autodisabled

idstringrequired

Unique identifier for this Response.

objectenumrequired

The object type of this resource - always set to `response`.

response

statusenum

The status of the response generation. One of `completed`, `failed`, `in_progress`, `cancelled`, `queued`, or `incomplete`.

completedfailedin\_progresscancelledqueuedincomplete

access\_programsOpenAI.AccessProgramsBody | nullrequired

cyberenumrequired

standarddaybreak\_bluedaybreak\_red

created\_atintegerrequired

Unix timestamp (in seconds) of when this Response was created.

completed\_atinteger | null

errorOpenAI.ResponseError | nullrequired

An error object returned when the model fails to generate a Response.

typestring | null

The original error type, or null if it was not recorded.

paramstring | null

The request parameter associated with the error, or null if none was recorded.

codeenumrequired

The error code for the response.

server\_errorrate\_limit\_exceededinvalid\_promptdata\_residency\_mismatchbio\_policymisalignment\_policy\_violationvector\_store\_timeoutinvalid\_imageinvalid\_image\_formatinvalid\_base64\_imageinvalid\_image\_urlimage\_too\_largeimage\_too\_smallimage\_parse\_errorimage\_content\_policy\_violationinvalid\_image\_modeimage\_file\_too\_largeunsupported\_image\_media\_typeempty\_image\_filefailed\_to\_download\_imageimage\_file\_not\_found

messagestringrequired

A human-readable description of the error.

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

incomplete\_detailsOpenAI.ResponseIncompleteDetails | nullrequired

reasonenum

max\_output\_tokensmax\_messagescontent\_filtersteered

outputOpenAI.OutputItem[]required

An array of content items generated by the model. - The length and order of items in the `output` array is dependent on the model's response. - Rather than accessing the first item in the `output` array and assuming it's an `assistant` message with the content generated by the model, you might consider using the `output_text` property where supported in SDKs.

reasoningOpenAI.Reasoning | null

Configuration options for [reasoning models](https://developers.openai.com/api/docs/guides/reasoning).

modestring | enum

 Any of the following: 

string

enum

standardpro

effortstring | enum | null

Constrains effort on reasoning for reasoning models. Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max`. Reducing reasoning effort can result in faster responses and fewer tokens used on reasoning in a response. Not all reasoning models support every value. See the [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) for model-specific support.

 Any of the following: 

string

enum

noneminimallowmediumhighxhighmax

summaryenum

autoconcisedetailed

contextenum

autocurrent\_turnall\_turns

generate\_summaryenum

autoconcisedetailed

instructionsstring | OpenAI.InputItem[] | nullrequired

 Any of the following: 

string

OpenAI.InputItem[]

output\_textstring | null

usageOpenAI.ResponseUsage | null

Represents token usage details including input tokens, output tokens, a breakdown of output tokens, and the total tokens used.

input\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ResponseUsageInputTokensDetailsrequired

cached\_tokensintegerrequired

cache\_write\_tokensintegerrequired

cache\_write\_tokens\_detailsOpenAI.CacheWriteTokensDetails

ttl\_30m\_tokensintegerrequired

ttl\_12h\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ResponseUsageOutputTokensDetailsrequired

reasoning\_tokensintegerrequired

total\_tokensintegerrequired

tool\_usageOpenAI.ResponseToolUsage

Aggregated usage details for billable tools that ran while generating the response.

image\_genOpenAI.ImageGenToolUsagerequired

Token usage for image generation tool calls in a response.

input\_tokensintegerrequired

total\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ImageGenOutputTokensDetails

The output token details for the image generation.

image\_tokensintegerrequired

text\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ImageGenInputUsageDetailsrequired

The input tokens detailed information for the image generation.

text\_tokensintegerrequired

image\_tokensintegerrequired

cached\_tokensinteger

cached\_tokens\_detailsOpenAI.CachedUsageDetails

cached\_text\_tokensintegerrequired

cached\_image\_tokensintegerrequired

web\_searchOpenAI.WebSearchUsagerequired

Usage details for web search requests that ran while generating the response.

num\_requestsintegerrequired

prompt\_cache\_optionsOpenAI.PromptCacheOptions

The prompt-caching options that were applied to the response. Supported for `gpt-5.6` and later models.

ttlenumrequired

The minimum lifetime applied to each cache breakpoint.

30m12h

modeenumrequired

implicitexplicit

comparison\_response\_idstring | null

prompt\_cache\_diagnosticscache\_miss | cache\_hit | comparison\_response\_not\_found | unavailable

Prompt cache diagnostics requested for this response.

 One of the following: 

cache\_missOpenAI.PromptCacheMissDiagnosticsBody

typeenumrequired

cache\_miss

reasonenumrequired

model\_changedprompt\_cache\_key\_changedtools\_changedtext\_format\_changedreasoning\_effort\_changedverbosity\_changedcontext\_compactedinput\_changedservice\_tier\_changed

cache\_missed\_tokensintegerrequired

comparison\_reusable\_tokensinteger

cache\_hitOpenAI.PromptCacheHitDiagnosticsBody

typeenumrequired

cache\_hit

comparison\_response\_not\_foundOpenAI.PromptCacheComparisonResponseNotFoundDiagnosticsBody

typeenumrequired

comparison\_response\_not\_found

unavailableOpenAI.PromptCacheUnavailableDiagnosticsBody

typeenumrequired

unavailable

moderationOpenAI.Moderation | null

Moderation results or errors for the response input and output.

inputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

outputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

parallel\_tool\_callsbooleanrequired

Whether to allow the model to run tool calls in parallel.

conversationOpenAI.ResponseConversation | null

The conversation that this response belonged to. Input items and output items from this response were automatically added to this conversation.

idstringrequired

The unique ID of the conversation that this response was associated with.

max\_output\_tokensinteger | null

agent\_referenceAgentReference | nullrequired

The agent used for this response

typeenumrequired

agent\_reference

namestringrequired

The name of the agent.

versionstring

The version identifier of the agent.

model\_selection\_detailsModelSelectionDetails

Model selection metadata providing visibility into routing decisions.

model\_router\_detailsModelRouterDetailsrequired

Routing decision metadata from Model Router.

modestring | enumrequired

The routing mode used by Model Router for the request.

 Any of the following: 

string

enum

balancedcostquality

session\_affinitySessionAffinityDetails

Effective Model Router session affinity metadata for a request.

strategystring | enumrequired

Effective strategies reported for Model Router session affinity.

 Any of the following: 

string

enum

stickyadaptivenone

sourcestring | enum

Conversation identifier sources supported by Model Router session affinity.

 Any of the following: 

string

enum

session\_id\_payloadsession\_id\_headernot\_availablederived\_fingerprint

decisionstring | enum

Final outcomes reported for Model Router session affinity.

 Any of the following: 

string

enum

initializeretainswitch

routing\_traceRoutingTraceEntry[]required

Ordered trace of routing decisions. Contains one entry for Chat Completions, and may contain multiple entries for Responses API or agent scenarios where multiple inference turns occur.

content\_filtersContentFilterResult[]

The content filter evaluation results.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `error`.

error

codestring | nullrequired

messagestringrequired

The error message.

paramstring | nullrequired

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.file_search_call.in_progress`.

response.file\_search\_call.in\_progress

output\_indexintegerrequired

item\_idstringrequired

The ID of the output item that the file search call is initiated.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.file_search_call.searching`.

response.file\_search\_call.searching

output\_indexintegerrequired

item\_idstringrequired

The ID of the output item that the file search call is initiated.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.function_call_arguments.delta`.

response.function\_call\_arguments.delta

item\_idstringrequired

The ID of the output item that the function-call arguments delta is added to.

output\_indexintegerrequired

sequence\_numberintegerrequired

deltastringrequired

The function-call arguments delta that is added.

typeenumrequired

The type of the event. Always `response.in_progress`.

response.in\_progress

responseOpenAI.Responserequired

metadataOpenAI.Metadata | null

Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

[key: string]string

top\_logprobsinteger | null

temperaturenumber | null

top\_pnumber | null

userstring | null

This field is being replaced by `safety_identifier` and `prompt_cache_key`. Use `prompt_cache_key` instead to maintain caching optimizations. A stable identifier for your end-users. Used to boost cache hit rates by better bucketing similar requests and to help OpenAI detect and prevent abuse. [Learn more](https://developers.openai.com/api/docs/guides/safety-best-practices#implement-safety-identifiers).

safety\_identifierstring | null

prompt\_cache\_keystring | null

prompt\_cache\_retentionenum

in\_memory24h

previous\_response\_idstring | null

modelstring

The model deployment to use for the creation of this response.

backgroundboolean | null

max\_tool\_callsinteger | null

textOpenAI.ResponseTextParam

Configuration options for a text response from the model. Can be plain text or structured JSON data. Learn more: - [Text inputs and outputs](https://developers.openai.com/api/docs/guides/text) - [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)

formatjson\_schema | text | json\_object

An object specifying the format that the model must output. Configuring `{ "type": "json_schema" }` enables Structured Outputs, which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs). The default format is `{ "type": "text" }` with no additional options. *Not recommended for gpt-4o and newer models:*\* Setting to `{ "type": "json_object" }` enables the older JSON mode, which ensures the message the model generates is valid JSON. Using `json_schema` is preferred for models that support it.

 One of the following: 

json\_schemaOpenAI.TextResponseFormatJsonSchema

JSON Schema response format. Used to generate structured JSON responses. Learn more about [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs).

typeenumrequired

The type of response format being defined. Always `json_schema`.

json\_schema

descriptionstring

A description of what the response format is for, used by the model to determine how to respond in the format.

namestringrequired

The name of the response format. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64.

schemaOpenAI.ResponseFormatJsonSchemaSchemarequired

The schema for the response format, described as a JSON Schema object. Learn how to build JSON schemas [here](https://json-schema.org/).

strictboolean | null

textOpenAI.TextResponseFormatConfigurationResponseFormatText

Default response format. Used to generate text responses.

typeenumrequired

The type of response format being defined. Always `text`.

text

json\_objectOpenAI.TextResponseFormatConfigurationResponseFormatJsonObject

JSON object response format. An older method of generating JSON responses. Using `json_schema` is recommended for models that support it. Note that the model will not generate JSON without a system or user message instructing it to do so.

typeenumrequired

The type of response format being defined. Always `json_object`.

json\_object

verbosityenum

Constrains the verbosity of the model's response. Lower values will result in more concise responses, while higher values will result in more verbose responses. Currently supported values are `low`, `medium`, and `high`. The default is `medium`.

lowmediumhigh

toolsOpenAI.Tool[]

An array of tools the model may call while generating a response. You can specify which tool to use by setting the `tool_choice` parameter. We support the following categories of tools: - **Built-in tools**: Tools that are provided by OpenAI that extend the model's capabilities, like [web search](https://developers.openai.com/api/docs/guides/tools-web-search) or [file search](https://developers.openai.com/api/docs/guides/tools-file-search). Learn more about [built-in tools](https://developers.openai.com/api/docs/guides/tools). - **MCP Tools**: Integrations with third-party systems via custom MCP servers or predefined connectors such as Google Drive and SharePoint. Learn more about [MCP Tools](https://developers.openai.com/api/docs/guides/tools-connectors-mcp). - **Function calls (custom tools)**: Functions that are defined by you, enabling the model to call your own code with strongly typed arguments and outputs. Learn more about [function calling](https://developers.openai.com/api/docs/guides/function-calling). You can also use custom tools to call your own code.

tool\_choiceenum | OpenAI.ToolChoiceParam

 One of the following: 

enum

Controls which (if any) tool is called by the model. `none` means the model will not call any tool and instead generates a message. `auto` means the model can pick between generating a message or calling one or more tools. `required` means the model must call one or more tools.

noneautorequired

 One of the following: 

functionOpenAI.ToolChoiceFunction

Use this option to force the model to call a specific function.

typeenumrequired

For function calling, the type is always `function`.

function

namestringrequired

The name of the function to call.

mcpOpenAI.ToolChoiceMCP

Use this option to force the model to call a specific tool on a remote MCP server.

typeenumrequired

For MCP tools, the type is always `mcp`.

mcp

server\_labelstringrequired

The label of the MCP server to use.

namestring | null

allowed\_toolsOpenAI.ToolChoiceAllowed

Constrains the tools available to the model to a pre-defined set.

typeenumrequired

Allowed tool configuration type. Always `allowed_tools`.

allowed\_tools

modeenumrequired

Constrains the tools available to the model to a pre-defined set. `auto` allows the model to pick from among the allowed tools and generate a message. `required` requires the model to call one or more of the allowed tools.

autorequired

toolsobject[]required

A list of tool definitions that the model should be allowed to call. For the Responses API, the list of tool definitions might look like: `json [ { "type": "function", "name": "get_weather" }, { "type": "mcp", "server_label": "deepwiki" }, { "type": "image_generation" } ] `

customOpenAI.ToolChoiceCustom

Use this option to force the model to call a specific custom tool.

typeenumrequired

For custom tool calling, the type is always `custom`.

custom

namestringrequired

The name of the custom tool to call.

programmatic\_tool\_callingOpenAI.SpecificProgrammaticToolCallingParam

typeenumrequired

The tool to call. Always `programmatic_tool_calling`.

programmatic\_tool\_calling

apply\_patchOpenAI.SpecificApplyPatchParam

Forces the model to call the apply\_patch tool when executing a tool call.

typeenumrequired

The tool to call. Always `apply_patch`.

apply\_patch

shellOpenAI.SpecificFunctionShellParam

Forces the model to call the shell tool when a tool call is required.

typeenumrequired

The tool to call. Always `shell`.

shell

file\_searchOpenAI.ToolChoiceFileSearch

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

file\_search

web\_search\_previewOpenAI.ToolChoiceWebSearchPreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview

computer\_use\_previewOpenAI.ToolChoiceComputerUsePreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use\_preview

web\_search\_preview\_2025\_03\_11OpenAI.ToolChoiceWebSearchPreview20250311

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview\_2025\_03\_11

image\_generationOpenAI.ToolChoiceImageGeneration

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

image\_generation

code\_interpreterOpenAI.ToolChoiceCodeInterpreter

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

code\_interpreter

computerOpenAI.ToolChoiceComputer

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer

computer\_useOpenAI.ToolChoiceComputerUse

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use

promptOpenAI.Prompt

Reference to a prompt template and its variables. [Learn more](https://developers.openai.com/api/docs/guides/text?api-mode=responses#version-prompts-in-code).

idstringrequired

The unique identifier of the prompt template to use.

versionstring | null

variablesOpenAI.ResponsePromptVariables | null

Optional map of values to substitute in for variables in your prompt. The substitution values can either be strings, or other Response input types like images or files.

[key: string]string | OpenAI.InputTextContent | OpenAI.InputImageContent | OpenAI.InputFileContent

 Any of the following: 

string

typeenumrequired

The type of the input item. Always `input_text`.

input\_text

textstringrequired

The text input to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_image`.

input\_image

image\_urlstring | null

file\_idstring | null

detailenumrequired

lowhighautooriginal

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_file`.

input\_file

file\_idstring | null

filenamestring

The name of the file to be sent to the model.

file\_datastring

The content of the file to be sent to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

file\_urlstring

The URL of the file to be sent to the model.

detailenum

autolowhigh

imageOpenAI.ResolvedImageOptions

context\_compressionenumrequired

enableddisabled

service\_tierenum

Specifies the processing type used for serving the request. - If set to 'auto', then the request will be processed with the service tier configured in the Project settings. Unless otherwise configured, the Project will use 'default'. - If set to 'default', then the request will be processed with the standard pricing and performance for the selected model. - If set to '[flex](https://developers.openai.com/api/docs/guides/flex-processing)', then the request will be processed with the Flex Processing service tier. - To opt-in to [Fast mode](https://developers.openai.com/api/docs/guides/fast-mode) at the request level, include the `service_tier=fast` or `service_tier=priority` parameter for Responses or Chat Completions. The response will show `service_tier=priority` regardless of if you specify `service_tier=fast` or `priority` in your request. - If set to 'ultrafast', then the request will be processed with the access-controlled Ultrafast Processing service tier. This tier is currently available for `gpt-5.6-sol`; a response served through it will show `service_tier=ultrafast`. - When not set, the default behavior is 'auto'. When the `service_tier` parameter is set, the response body will include the `service_tier` value based on the processing mode actually used to serve the request. This response value may be different from the value set in the parameter.

autodefaultflexscalepriorityfastultrafast

truncationenum

autodisabled

idstringrequired

Unique identifier for this Response.

objectenumrequired

The object type of this resource - always set to `response`.

response

statusenum

The status of the response generation. One of `completed`, `failed`, `in_progress`, `cancelled`, `queued`, or `incomplete`.

completedfailedin\_progresscancelledqueuedincomplete

access\_programsOpenAI.AccessProgramsBody | nullrequired

cyberenumrequired

standarddaybreak\_bluedaybreak\_red

created\_atintegerrequired

Unix timestamp (in seconds) of when this Response was created.

completed\_atinteger | null

errorOpenAI.ResponseError | nullrequired

An error object returned when the model fails to generate a Response.

typestring | null

The original error type, or null if it was not recorded.

paramstring | null

The request parameter associated with the error, or null if none was recorded.

codeenumrequired

The error code for the response.

server\_errorrate\_limit\_exceededinvalid\_promptdata\_residency\_mismatchbio\_policymisalignment\_policy\_violationvector\_store\_timeoutinvalid\_imageinvalid\_image\_formatinvalid\_base64\_imageinvalid\_image\_urlimage\_too\_largeimage\_too\_smallimage\_parse\_errorimage\_content\_policy\_violationinvalid\_image\_modeimage\_file\_too\_largeunsupported\_image\_media\_typeempty\_image\_filefailed\_to\_download\_imageimage\_file\_not\_found

messagestringrequired

A human-readable description of the error.

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

incomplete\_detailsOpenAI.ResponseIncompleteDetails | nullrequired

reasonenum

max\_output\_tokensmax\_messagescontent\_filtersteered

outputOpenAI.OutputItem[]required

An array of content items generated by the model. - The length and order of items in the `output` array is dependent on the model's response. - Rather than accessing the first item in the `output` array and assuming it's an `assistant` message with the content generated by the model, you might consider using the `output_text` property where supported in SDKs.

reasoningOpenAI.Reasoning | null

Configuration options for [reasoning models](https://developers.openai.com/api/docs/guides/reasoning).

modestring | enum

 Any of the following: 

string

enum

standardpro

effortstring | enum | null

Constrains effort on reasoning for reasoning models. Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max`. Reducing reasoning effort can result in faster responses and fewer tokens used on reasoning in a response. Not all reasoning models support every value. See the [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) for model-specific support.

 Any of the following: 

string

enum

noneminimallowmediumhighxhighmax

summaryenum

autoconcisedetailed

contextenum

autocurrent\_turnall\_turns

generate\_summaryenum

autoconcisedetailed

instructionsstring | OpenAI.InputItem[] | nullrequired

 Any of the following: 

string

OpenAI.InputItem[]

output\_textstring | null

usageOpenAI.ResponseUsage | null

Represents token usage details including input tokens, output tokens, a breakdown of output tokens, and the total tokens used.

input\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ResponseUsageInputTokensDetailsrequired

cached\_tokensintegerrequired

cache\_write\_tokensintegerrequired

cache\_write\_tokens\_detailsOpenAI.CacheWriteTokensDetails

ttl\_30m\_tokensintegerrequired

ttl\_12h\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ResponseUsageOutputTokensDetailsrequired

reasoning\_tokensintegerrequired

total\_tokensintegerrequired

tool\_usageOpenAI.ResponseToolUsage

Aggregated usage details for billable tools that ran while generating the response.

image\_genOpenAI.ImageGenToolUsagerequired

Token usage for image generation tool calls in a response.

input\_tokensintegerrequired

total\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ImageGenOutputTokensDetails

The output token details for the image generation.

image\_tokensintegerrequired

text\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ImageGenInputUsageDetailsrequired

The input tokens detailed information for the image generation.

text\_tokensintegerrequired

image\_tokensintegerrequired

cached\_tokensinteger

cached\_tokens\_detailsOpenAI.CachedUsageDetails

cached\_text\_tokensintegerrequired

cached\_image\_tokensintegerrequired

web\_searchOpenAI.WebSearchUsagerequired

Usage details for web search requests that ran while generating the response.

num\_requestsintegerrequired

prompt\_cache\_optionsOpenAI.PromptCacheOptions

The prompt-caching options that were applied to the response. Supported for `gpt-5.6` and later models.

ttlenumrequired

The minimum lifetime applied to each cache breakpoint.

30m12h

modeenumrequired

implicitexplicit

comparison\_response\_idstring | null

prompt\_cache\_diagnosticscache\_miss | cache\_hit | comparison\_response\_not\_found | unavailable

Prompt cache diagnostics requested for this response.

 One of the following: 

cache\_missOpenAI.PromptCacheMissDiagnosticsBody

typeenumrequired

cache\_miss

reasonenumrequired

model\_changedprompt\_cache\_key\_changedtools\_changedtext\_format\_changedreasoning\_effort\_changedverbosity\_changedcontext\_compactedinput\_changedservice\_tier\_changed

cache\_missed\_tokensintegerrequired

comparison\_reusable\_tokensinteger

cache\_hitOpenAI.PromptCacheHitDiagnosticsBody

typeenumrequired

cache\_hit

comparison\_response\_not\_foundOpenAI.PromptCacheComparisonResponseNotFoundDiagnosticsBody

typeenumrequired

comparison\_response\_not\_found

unavailableOpenAI.PromptCacheUnavailableDiagnosticsBody

typeenumrequired

unavailable

moderationOpenAI.Moderation | null

Moderation results or errors for the response input and output.

inputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

outputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

parallel\_tool\_callsbooleanrequired

Whether to allow the model to run tool calls in parallel.

conversationOpenAI.ResponseConversation | null

The conversation that this response belonged to. Input items and output items from this response were automatically added to this conversation.

idstringrequired

The unique ID of the conversation that this response was associated with.

max\_output\_tokensinteger | null

agent\_referenceAgentReference | nullrequired

The agent used for this response

typeenumrequired

agent\_reference

namestringrequired

The name of the agent.

versionstring

The version identifier of the agent.

model\_selection\_detailsModelSelectionDetails

Model selection metadata providing visibility into routing decisions.

model\_router\_detailsModelRouterDetailsrequired

Routing decision metadata from Model Router.

modestring | enumrequired

The routing mode used by Model Router for the request.

 Any of the following: 

string

enum

balancedcostquality

session\_affinitySessionAffinityDetails

Effective Model Router session affinity metadata for a request.

strategystring | enumrequired

Effective strategies reported for Model Router session affinity.

 Any of the following: 

string

enum

stickyadaptivenone

sourcestring | enum

Conversation identifier sources supported by Model Router session affinity.

 Any of the following: 

string

enum

session\_id\_payloadsession\_id\_headernot\_availablederived\_fingerprint

decisionstring | enum

Final outcomes reported for Model Router session affinity.

 Any of the following: 

string

enum

initializeretainswitch

routing\_traceRoutingTraceEntry[]required

Ordered trace of routing decisions. Contains one entry for Chat Completions, and may contain multiple entries for Responses API or agent scenarios where multiple inference turns occur.

content\_filtersContentFilterResult[]

The content filter evaluation results.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.failed`.

response.failed

sequence\_numberintegerrequired

responseOpenAI.Responserequired

metadataOpenAI.Metadata | null

Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

[key: string]string

top\_logprobsinteger | null

temperaturenumber | null

top\_pnumber | null

userstring | null

This field is being replaced by `safety_identifier` and `prompt_cache_key`. Use `prompt_cache_key` instead to maintain caching optimizations. A stable identifier for your end-users. Used to boost cache hit rates by better bucketing similar requests and to help OpenAI detect and prevent abuse. [Learn more](https://developers.openai.com/api/docs/guides/safety-best-practices#implement-safety-identifiers).

safety\_identifierstring | null

prompt\_cache\_keystring | null

prompt\_cache\_retentionenum

in\_memory24h

previous\_response\_idstring | null

modelstring

The model deployment to use for the creation of this response.

backgroundboolean | null

max\_tool\_callsinteger | null

textOpenAI.ResponseTextParam

Configuration options for a text response from the model. Can be plain text or structured JSON data. Learn more: - [Text inputs and outputs](https://developers.openai.com/api/docs/guides/text) - [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)

formatjson\_schema | text | json\_object

An object specifying the format that the model must output. Configuring `{ "type": "json_schema" }` enables Structured Outputs, which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs). The default format is `{ "type": "text" }` with no additional options. *Not recommended for gpt-4o and newer models:*\* Setting to `{ "type": "json_object" }` enables the older JSON mode, which ensures the message the model generates is valid JSON. Using `json_schema` is preferred for models that support it.

 One of the following: 

json\_schemaOpenAI.TextResponseFormatJsonSchema

JSON Schema response format. Used to generate structured JSON responses. Learn more about [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs).

typeenumrequired

The type of response format being defined. Always `json_schema`.

json\_schema

descriptionstring

A description of what the response format is for, used by the model to determine how to respond in the format.

namestringrequired

The name of the response format. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64.

schemaOpenAI.ResponseFormatJsonSchemaSchemarequired

The schema for the response format, described as a JSON Schema object. Learn how to build JSON schemas [here](https://json-schema.org/).

strictboolean | null

textOpenAI.TextResponseFormatConfigurationResponseFormatText

Default response format. Used to generate text responses.

typeenumrequired

The type of response format being defined. Always `text`.

text

json\_objectOpenAI.TextResponseFormatConfigurationResponseFormatJsonObject

JSON object response format. An older method of generating JSON responses. Using `json_schema` is recommended for models that support it. Note that the model will not generate JSON without a system or user message instructing it to do so.

typeenumrequired

The type of response format being defined. Always `json_object`.

json\_object

verbosityenum

Constrains the verbosity of the model's response. Lower values will result in more concise responses, while higher values will result in more verbose responses. Currently supported values are `low`, `medium`, and `high`. The default is `medium`.

lowmediumhigh

toolsOpenAI.Tool[]

An array of tools the model may call while generating a response. You can specify which tool to use by setting the `tool_choice` parameter. We support the following categories of tools: - **Built-in tools**: Tools that are provided by OpenAI that extend the model's capabilities, like [web search](https://developers.openai.com/api/docs/guides/tools-web-search) or [file search](https://developers.openai.com/api/docs/guides/tools-file-search). Learn more about [built-in tools](https://developers.openai.com/api/docs/guides/tools). - **MCP Tools**: Integrations with third-party systems via custom MCP servers or predefined connectors such as Google Drive and SharePoint. Learn more about [MCP Tools](https://developers.openai.com/api/docs/guides/tools-connectors-mcp). - **Function calls (custom tools)**: Functions that are defined by you, enabling the model to call your own code with strongly typed arguments and outputs. Learn more about [function calling](https://developers.openai.com/api/docs/guides/function-calling). You can also use custom tools to call your own code.

tool\_choiceenum | OpenAI.ToolChoiceParam

 One of the following: 

enum

Controls which (if any) tool is called by the model. `none` means the model will not call any tool and instead generates a message. `auto` means the model can pick between generating a message or calling one or more tools. `required` means the model must call one or more tools.

noneautorequired

 One of the following: 

functionOpenAI.ToolChoiceFunction

Use this option to force the model to call a specific function.

typeenumrequired

For function calling, the type is always `function`.

function

namestringrequired

The name of the function to call.

mcpOpenAI.ToolChoiceMCP

Use this option to force the model to call a specific tool on a remote MCP server.

typeenumrequired

For MCP tools, the type is always `mcp`.

mcp

server\_labelstringrequired

The label of the MCP server to use.

namestring | null

allowed\_toolsOpenAI.ToolChoiceAllowed

Constrains the tools available to the model to a pre-defined set.

typeenumrequired

Allowed tool configuration type. Always `allowed_tools`.

allowed\_tools

modeenumrequired

Constrains the tools available to the model to a pre-defined set. `auto` allows the model to pick from among the allowed tools and generate a message. `required` requires the model to call one or more of the allowed tools.

autorequired

toolsobject[]required

A list of tool definitions that the model should be allowed to call. For the Responses API, the list of tool definitions might look like: `json [ { "type": "function", "name": "get_weather" }, { "type": "mcp", "server_label": "deepwiki" }, { "type": "image_generation" } ] `

customOpenAI.ToolChoiceCustom

Use this option to force the model to call a specific custom tool.

typeenumrequired

For custom tool calling, the type is always `custom`.

custom

namestringrequired

The name of the custom tool to call.

programmatic\_tool\_callingOpenAI.SpecificProgrammaticToolCallingParam

typeenumrequired

The tool to call. Always `programmatic_tool_calling`.

programmatic\_tool\_calling

apply\_patchOpenAI.SpecificApplyPatchParam

Forces the model to call the apply\_patch tool when executing a tool call.

typeenumrequired

The tool to call. Always `apply_patch`.

apply\_patch

shellOpenAI.SpecificFunctionShellParam

Forces the model to call the shell tool when a tool call is required.

typeenumrequired

The tool to call. Always `shell`.

shell

file\_searchOpenAI.ToolChoiceFileSearch

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

file\_search

web\_search\_previewOpenAI.ToolChoiceWebSearchPreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview

computer\_use\_previewOpenAI.ToolChoiceComputerUsePreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use\_preview

web\_search\_preview\_2025\_03\_11OpenAI.ToolChoiceWebSearchPreview20250311

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview\_2025\_03\_11

image\_generationOpenAI.ToolChoiceImageGeneration

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

image\_generation

code\_interpreterOpenAI.ToolChoiceCodeInterpreter

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

code\_interpreter

computerOpenAI.ToolChoiceComputer

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer

computer\_useOpenAI.ToolChoiceComputerUse

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use

promptOpenAI.Prompt

Reference to a prompt template and its variables. [Learn more](https://developers.openai.com/api/docs/guides/text?api-mode=responses#version-prompts-in-code).

idstringrequired

The unique identifier of the prompt template to use.

versionstring | null

variablesOpenAI.ResponsePromptVariables | null

Optional map of values to substitute in for variables in your prompt. The substitution values can either be strings, or other Response input types like images or files.

[key: string]string | OpenAI.InputTextContent | OpenAI.InputImageContent | OpenAI.InputFileContent

 Any of the following: 

string

typeenumrequired

The type of the input item. Always `input_text`.

input\_text

textstringrequired

The text input to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_image`.

input\_image

image\_urlstring | null

file\_idstring | null

detailenumrequired

lowhighautooriginal

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_file`.

input\_file

file\_idstring | null

filenamestring

The name of the file to be sent to the model.

file\_datastring

The content of the file to be sent to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

file\_urlstring

The URL of the file to be sent to the model.

detailenum

autolowhigh

imageOpenAI.ResolvedImageOptions

context\_compressionenumrequired

enableddisabled

service\_tierenum

Specifies the processing type used for serving the request. - If set to 'auto', then the request will be processed with the service tier configured in the Project settings. Unless otherwise configured, the Project will use 'default'. - If set to 'default', then the request will be processed with the standard pricing and performance for the selected model. - If set to '[flex](https://developers.openai.com/api/docs/guides/flex-processing)', then the request will be processed with the Flex Processing service tier. - To opt-in to [Fast mode](https://developers.openai.com/api/docs/guides/fast-mode) at the request level, include the `service_tier=fast` or `service_tier=priority` parameter for Responses or Chat Completions. The response will show `service_tier=priority` regardless of if you specify `service_tier=fast` or `priority` in your request. - If set to 'ultrafast', then the request will be processed with the access-controlled Ultrafast Processing service tier. This tier is currently available for `gpt-5.6-sol`; a response served through it will show `service_tier=ultrafast`. - When not set, the default behavior is 'auto'. When the `service_tier` parameter is set, the response body will include the `service_tier` value based on the processing mode actually used to serve the request. This response value may be different from the value set in the parameter.

autodefaultflexscalepriorityfastultrafast

truncationenum

autodisabled

idstringrequired

Unique identifier for this Response.

objectenumrequired

The object type of this resource - always set to `response`.

response

statusenum

The status of the response generation. One of `completed`, `failed`, `in_progress`, `cancelled`, `queued`, or `incomplete`.

completedfailedin\_progresscancelledqueuedincomplete

access\_programsOpenAI.AccessProgramsBody | nullrequired

cyberenumrequired

standarddaybreak\_bluedaybreak\_red

created\_atintegerrequired

Unix timestamp (in seconds) of when this Response was created.

completed\_atinteger | null

errorOpenAI.ResponseError | nullrequired

An error object returned when the model fails to generate a Response.

typestring | null

The original error type, or null if it was not recorded.

paramstring | null

The request parameter associated with the error, or null if none was recorded.

codeenumrequired

The error code for the response.

server\_errorrate\_limit\_exceededinvalid\_promptdata\_residency\_mismatchbio\_policymisalignment\_policy\_violationvector\_store\_timeoutinvalid\_imageinvalid\_image\_formatinvalid\_base64\_imageinvalid\_image\_urlimage\_too\_largeimage\_too\_smallimage\_parse\_errorimage\_content\_policy\_violationinvalid\_image\_modeimage\_file\_too\_largeunsupported\_image\_media\_typeempty\_image\_filefailed\_to\_download\_imageimage\_file\_not\_found

messagestringrequired

A human-readable description of the error.

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

incomplete\_detailsOpenAI.ResponseIncompleteDetails | nullrequired

reasonenum

max\_output\_tokensmax\_messagescontent\_filtersteered

outputOpenAI.OutputItem[]required

An array of content items generated by the model. - The length and order of items in the `output` array is dependent on the model's response. - Rather than accessing the first item in the `output` array and assuming it's an `assistant` message with the content generated by the model, you might consider using the `output_text` property where supported in SDKs.

reasoningOpenAI.Reasoning | null

Configuration options for [reasoning models](https://developers.openai.com/api/docs/guides/reasoning).

modestring | enum

 Any of the following: 

string

enum

standardpro

effortstring | enum | null

Constrains effort on reasoning for reasoning models. Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max`. Reducing reasoning effort can result in faster responses and fewer tokens used on reasoning in a response. Not all reasoning models support every value. See the [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) for model-specific support.

 Any of the following: 

string

enum

noneminimallowmediumhighxhighmax

summaryenum

autoconcisedetailed

contextenum

autocurrent\_turnall\_turns

generate\_summaryenum

autoconcisedetailed

instructionsstring | OpenAI.InputItem[] | nullrequired

 Any of the following: 

string

OpenAI.InputItem[]

output\_textstring | null

usageOpenAI.ResponseUsage | null

Represents token usage details including input tokens, output tokens, a breakdown of output tokens, and the total tokens used.

input\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ResponseUsageInputTokensDetailsrequired

cached\_tokensintegerrequired

cache\_write\_tokensintegerrequired

cache\_write\_tokens\_detailsOpenAI.CacheWriteTokensDetails

ttl\_30m\_tokensintegerrequired

ttl\_12h\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ResponseUsageOutputTokensDetailsrequired

reasoning\_tokensintegerrequired

total\_tokensintegerrequired

tool\_usageOpenAI.ResponseToolUsage

Aggregated usage details for billable tools that ran while generating the response.

image\_genOpenAI.ImageGenToolUsagerequired

Token usage for image generation tool calls in a response.

input\_tokensintegerrequired

total\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ImageGenOutputTokensDetails

The output token details for the image generation.

image\_tokensintegerrequired

text\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ImageGenInputUsageDetailsrequired

The input tokens detailed information for the image generation.

text\_tokensintegerrequired

image\_tokensintegerrequired

cached\_tokensinteger

cached\_tokens\_detailsOpenAI.CachedUsageDetails

cached\_text\_tokensintegerrequired

cached\_image\_tokensintegerrequired

web\_searchOpenAI.WebSearchUsagerequired

Usage details for web search requests that ran while generating the response.

num\_requestsintegerrequired

prompt\_cache\_optionsOpenAI.PromptCacheOptions

The prompt-caching options that were applied to the response. Supported for `gpt-5.6` and later models.

ttlenumrequired

The minimum lifetime applied to each cache breakpoint.

30m12h

modeenumrequired

implicitexplicit

comparison\_response\_idstring | null

prompt\_cache\_diagnosticscache\_miss | cache\_hit | comparison\_response\_not\_found | unavailable

Prompt cache diagnostics requested for this response.

 One of the following: 

cache\_missOpenAI.PromptCacheMissDiagnosticsBody

typeenumrequired

cache\_miss

reasonenumrequired

model\_changedprompt\_cache\_key\_changedtools\_changedtext\_format\_changedreasoning\_effort\_changedverbosity\_changedcontext\_compactedinput\_changedservice\_tier\_changed

cache\_missed\_tokensintegerrequired

comparison\_reusable\_tokensinteger

cache\_hitOpenAI.PromptCacheHitDiagnosticsBody

typeenumrequired

cache\_hit

comparison\_response\_not\_foundOpenAI.PromptCacheComparisonResponseNotFoundDiagnosticsBody

typeenumrequired

comparison\_response\_not\_found

unavailableOpenAI.PromptCacheUnavailableDiagnosticsBody

typeenumrequired

unavailable

moderationOpenAI.Moderation | null

Moderation results or errors for the response input and output.

inputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

outputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

parallel\_tool\_callsbooleanrequired

Whether to allow the model to run tool calls in parallel.

conversationOpenAI.ResponseConversation | null

The conversation that this response belonged to. Input items and output items from this response were automatically added to this conversation.

idstringrequired

The unique ID of the conversation that this response was associated with.

max\_output\_tokensinteger | null

agent\_referenceAgentReference | nullrequired

The agent used for this response

typeenumrequired

agent\_reference

namestringrequired

The name of the agent.

versionstring

The version identifier of the agent.

model\_selection\_detailsModelSelectionDetails

Model selection metadata providing visibility into routing decisions.

model\_router\_detailsModelRouterDetailsrequired

Routing decision metadata from Model Router.

modestring | enumrequired

The routing mode used by Model Router for the request.

 Any of the following: 

string

enum

balancedcostquality

session\_affinitySessionAffinityDetails

Effective Model Router session affinity metadata for a request.

strategystring | enumrequired

Effective strategies reported for Model Router session affinity.

 Any of the following: 

string

enum

stickyadaptivenone

sourcestring | enum

Conversation identifier sources supported by Model Router session affinity.

 Any of the following: 

string

enum

session\_id\_payloadsession\_id\_headernot\_availablederived\_fingerprint

decisionstring | enum

Final outcomes reported for Model Router session affinity.

 Any of the following: 

string

enum

initializeretainswitch

routing\_traceRoutingTraceEntry[]required

Ordered trace of routing decisions. Contains one entry for Chat Completions, and may contain multiple entries for Responses API or agent scenarios where multiple inference turns occur.

content\_filtersContentFilterResult[]

The content filter evaluation results.

typeenumrequired

The type of the event. Always `response.incomplete`.

response.incomplete

responseOpenAI.Responserequired

metadataOpenAI.Metadata | null

Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

[key: string]string

top\_logprobsinteger | null

temperaturenumber | null

top\_pnumber | null

userstring | null

This field is being replaced by `safety_identifier` and `prompt_cache_key`. Use `prompt_cache_key` instead to maintain caching optimizations. A stable identifier for your end-users. Used to boost cache hit rates by better bucketing similar requests and to help OpenAI detect and prevent abuse. [Learn more](https://developers.openai.com/api/docs/guides/safety-best-practices#implement-safety-identifiers).

safety\_identifierstring | null

prompt\_cache\_keystring | null

prompt\_cache\_retentionenum

in\_memory24h

previous\_response\_idstring | null

modelstring

The model deployment to use for the creation of this response.

backgroundboolean | null

max\_tool\_callsinteger | null

textOpenAI.ResponseTextParam

Configuration options for a text response from the model. Can be plain text or structured JSON data. Learn more: - [Text inputs and outputs](https://developers.openai.com/api/docs/guides/text) - [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)

formatjson\_schema | text | json\_object

An object specifying the format that the model must output. Configuring `{ "type": "json_schema" }` enables Structured Outputs, which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs). The default format is `{ "type": "text" }` with no additional options. *Not recommended for gpt-4o and newer models:*\* Setting to `{ "type": "json_object" }` enables the older JSON mode, which ensures the message the model generates is valid JSON. Using `json_schema` is preferred for models that support it.

 One of the following: 

json\_schemaOpenAI.TextResponseFormatJsonSchema

JSON Schema response format. Used to generate structured JSON responses. Learn more about [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs).

typeenumrequired

The type of response format being defined. Always `json_schema`.

json\_schema

descriptionstring

A description of what the response format is for, used by the model to determine how to respond in the format.

namestringrequired

The name of the response format. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64.

schemaOpenAI.ResponseFormatJsonSchemaSchemarequired

The schema for the response format, described as a JSON Schema object. Learn how to build JSON schemas [here](https://json-schema.org/).

strictboolean | null

textOpenAI.TextResponseFormatConfigurationResponseFormatText

Default response format. Used to generate text responses.

typeenumrequired

The type of response format being defined. Always `text`.

text

json\_objectOpenAI.TextResponseFormatConfigurationResponseFormatJsonObject

JSON object response format. An older method of generating JSON responses. Using `json_schema` is recommended for models that support it. Note that the model will not generate JSON without a system or user message instructing it to do so.

typeenumrequired

The type of response format being defined. Always `json_object`.

json\_object

verbosityenum

Constrains the verbosity of the model's response. Lower values will result in more concise responses, while higher values will result in more verbose responses. Currently supported values are `low`, `medium`, and `high`. The default is `medium`.

lowmediumhigh

toolsOpenAI.Tool[]

An array of tools the model may call while generating a response. You can specify which tool to use by setting the `tool_choice` parameter. We support the following categories of tools: - **Built-in tools**: Tools that are provided by OpenAI that extend the model's capabilities, like [web search](https://developers.openai.com/api/docs/guides/tools-web-search) or [file search](https://developers.openai.com/api/docs/guides/tools-file-search). Learn more about [built-in tools](https://developers.openai.com/api/docs/guides/tools). - **MCP Tools**: Integrations with third-party systems via custom MCP servers or predefined connectors such as Google Drive and SharePoint. Learn more about [MCP Tools](https://developers.openai.com/api/docs/guides/tools-connectors-mcp). - **Function calls (custom tools)**: Functions that are defined by you, enabling the model to call your own code with strongly typed arguments and outputs. Learn more about [function calling](https://developers.openai.com/api/docs/guides/function-calling). You can also use custom tools to call your own code.

tool\_choiceenum | OpenAI.ToolChoiceParam

 One of the following: 

enum

Controls which (if any) tool is called by the model. `none` means the model will not call any tool and instead generates a message. `auto` means the model can pick between generating a message or calling one or more tools. `required` means the model must call one or more tools.

noneautorequired

 One of the following: 

functionOpenAI.ToolChoiceFunction

Use this option to force the model to call a specific function.

typeenumrequired

For function calling, the type is always `function`.

function

namestringrequired

The name of the function to call.

mcpOpenAI.ToolChoiceMCP

Use this option to force the model to call a specific tool on a remote MCP server.

typeenumrequired

For MCP tools, the type is always `mcp`.

mcp

server\_labelstringrequired

The label of the MCP server to use.

namestring | null

allowed\_toolsOpenAI.ToolChoiceAllowed

Constrains the tools available to the model to a pre-defined set.

typeenumrequired

Allowed tool configuration type. Always `allowed_tools`.

allowed\_tools

modeenumrequired

Constrains the tools available to the model to a pre-defined set. `auto` allows the model to pick from among the allowed tools and generate a message. `required` requires the model to call one or more of the allowed tools.

autorequired

toolsobject[]required

A list of tool definitions that the model should be allowed to call. For the Responses API, the list of tool definitions might look like: `json [ { "type": "function", "name": "get_weather" }, { "type": "mcp", "server_label": "deepwiki" }, { "type": "image_generation" } ] `

customOpenAI.ToolChoiceCustom

Use this option to force the model to call a specific custom tool.

typeenumrequired

For custom tool calling, the type is always `custom`.

custom

namestringrequired

The name of the custom tool to call.

programmatic\_tool\_callingOpenAI.SpecificProgrammaticToolCallingParam

typeenumrequired

The tool to call. Always `programmatic_tool_calling`.

programmatic\_tool\_calling

apply\_patchOpenAI.SpecificApplyPatchParam

Forces the model to call the apply\_patch tool when executing a tool call.

typeenumrequired

The tool to call. Always `apply_patch`.

apply\_patch

shellOpenAI.SpecificFunctionShellParam

Forces the model to call the shell tool when a tool call is required.

typeenumrequired

The tool to call. Always `shell`.

shell

file\_searchOpenAI.ToolChoiceFileSearch

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

file\_search

web\_search\_previewOpenAI.ToolChoiceWebSearchPreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview

computer\_use\_previewOpenAI.ToolChoiceComputerUsePreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use\_preview

web\_search\_preview\_2025\_03\_11OpenAI.ToolChoiceWebSearchPreview20250311

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview\_2025\_03\_11

image\_generationOpenAI.ToolChoiceImageGeneration

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

image\_generation

code\_interpreterOpenAI.ToolChoiceCodeInterpreter

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

code\_interpreter

computerOpenAI.ToolChoiceComputer

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer

computer\_useOpenAI.ToolChoiceComputerUse

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use

promptOpenAI.Prompt

Reference to a prompt template and its variables. [Learn more](https://developers.openai.com/api/docs/guides/text?api-mode=responses#version-prompts-in-code).

idstringrequired

The unique identifier of the prompt template to use.

versionstring | null

variablesOpenAI.ResponsePromptVariables | null

Optional map of values to substitute in for variables in your prompt. The substitution values can either be strings, or other Response input types like images or files.

[key: string]string | OpenAI.InputTextContent | OpenAI.InputImageContent | OpenAI.InputFileContent

 Any of the following: 

string

typeenumrequired

The type of the input item. Always `input_text`.

input\_text

textstringrequired

The text input to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_image`.

input\_image

image\_urlstring | null

file\_idstring | null

detailenumrequired

lowhighautooriginal

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_file`.

input\_file

file\_idstring | null

filenamestring

The name of the file to be sent to the model.

file\_datastring

The content of the file to be sent to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

file\_urlstring

The URL of the file to be sent to the model.

detailenum

autolowhigh

imageOpenAI.ResolvedImageOptions

context\_compressionenumrequired

enableddisabled

service\_tierenum

Specifies the processing type used for serving the request. - If set to 'auto', then the request will be processed with the service tier configured in the Project settings. Unless otherwise configured, the Project will use 'default'. - If set to 'default', then the request will be processed with the standard pricing and performance for the selected model. - If set to '[flex](https://developers.openai.com/api/docs/guides/flex-processing)', then the request will be processed with the Flex Processing service tier. - To opt-in to [Fast mode](https://developers.openai.com/api/docs/guides/fast-mode) at the request level, include the `service_tier=fast` or `service_tier=priority` parameter for Responses or Chat Completions. The response will show `service_tier=priority` regardless of if you specify `service_tier=fast` or `priority` in your request. - If set to 'ultrafast', then the request will be processed with the access-controlled Ultrafast Processing service tier. This tier is currently available for `gpt-5.6-sol`; a response served through it will show `service_tier=ultrafast`. - When not set, the default behavior is 'auto'. When the `service_tier` parameter is set, the response body will include the `service_tier` value based on the processing mode actually used to serve the request. This response value may be different from the value set in the parameter.

autodefaultflexscalepriorityfastultrafast

truncationenum

autodisabled

idstringrequired

Unique identifier for this Response.

objectenumrequired

The object type of this resource - always set to `response`.

response

statusenum

The status of the response generation. One of `completed`, `failed`, `in_progress`, `cancelled`, `queued`, or `incomplete`.

completedfailedin\_progresscancelledqueuedincomplete

access\_programsOpenAI.AccessProgramsBody | nullrequired

cyberenumrequired

standarddaybreak\_bluedaybreak\_red

created\_atintegerrequired

Unix timestamp (in seconds) of when this Response was created.

completed\_atinteger | null

errorOpenAI.ResponseError | nullrequired

An error object returned when the model fails to generate a Response.

typestring | null

The original error type, or null if it was not recorded.

paramstring | null

The request parameter associated with the error, or null if none was recorded.

codeenumrequired

The error code for the response.

server\_errorrate\_limit\_exceededinvalid\_promptdata\_residency\_mismatchbio\_policymisalignment\_policy\_violationvector\_store\_timeoutinvalid\_imageinvalid\_image\_formatinvalid\_base64\_imageinvalid\_image\_urlimage\_too\_largeimage\_too\_smallimage\_parse\_errorimage\_content\_policy\_violationinvalid\_image\_modeimage\_file\_too\_largeunsupported\_image\_media\_typeempty\_image\_filefailed\_to\_download\_imageimage\_file\_not\_found

messagestringrequired

A human-readable description of the error.

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

incomplete\_detailsOpenAI.ResponseIncompleteDetails | nullrequired

reasonenum

max\_output\_tokensmax\_messagescontent\_filtersteered

outputOpenAI.OutputItem[]required

An array of content items generated by the model. - The length and order of items in the `output` array is dependent on the model's response. - Rather than accessing the first item in the `output` array and assuming it's an `assistant` message with the content generated by the model, you might consider using the `output_text` property where supported in SDKs.

reasoningOpenAI.Reasoning | null

Configuration options for [reasoning models](https://developers.openai.com/api/docs/guides/reasoning).

modestring | enum

 Any of the following: 

string

enum

standardpro

effortstring | enum | null

Constrains effort on reasoning for reasoning models. Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max`. Reducing reasoning effort can result in faster responses and fewer tokens used on reasoning in a response. Not all reasoning models support every value. See the [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) for model-specific support.

 Any of the following: 

string

enum

noneminimallowmediumhighxhighmax

summaryenum

autoconcisedetailed

contextenum

autocurrent\_turnall\_turns

generate\_summaryenum

autoconcisedetailed

instructionsstring | OpenAI.InputItem[] | nullrequired

 Any of the following: 

string

OpenAI.InputItem[]

output\_textstring | null

usageOpenAI.ResponseUsage | null

Represents token usage details including input tokens, output tokens, a breakdown of output tokens, and the total tokens used.

input\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ResponseUsageInputTokensDetailsrequired

cached\_tokensintegerrequired

cache\_write\_tokensintegerrequired

cache\_write\_tokens\_detailsOpenAI.CacheWriteTokensDetails

ttl\_30m\_tokensintegerrequired

ttl\_12h\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ResponseUsageOutputTokensDetailsrequired

reasoning\_tokensintegerrequired

total\_tokensintegerrequired

tool\_usageOpenAI.ResponseToolUsage

Aggregated usage details for billable tools that ran while generating the response.

image\_genOpenAI.ImageGenToolUsagerequired

Token usage for image generation tool calls in a response.

input\_tokensintegerrequired

total\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ImageGenOutputTokensDetails

The output token details for the image generation.

image\_tokensintegerrequired

text\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ImageGenInputUsageDetailsrequired

The input tokens detailed information for the image generation.

text\_tokensintegerrequired

image\_tokensintegerrequired

cached\_tokensinteger

cached\_tokens\_detailsOpenAI.CachedUsageDetails

cached\_text\_tokensintegerrequired

cached\_image\_tokensintegerrequired

web\_searchOpenAI.WebSearchUsagerequired

Usage details for web search requests that ran while generating the response.

num\_requestsintegerrequired

prompt\_cache\_optionsOpenAI.PromptCacheOptions

The prompt-caching options that were applied to the response. Supported for `gpt-5.6` and later models.

ttlenumrequired

The minimum lifetime applied to each cache breakpoint.

30m12h

modeenumrequired

implicitexplicit

comparison\_response\_idstring | null

prompt\_cache\_diagnosticscache\_miss | cache\_hit | comparison\_response\_not\_found | unavailable

Prompt cache diagnostics requested for this response.

 One of the following: 

cache\_missOpenAI.PromptCacheMissDiagnosticsBody

typeenumrequired

cache\_miss

reasonenumrequired

model\_changedprompt\_cache\_key\_changedtools\_changedtext\_format\_changedreasoning\_effort\_changedverbosity\_changedcontext\_compactedinput\_changedservice\_tier\_changed

cache\_missed\_tokensintegerrequired

comparison\_reusable\_tokensinteger

cache\_hitOpenAI.PromptCacheHitDiagnosticsBody

typeenumrequired

cache\_hit

comparison\_response\_not\_foundOpenAI.PromptCacheComparisonResponseNotFoundDiagnosticsBody

typeenumrequired

comparison\_response\_not\_found

unavailableOpenAI.PromptCacheUnavailableDiagnosticsBody

typeenumrequired

unavailable

moderationOpenAI.Moderation | null

Moderation results or errors for the response input and output.

inputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

outputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

parallel\_tool\_callsbooleanrequired

Whether to allow the model to run tool calls in parallel.

conversationOpenAI.ResponseConversation | null

The conversation that this response belonged to. Input items and output items from this response were automatically added to this conversation.

idstringrequired

The unique ID of the conversation that this response was associated with.

max\_output\_tokensinteger | null

agent\_referenceAgentReference | nullrequired

The agent used for this response

typeenumrequired

agent\_reference

namestringrequired

The name of the agent.

versionstring

The version identifier of the agent.

model\_selection\_detailsModelSelectionDetails

Model selection metadata providing visibility into routing decisions.

model\_router\_detailsModelRouterDetailsrequired

Routing decision metadata from Model Router.

modestring | enumrequired

The routing mode used by Model Router for the request.

 Any of the following: 

string

enum

balancedcostquality

session\_affinitySessionAffinityDetails

Effective Model Router session affinity metadata for a request.

strategystring | enumrequired

Effective strategies reported for Model Router session affinity.

 Any of the following: 

string

enum

stickyadaptivenone

sourcestring | enum

Conversation identifier sources supported by Model Router session affinity.

 Any of the following: 

string

enum

session\_id\_payloadsession\_id\_headernot\_availablederived\_fingerprint

decisionstring | enum

Final outcomes reported for Model Router session affinity.

 Any of the following: 

string

enum

initializeretainswitch

routing\_traceRoutingTraceEntry[]required

Ordered trace of routing decisions. Contains one entry for Chat Completions, and may contain multiple entries for Responses API or agent scenarios where multiple inference turns occur.

content\_filtersContentFilterResult[]

The content filter evaluation results.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.output_item.added`.

response.output\_item.added

output\_indexintegerrequired

sequence\_numberintegerrequired

itemstructured\_outputs | workflow\_action | oauth\_consent\_request | bing\_grounding\_call | bing\_grounding\_call\_output | sharepoint\_grounding\_preview\_call | sharepoint\_grounding\_preview\_call\_output | azure\_ai\_search\_call | azure\_ai\_search\_call\_output | bing\_custom\_search\_preview\_call | bing\_custom\_search\_preview\_call\_output | openapi\_call | openapi\_call\_output | browser\_automation\_preview\_call | browser\_automation\_preview\_call\_output | fabric\_dataagent\_preview\_call | fabric\_dataagent\_preview\_call\_output | azure\_function\_call | azure\_function\_call\_output | a2a\_preview\_call | a2a\_preview\_call\_output | memory\_search\_call | memory\_command\_preview\_call | memory\_command\_preview\_call\_output | output\_message | file\_search\_call | function\_call | function\_call\_output | web\_search\_call | computer\_call | computer\_call\_output | reasoning | program | program\_output | tool\_search\_call | tool\_search\_output | additional\_tools | compaction | image\_generation\_call | code\_interpreter\_call | local\_shell\_call | local\_shell\_call\_output | shell\_call | shell\_call\_output | apply\_patch\_call | apply\_patch\_call\_output | mcp\_call | mcp\_list\_tools | mcp\_approval\_request | mcp\_approval\_response | custom\_tool\_call | custom\_tool\_call\_outputrequired

 One of the following: 

structured\_outputsStructuredOutputsOutputItem

typeenumrequired

structured\_outputs

outputStructuredOutputsOutputItemrequired

The structured output captured during the response.

workflow\_actionWorkflowActionOutputItem

typeenumrequired

workflow\_action

kindstringrequired

The kind of CSDL action (e.g., 'SetVariable', 'InvokeAzureAgent').

action\_idstringrequired

Unique identifier for the action.

parent\_action\_idstring

ID of the parent action if this is a nested action.

previous\_action\_idstring

ID of the previous action if this action follows another.

statusenumrequired

Status of the action (e.g., 'in\_progress', 'completed', 'failed', 'cancelled').

completedfailedin\_progresscancelled

oauth\_consent\_requestOAuthConsentRequestOutputItem

Request from the service for the user to perform OAuth consent.

idstringrequired

typeenumrequired

oauth\_consent\_request

consent\_linkstringrequired

The link the user can use to perform OAuth consent.

server\_labelstringrequired

The server label for the OAuth consent request.

bing\_grounding\_callBingGroundingToolCall

A Bing grounding tool call.

typeenumrequired

bing\_grounding\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

bing\_grounding\_call\_outputBingGroundingToolCallOutput

The output of a Bing grounding tool call.

typeenumrequired

bing\_grounding\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

sharepoint\_grounding\_preview\_callSharepointGroundingToolCall

A SharePoint grounding tool call.

typeenumrequired

sharepoint\_grounding\_preview\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

sharepoint\_grounding\_preview\_call\_outputSharepointGroundingToolCallOutput

The output of a SharePoint grounding tool call.

typeenumrequired

sharepoint\_grounding\_preview\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

azure\_ai\_search\_callAzureAISearchToolCall

A Foundry IQ (Azure AI Search) tool call.

typeenumrequired

azure\_ai\_search\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

azure\_ai\_search\_call\_outputAzureAISearchToolCallOutput

The output of a Foundry IQ (Azure AI Search) tool call.

typeenumrequired

azure\_ai\_search\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

bing\_custom\_search\_preview\_callBingCustomSearchToolCall

A Bing custom search tool call.

typeenumrequired

bing\_custom\_search\_preview\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

bing\_custom\_search\_preview\_call\_outputBingCustomSearchToolCallOutput

The output of a Bing custom search tool call.

typeenumrequired

bing\_custom\_search\_preview\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

openapi\_callOpenApiToolCall

An OpenAPI tool call.

typeenumrequired

openapi\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

namestringrequired

The name of the OpenAPI operation being called.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

openapi\_call\_outputOpenApiToolCallOutput

The output of an OpenAPI tool call.

typeenumrequired

openapi\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

namestringrequired

The name of the OpenAPI operation that was called.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

browser\_automation\_preview\_callBrowserAutomationToolCall

A browser automation tool call.

typeenumrequired

browser\_automation\_preview\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

browser\_automation\_preview\_call\_outputBrowserAutomationToolCallOutput

The output of a browser automation tool call.

typeenumrequired

browser\_automation\_preview\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

fabric\_dataagent\_preview\_callFabricDataAgentToolCall

A Fabric data agent tool call.

typeenumrequired

fabric\_dataagent\_preview\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

fabric\_dataagent\_preview\_call\_outputFabricDataAgentToolCallOutput

The output of a Fabric data agent tool call.

typeenumrequired

fabric\_dataagent\_preview\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

azure\_function\_callAzureFunctionToolCall

An Azure Function tool call.

typeenumrequired

azure\_function\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

namestringrequired

The name of the Azure Function being called.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

azure\_function\_call\_outputAzureFunctionToolCallOutput

The output of an Azure Function tool call.

typeenumrequired

azure\_function\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

namestringrequired

The name of the Azure Function that was called.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

a2a\_preview\_callA2AToolCall

An A2A (Agent-to-Agent) tool call.

typeenumrequired

a2a\_preview\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

namestringrequired

The name of the A2A agent card being called.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

a2a\_preview\_call\_outputA2AToolCallOutput

The output of an A2A (Agent-to-Agent) tool call.

typeenumrequired

a2a\_preview\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

namestringrequired

The name of the A2A agent card that was called.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

memory\_search\_callMemorySearchToolCall

A memory search tool call.

typeenumrequired

memory\_search\_call

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

memoriesMemoryItem[] | null

The results returned from the memory search.

memory\_command\_preview\_callMemoryCommandToolCall

A memory command tool call.

typeenumrequired

memory\_command\_preview\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool, including `action` (`remember` or `forget`) and `content`.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

memory\_command\_preview\_call\_outputMemoryCommandToolCallOutput

The output of a memory command tool call.

typeenumrequired

memory\_command\_preview\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

output\_messageOpenAI.OutputItemOutputMessage

An output message from the model.

idstringrequired

The unique ID of the output message.

typeenumrequired

The type of the output message. Always `message`.

output\_message

roleenumrequired

The role of the output message. Always `assistant`.

assistant

contentOpenAI.OutputMessageContent[]required

The content of the output message.

phaseenum

Labels an `assistant` message as intermediate commentary (`commentary`) or the final answer (`final_answer`). For models like `gpt-5.3-codex` and beyond, when sending follow-up requests, preserve and resend phase on all assistant messages — dropping it can degrade performance. Not used for user messages.

commentaryfinal\_answer

statusenumrequired

The status of the message input. One of `in_progress`, `completed`, or `incomplete`. Populated when input items are returned via API.

in\_progresscompletedincomplete

file\_search\_callOpenAI.OutputItemFileSearchToolCall

The results of a file search tool call. See the [file search guide](https://developers.openai.com/api/docs/guides/tools-file-search) for more information.

idstringrequired

The unique ID of the file search tool call.

typeenumrequired

The type of the file search tool call. Always `file_search_call`.

file\_search\_call

statusenumrequired

The status of the file search tool call. One of `in_progress`, `searching`, `incomplete` or `failed`,

in\_progresssearchingcompletedincompletefailed

queriesstring[]required

The queries used to search for files.

resultsOpenAI.FileSearchToolCallResults[] | null

function\_callOpenAI.OutputItemFunctionToolCall

A tool call to run a function. See the [function calling guide](https://developers.openai.com/api/docs/guides/function-calling) for more information.

idstringrequired

The unique ID of the function tool call.

typeenumrequired

The type of the function tool call. Always `function_call`.

function\_call

call\_idstringrequired

The unique ID of the function tool call generated by the model.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCaller

typeenumrequired

direct

programOpenAI.ProgramToolCallCaller

typeenumrequired

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

namespacestring

The namespace of the function to run.

namestringrequired

The name of the function to run.

argumentsstringrequired

A JSON string of the arguments to pass to the function.

statusenum

The status of the item. One of `in_progress`, `completed`, or `incomplete`. Populated when items are returned via API.

in\_progresscompletedincomplete

asyncboolean

Whether the function tool call runs asynchronously.

function\_call\_outputOpenAI.OutputItemFunctionToolCallOutput

The output of a function tool call.

idstringrequired

The unique ID of the function tool call output. Populated when this item is returned via API.

typeenumrequired

The type of the function tool call output. Always `function_call_output`.

function\_call\_output

call\_idstring

The unique ID of the function tool call generated by the model.

namestring

The name of the tool that produced the output.

namespacestring

The namespace of the tool that produced the output.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCallerParam

typeenumrequired

The caller type. Always `direct`.

direct

programOpenAI.ProgramToolCallCallerParam

typeenumrequired

The caller type. Always `program`.

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

outputstring | OpenAI.FunctionAndCustomToolCallOutput[]required

The output from the function call generated by your code. Can be a string or an list of output content.

 One of the following: 

string

OpenAI.FunctionAndCustomToolCallOutput[]

statusenum

The status of the item. One of `in_progress`, `completed`, or `incomplete`. Populated when items are returned via API.

in\_progresscompletedincomplete

web\_search\_callOpenAI.OutputItemWebSearchToolCall

The results of a web search tool call. See the [web search guide](https://developers.openai.com/api/docs/guides/tools-web-search) for more information.

idstringrequired

The unique ID of the web search tool call.

typeenumrequired

The type of the web search tool call. Always `web_search_call`.

web\_search\_call

statusenumrequired

in\_progresssearchingcompletedfailedincomplete

actionOpenAI.WebSearchActionSearch | OpenAI.WebSearchActionOpenPage | OpenAI.WebSearchActionFind

An object describing the specific action taken in this web search call. Includes details on how the model used the web (search, open\_page, find\_in\_page).

 One of the following: 

typeenumrequired

The action type.

search

querystring

The search query.

queriesstring[]

The search queries.

sourcesOpenAI.WebSearchActionSearchSources[]

The sources used in the search.

typeenumrequired

The action type.

open\_page

urlstring | null

The URL opened by the model.

typeenumrequired

The action type.

find\_in\_page

urlstring | null

The URL of the page searched for the pattern, when available.

patternstringrequired

The pattern or text to search for within the page.

computer\_callOpenAI.OutputItemComputerToolCall

A tool call to a computer use tool. See the [computer use guide](https://developers.openai.com/api/docs/guides/tools-computer-use) for more information.

typeenumrequired

The type of the computer call. Always `computer_call`.

computer\_call

idstringrequired

The unique ID of the computer call.

call\_idstringrequired

An identifier used when responding to the tool call with output.

actionclick | double\_click | drag | keypress | move | screenshot | scroll | type | wait

 One of the following: 

clickOpenAI.ClickParam

A click action.

typeenumrequired

Specifies the event type. For a click action, this property is always `click`.

click

buttonenumrequired

leftrightwheelbackforward

xintegerrequired

yintegerrequired

keysstring[] | null

double\_clickOpenAI.DoubleClickAction

A double click action.

typeenumrequired

Specifies the event type. For a double click action, this property is always set to `double_click`.

double\_click

xintegerrequired

yintegerrequired

keysstring[] | nullrequired

dragOpenAI.DragParam

A drag action.

typeenumrequired

Specifies the event type. For a drag action, this property is always set to `drag`.

drag

pathOpenAI.CoordParam[]required

An array of coordinates representing the path of the drag action. Coordinates will appear as an array of objects, eg `[ { x: 100, y: 200 }, { x: 200, y: 300 } ]`

keysstring[] | null

keypressOpenAI.KeyPressAction

A collection of keypresses the model would like to perform.

typeenumrequired

Specifies the event type. For a keypress action, this property is always set to `keypress`.

keypress

keysstring[]required

The combination of keys the model is requesting to be pressed. This is an array of strings, each representing a key.

moveOpenAI.MoveParam

A mouse move action.

typeenumrequired

Specifies the event type. For a move action, this property is always set to `move`.

move

xintegerrequired

yintegerrequired

keysstring[] | null

screenshotOpenAI.ScreenshotParam

A screenshot action.

typeenumrequired

Specifies the event type. For a screenshot action, this property is always set to `screenshot`.

screenshot

scrollOpenAI.ScrollParam

A scroll action.

typeenumrequired

Specifies the event type. For a scroll action, this property is always set to `scroll`.

scroll

xintegerrequired

yintegerrequired

scroll\_xintegerrequired

scroll\_yintegerrequired

keysstring[] | null

typeOpenAI.TypeParam

An action to type in text.

typeenumrequired

Specifies the event type. For a type action, this property is always set to `type`.

type

textstringrequired

The text to type.

waitOpenAI.WaitParam

A wait action.

typeenumrequired

Specifies the event type. For a wait action, this property is always set to `wait`.

wait

actionsOpenAI.ComputerAction[]

Flattened batched actions for `computer_use`. Each action includes an `type` discriminator and action-specific fields.

pending\_safety\_checksOpenAI.ComputerCallSafetyCheckParam[]required

The pending safety checks for the computer call.

statusenumrequired

The status of the item. One of `in_progress`, `completed`, or `incomplete`. Populated when items are returned via API.

in\_progresscompletedincomplete

computer\_call\_outputOpenAI.OutputItemComputerToolCallOutput

The output of a computer tool call.

typeenumrequired

The type of the computer tool call output. Always `computer_call_output`.

computer\_call\_output

idstringrequired

The ID of the computer tool call output.

call\_idstringrequired

The ID of the computer tool call that produced the output.

acknowledged\_safety\_checksOpenAI.ComputerCallSafetyCheckParam[]

The safety checks reported by the API that have been acknowledged by the developer.

outputOpenAI.ComputerScreenshotImagerequired

A computer screenshot image used with the computer use tool.

typeenumrequired

Specifies the event type. For a computer screenshot, this property is always set to `computer_screenshot`.

computer\_screenshot

image\_urlstring

The URL of the screenshot image.

file\_idstring

The identifier of an uploaded file that contains the screenshot.

statusenum

The status of the message input. One of `in_progress`, `completed`, or `incomplete`. Populated when input items are returned via API.

in\_progresscompletedincomplete

reasoningOpenAI.OutputItemReasoningItem

A description of the chain of thought used by a reasoning model while generating a response. Be sure to include these items in your `input` to the Responses API for subsequent turns of a conversation if you are manually [managing context](https://developers.openai.com/api/docs/guides/conversation-state).

typeenumrequired

The type of the object. Always `reasoning`.

reasoning

idstringrequired

The unique identifier of the reasoning content.

encrypted\_contentstring | null

summaryOpenAI.SummaryTextContent[]required

Reasoning summary content.

contentOpenAI.ReasoningTextContent[]

Reasoning text content.

statusenum

The status of the item. One of `in_progress`, `completed`, or `incomplete`. Populated when items are returned via API.

in\_progresscompletedincomplete

programOpenAI.OutputItemProgram

typeenumrequired

The type of the item. Always `program`.

program

idstringrequired

The unique ID of the program item.

call\_idstringrequired

The stable call ID of the program item.

codestringrequired

The JavaScript source executed by programmatic tool calling.

fingerprintstringrequired

Opaque program replay fingerprint that must be round-tripped.

program\_outputOpenAI.OutputItemProgramOutput

typeenumrequired

The type of the item. Always `program_output`.

program\_output

idstringrequired

The unique ID of the program output item.

call\_idstringrequired

The call ID of the program item.

resultstringrequired

The result produced by the program item.

statusenumrequired

completedincomplete

tool\_search\_callOpenAI.OutputItemToolSearchCall

typeenumrequired

The type of the item. Always `tool_search_call`.

tool\_search\_call

idstringrequired

The unique ID of the tool search call item.

call\_idstring | nullrequired

executionenumrequired

serverclient

argumentsOpenAI.OutputItemToolSearchCallrequired

Arguments used for the tool search call.

statusenumrequired

in\_progresscompletedincomplete

created\_bystring

The identifier of the actor that created the item.

tool\_search\_outputOpenAI.OutputItemToolSearchOutput

typeenumrequired

The type of the item. Always `tool_search_output`.

tool\_search\_output

idstringrequired

The unique ID of the tool search output item.

call\_idstring | nullrequired

executionenumrequired

serverclient

toolsOpenAI.Tool[]required

The loaded tool definitions returned by tool search.

statusenumrequired

in\_progresscompletedincomplete

created\_bystring

The identifier of the actor that created the item.

additional\_toolsOpenAI.OutputItemAdditionalTools

typeenumrequired

The type of the item. Always `additional_tools`.

additional\_tools

idstringrequired

The unique ID of the additional tools item.

roleenumrequired

unknownuserassistantsystemcriticdiscriminatordevelopertool

toolsOpenAI.Tool[]required

The additional tool definitions made available at this item.

compactionOpenAI.OutputItemCompactionBody

A compaction item generated by the [`v1/responses/compact` API](https://developers.openai.com/api/reference/resources/responses/methods/compact).

typeenumrequired

The type of the item. Always `compaction`.

compaction

idstringrequired

The unique ID of the compaction item.

encrypted\_contentstringrequired

The encrypted content that was produced by compaction.

created\_bystring

The identifier of the actor that created the item.

image\_generation\_callOpenAI.OutputItemImageGenToolCall

An image generation request made by the model.

typeenumrequired

The type of the image generation call. Always `image_generation_call`.

image\_generation\_call

idstringrequired

The unique ID of the image generation call.

statusenumrequired

The status of the image generation call.

in\_progresscompletedgeneratingfailed

resultstring | nullrequired

errorOpenAI.ImageGenToolCallError

codestring | nullrequired

typestringrequired

The error type.

messagestringrequired

A description of the error.

paramstring | nullrequired

moderation\_detailsOpenAI.ImageGenToolCallModerationDetails

moderation\_stageenumrequired

The stage where moderation blocked the image generation call.

inputoutputunknown

categoriesstring[]required

Public moderation categories. New category values may be added over time.

sizestring | enum | null

 Any of the following: 

string

enum

1024x10241024x15361536x1024

qualityenum

lowmediumhighxhighmaxauto

actionenum

generateeditauto

backgroundenum

transparentopaqueauto

output\_formatenum

pngwebpjpeggifsvg

svg\_usageOpenAI.SvgUsage

modelstringrequired

input\_tokensintegerrequired

output\_tokensintegerrequired

total\_tokensintegerrequired

reasoning\_tokensintegerrequired

revised\_promptstring | null

code\_interpreter\_callOpenAI.OutputItemCodeInterpreterToolCall

A tool call to run code.

typeenumrequired

The type of the code interpreter tool call. Always `code_interpreter_call`.

code\_interpreter\_call

idstringrequired

The unique ID of the code interpreter tool call.

statusenumrequired

The status of the code interpreter tool call. Valid values are `in_progress`, `completed`, `incomplete`, `interpreting`, and `failed`.

in\_progresscompletedincompleteinterpretingfailed

container\_idstringrequired

The ID of the container used to run the code.

codestring | nullrequired

outputs(OpenAI.CodeInterpreterOutputLogs | OpenAI.CodeInterpreterOutputImage)[] | nullrequired

local\_shell\_callOpenAI.OutputItemLocalShellToolCall

A tool call to run a command on the local shell.

typeenumrequired

The type of the local shell call. Always `local_shell_call`.

local\_shell\_call

idstringrequired

The unique ID of the local shell call.

call\_idstringrequired

The unique ID of the local shell tool call generated by the model.

actionOpenAI.LocalShellExecActionrequired

Execute a shell command on the server.

typeenumrequired

The type of the local shell action. Always `exec`.

exec

commandstring[]required

The command to run.

timeout\_msinteger | null

working\_directorystring | null

envobjectrequired

Environment variables to set for the command.

[key: string]string

userstring | null

statusenumrequired

The status of the local shell call.

in\_progresscompletedincomplete

local\_shell\_call\_outputOpenAI.OutputItemLocalShellToolCallOutput

The output of a local shell tool call.

typeenumrequired

The type of the local shell tool call output. Always `local_shell_call_output`.

local\_shell\_call\_output

idstringrequired

The unique ID of the local shell tool call generated by the model.

outputstringrequired

A JSON string of the output of the local shell tool call.

statusenum

in\_progresscompletedincomplete

shell\_callOpenAI.OutputItemFunctionShellCall

A tool call that executes one or more shell commands in a managed environment.

typeenumrequired

The type of the item. Always `shell_call`.

shell\_call

idstringrequired

The unique ID of the shell tool call. Populated when this item is returned via API.

call\_idstringrequired

The unique ID of the shell tool call generated by the model.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCaller

typeenumrequired

direct

programOpenAI.ProgramToolCallCaller

typeenumrequired

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

actionOpenAI.FunctionShellActionrequired

Execute a shell command.

commandsstring[]required

timeout\_msinteger | nullrequired

max\_output\_lengthinteger | nullrequired

statusenumrequired

in\_progresscompletedincomplete

environmentlocal | container\_reference | nullrequired

 One of the following: 

localOpenAI.LocalEnvironmentResource

Represents the use of a local environment to perform shell actions.

typeenumrequired

The environment type. Always `local`.

local

container\_referenceOpenAI.ContainerReferenceResource

Represents a container created with /v1/containers.

typeenumrequired

The environment type. Always `container_reference`.

container\_reference

container\_idstringrequired

created\_bystring

The ID of the entity that created this tool call.

shell\_call\_outputOpenAI.OutputItemFunctionShellCallOutput

The output of a shell tool call that was emitted.

typeenumrequired

The type of the shell call output. Always `shell_call_output`.

shell\_call\_output

idstringrequired

The unique ID of the shell call output. Populated when this item is returned via API.

call\_idstringrequired

The unique ID of the shell tool call generated by the model.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCaller

typeenumrequired

direct

programOpenAI.ProgramToolCallCaller

typeenumrequired

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

statusenumrequired

in\_progresscompletedincomplete

outputOpenAI.FunctionShellCallOutputContent[]required

An array of shell call output contents

max\_output\_lengthinteger | nullrequired

created\_bystring

The identifier of the actor that created the item.

apply\_patch\_callOpenAI.OutputItemApplyPatchToolCall

A tool call that applies file diffs by creating, deleting, or updating files.

typeenumrequired

The type of the item. Always `apply_patch_call`.

apply\_patch\_call

idstringrequired

The unique ID of the apply patch tool call. Populated when this item is returned via API.

call\_idstringrequired

The unique ID of the apply patch tool call generated by the model.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCaller

typeenumrequired

direct

programOpenAI.ProgramToolCallCaller

typeenumrequired

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

statusenumrequired

in\_progresscompleted

operationcreate\_file | delete\_file | update\_filerequired

One of the create\_file, delete\_file, or update\_file operations applied via apply\_patch.

 One of the following: 

create\_fileOpenAI.ApplyPatchCreateFileOperation

Instruction describing how to create a file via the apply\_patch tool.

typeenumrequired

Create a new file with the provided diff.

create\_file

pathstringrequired

Path of the file to create.

diffstringrequired

Diff to apply.

delete\_fileOpenAI.ApplyPatchDeleteFileOperation

Instruction describing how to delete a file via the apply\_patch tool.

typeenumrequired

Delete the specified file.

delete\_file

pathstringrequired

Path of the file to delete.

update\_fileOpenAI.ApplyPatchUpdateFileOperation

Instruction describing how to update a file via the apply\_patch tool.

typeenumrequired

Update an existing file with the provided diff.

update\_file

pathstringrequired

Path of the file to update.

diffstringrequired

Diff to apply.

created\_bystring

The ID of the entity that created this tool call.

apply\_patch\_call\_outputOpenAI.OutputItemApplyPatchToolCallOutput

The output emitted by an apply patch tool call.

typeenumrequired

The type of the item. Always `apply_patch_call_output`.

apply\_patch\_call\_output

idstringrequired

The unique ID of the apply patch tool call output. Populated when this item is returned via API.

call\_idstringrequired

The unique ID of the apply patch tool call generated by the model.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCaller

typeenumrequired

direct

programOpenAI.ProgramToolCallCaller

typeenumrequired

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

statusenumrequired

completedfailed

outputstring | null

created\_bystring

The ID of the entity that created this tool call output.

mcp\_callOpenAI.OutputItemMcpToolCall

An invocation of a tool on an MCP server.

typeenumrequired

The type of the item. Always `mcp_call`.

mcp\_call

idstringrequired

The unique ID of the tool call.

server\_labelstringrequired

The label of the MCP server running the tool.

namestringrequired

The name of the tool that was run.

argumentsstringrequired

A JSON string of the arguments passed to the tool.

outputstring | null

errorobject

The error from the tool call, if any.

statusenum

in\_progresscompletedincompletecallingfailed

approval\_request\_idstring | null

mcp\_list\_toolsOpenAI.OutputItemMcpListTools

A list of tools available on an MCP server.

typeenumrequired

The type of the item. Always `mcp_list_tools`.

mcp\_list\_tools

idstringrequired

The unique ID of the list.

server\_labelstringrequired

The label of the MCP server.

toolsOpenAI.MCPListToolsTool[]required

The tools available on the server.

errorprotocol\_error | tool\_execution\_error | http\_error

 One of the following: 

protocol\_errorOpenAI.RealtimeMCPProtocolError

typeenumrequired

protocol\_error

codeintegerrequired

messagestringrequired

tool\_execution\_errorOpenAI.RealtimeMCPToolExecutionError

typeenumrequired

tool\_execution\_error

messagestringrequired

http\_errorOpenAI.RealtimeMCPHTTPError

typeenumrequired

http\_error

codeintegerrequired

messagestringrequired

mcp\_approval\_requestOpenAI.OutputItemMcpApprovalRequest

A request for human approval of a tool invocation.

typeenumrequired

The type of the item. Always `mcp_approval_request`.

mcp\_approval\_request

idstringrequired

The unique ID of the approval request.

server\_labelstringrequired

The label of the MCP server making the request.

namestringrequired

The name of the tool to run.

argumentsstringrequired

A JSON string of arguments for the tool.

mcp\_approval\_responseOpenAI.OutputItemMcpApprovalResponseResource

A response to an MCP approval request.

typeenumrequired

The type of the item. Always `mcp_approval_response`.

mcp\_approval\_response

idstringrequired

The unique ID of the approval response

approval\_request\_idstringrequired

The ID of the approval request being answered.

approvebooleanrequired

Whether the request was approved.

reasonstring | null

custom\_tool\_callOpenAI.OutputItemCustomToolCallResource

typeenumrequired

The type of the custom tool call. Always `custom_tool_call`.

custom\_tool\_call

idstring

The unique ID of the custom tool call in the OpenAI platform.

call\_idstringrequired

An identifier used to map this custom tool call to a tool call output.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCaller

typeenumrequired

direct

programOpenAI.ProgramToolCallCaller

typeenumrequired

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

namespacestring

The namespace of the custom tool being called.

namestringrequired

The name of the custom tool being called.

inputstringrequired

The input for the custom tool call generated by the model.

asyncboolean

Whether the custom tool call runs asynchronously.

statusenumrequired

in\_progresscompletedincomplete

created\_bystring

The identifier of the actor that created the item.

custom\_tool\_call\_outputOpenAI.OutputItemCustomToolCallOutputResource

typeenumrequired

The type of the custom tool call output. Always `custom_tool_call_output`.

custom\_tool\_call\_output

idstring

The unique ID of the custom tool call output in the OpenAI platform.

call\_idstringrequired

The call ID, used to map this custom tool call output to a custom tool call.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCallerParam

typeenumrequired

The caller type. Always `direct`.

direct

programOpenAI.ProgramToolCallCallerParam

typeenumrequired

The caller type. Always `program`.

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

outputstring | OpenAI.FunctionAndCustomToolCallOutput[]required

The output from the custom tool call generated by your code. Can be a string or an list of output content.

 One of the following: 

string

OpenAI.FunctionAndCustomToolCallOutput[]

statusenumrequired

in\_progresscompletedincomplete

created\_bystring

The identifier of the actor that created the item.

typeenumrequired

The type of the event. Always `response.reasoning_summary_part.added`.

response.reasoning\_summary\_part.added

item\_idstringrequired

The ID of the item this summary part is associated with.

output\_indexintegerrequired

summary\_indexintegerrequired

sequence\_numberintegerrequired

partOpenAI.ResponseReasoningSummaryPartAddedEventPartrequired

typeenumrequired

summary\_text

textstringrequired

typeenumrequired

The type of the event. Always `response.reasoning_summary_text.delta`.

response.reasoning\_summary\_text.delta

item\_idstringrequired

The ID of the item this summary text delta is associated with.

output\_indexintegerrequired

summary\_indexintegerrequired

deltastringrequired

The text delta that was added to the summary.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.reasoning_text.delta`.

response.reasoning\_text.delta

item\_idstringrequired

The ID of the item this reasoning text delta is associated with.

output\_indexintegerrequired

content\_indexintegerrequired

deltastringrequired

The text delta that was added to the reasoning content.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.refusal.delta`.

response.refusal.delta

item\_idstringrequired

The ID of the output item that the refusal text is added to.

output\_indexintegerrequired

content\_indexintegerrequired

deltastringrequired

The refusal text that is added.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.output_text.delta`.

response.output\_text.delta

item\_idstringrequired

The ID of the output item that the text delta was added to.

output\_indexintegerrequired

content\_indexintegerrequired

deltastringrequired

The text delta that was added.

sequence\_numberintegerrequired

logprobsOpenAI.ResponseLogProb[]required

The log probabilities of the tokens in the delta.

typeenumrequired

The type of the event. Always `response.web_search_call.in_progress`.

response.web\_search\_call.in\_progress

output\_indexintegerrequired

item\_idstringrequired

Unique ID for the output item associated with the web search call.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.web_search_call.searching`.

response.web\_search\_call.searching

output\_indexintegerrequired

item\_idstringrequired

Unique ID for the output item associated with the web search call.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always 'response.image\_generation\_call.generating'.

response.image\_generation\_call.generating

output\_indexintegerrequired

item\_idstringrequired

The unique identifier of the image generation item being processed.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always 'response.image\_generation\_call.in\_progress'.

response.image\_generation\_call.in\_progress

output\_indexintegerrequired

item\_idstringrequired

The unique identifier of the image generation item being processed.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always 'response.image\_generation\_call.partial\_image'.

response.image\_generation\_call.partial\_image

output\_indexintegerrequired

item\_idstringrequired

The unique identifier of the image generation item being processed.

sequence\_numberintegerrequired

partial\_image\_indexintegerrequired

partial\_image\_b64stringrequired

Base64-encoded partial image data, suitable for rendering as an image.

sizestring

The image size that was used.

qualitystring

The image quality that was used.

backgroundstring

The background setting that was used.

output\_formatstring

The output format that was used.

typeenumrequired

The type of the event. Always 'response.mcp\_call\_arguments.delta'.

response.mcp\_call\_arguments.delta

output\_indexintegerrequired

item\_idstringrequired

The unique identifier of the MCP tool call item being processed.

deltastringrequired

A JSON string containing the partial update to the arguments for the MCP tool call.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always 'response.mcp\_call.failed'.

response.mcp\_call.failed

item\_idstringrequired

The ID of the MCP tool call item that failed.

output\_indexintegerrequired

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always 'response.mcp\_call.in\_progress'.

response.mcp\_call.in\_progress

sequence\_numberintegerrequired

output\_indexintegerrequired

item\_idstringrequired

The unique identifier of the MCP tool call item being processed.

typeenumrequired

The type of the event. Always 'response.mcp\_list\_tools.failed'.

response.mcp\_list\_tools.failed

item\_idstringrequired

The ID of the MCP tool call item that failed.

output\_indexintegerrequired

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always 'response.mcp\_list\_tools.in\_progress'.

response.mcp\_list\_tools.in\_progress

item\_idstringrequired

The ID of the MCP tool call item that is being processed.

output\_indexintegerrequired

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always 'response.output\_text.annotation.added'.

response.output\_text.annotation.added

item\_idstringrequired

The unique identifier of the item to which the annotation is being added.

output\_indexintegerrequired

content\_indexintegerrequired

annotation\_indexintegerrequired

sequence\_numberintegerrequired

annotationfile\_citation | url\_citation | container\_file\_citation | file\_pathrequired

An annotation that applies to a span of output text.

 One of the following: 

file\_citationOpenAI.FileCitationBody

A citation to a file.

typeenumrequired

The type of the file citation. Always `file_citation`.

file\_citation

file\_idstringrequired

The ID of the file.

indexintegerrequired

filenamestringrequired

The filename of the file cited.

url\_citationOpenAI.UrlCitationBody

A citation for a web resource used to generate a model response.

typeenumrequired

The type of the URL citation. Always `url_citation`.

url\_citation

urlstringrequired

The URL of the web resource.

start\_indexintegerrequired

end\_indexintegerrequired

titlestringrequired

The title of the web resource.

container\_file\_citationOpenAI.ContainerFileCitationBody

A citation for a container file used to generate a model response.

typeenumrequired

The type of the container file citation. Always `container_file_citation`.

container\_file\_citation

container\_idstringrequired

The ID of the container file.

file\_idstringrequired

The ID of the file.

start\_indexintegerrequired

end\_indexintegerrequired

filenamestringrequired

The filename of the container file cited.

file\_pathOpenAI.FilePath

A path to a file.

typeenumrequired

The type of the file path. Always `file_path`.

file\_path

file\_idstringrequired

The ID of the file.

indexintegerrequired

typeenumrequired

The type of the event. Always 'response.queued'.

response.queued

responseOpenAI.Responserequired

metadataOpenAI.Metadata | null

Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

[key: string]string

top\_logprobsinteger | null

temperaturenumber | null

top\_pnumber | null

userstring | null

This field is being replaced by `safety_identifier` and `prompt_cache_key`. Use `prompt_cache_key` instead to maintain caching optimizations. A stable identifier for your end-users. Used to boost cache hit rates by better bucketing similar requests and to help OpenAI detect and prevent abuse. [Learn more](https://developers.openai.com/api/docs/guides/safety-best-practices#implement-safety-identifiers).

safety\_identifierstring | null

prompt\_cache\_keystring | null

prompt\_cache\_retentionenum

in\_memory24h

previous\_response\_idstring | null

modelstring

The model deployment to use for the creation of this response.

backgroundboolean | null

max\_tool\_callsinteger | null

textOpenAI.ResponseTextParam

Configuration options for a text response from the model. Can be plain text or structured JSON data. Learn more: - [Text inputs and outputs](https://developers.openai.com/api/docs/guides/text) - [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)

formatjson\_schema | text | json\_object

An object specifying the format that the model must output. Configuring `{ "type": "json_schema" }` enables Structured Outputs, which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs). The default format is `{ "type": "text" }` with no additional options. *Not recommended for gpt-4o and newer models:*\* Setting to `{ "type": "json_object" }` enables the older JSON mode, which ensures the message the model generates is valid JSON. Using `json_schema` is preferred for models that support it.

 One of the following: 

json\_schemaOpenAI.TextResponseFormatJsonSchema

JSON Schema response format. Used to generate structured JSON responses. Learn more about [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs).

typeenumrequired

The type of response format being defined. Always `json_schema`.

json\_schema

descriptionstring

A description of what the response format is for, used by the model to determine how to respond in the format.

namestringrequired

The name of the response format. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64.

schemaOpenAI.ResponseFormatJsonSchemaSchemarequired

The schema for the response format, described as a JSON Schema object. Learn how to build JSON schemas [here](https://json-schema.org/).

strictboolean | null

textOpenAI.TextResponseFormatConfigurationResponseFormatText

Default response format. Used to generate text responses.

typeenumrequired

The type of response format being defined. Always `text`.

text

json\_objectOpenAI.TextResponseFormatConfigurationResponseFormatJsonObject

JSON object response format. An older method of generating JSON responses. Using `json_schema` is recommended for models that support it. Note that the model will not generate JSON without a system or user message instructing it to do so.

typeenumrequired

The type of response format being defined. Always `json_object`.

json\_object

verbosityenum

Constrains the verbosity of the model's response. Lower values will result in more concise responses, while higher values will result in more verbose responses. Currently supported values are `low`, `medium`, and `high`. The default is `medium`.

lowmediumhigh

toolsOpenAI.Tool[]

An array of tools the model may call while generating a response. You can specify which tool to use by setting the `tool_choice` parameter. We support the following categories of tools: - **Built-in tools**: Tools that are provided by OpenAI that extend the model's capabilities, like [web search](https://developers.openai.com/api/docs/guides/tools-web-search) or [file search](https://developers.openai.com/api/docs/guides/tools-file-search). Learn more about [built-in tools](https://developers.openai.com/api/docs/guides/tools). - **MCP Tools**: Integrations with third-party systems via custom MCP servers or predefined connectors such as Google Drive and SharePoint. Learn more about [MCP Tools](https://developers.openai.com/api/docs/guides/tools-connectors-mcp). - **Function calls (custom tools)**: Functions that are defined by you, enabling the model to call your own code with strongly typed arguments and outputs. Learn more about [function calling](https://developers.openai.com/api/docs/guides/function-calling). You can also use custom tools to call your own code.

tool\_choiceenum | OpenAI.ToolChoiceParam

 One of the following: 

enum

Controls which (if any) tool is called by the model. `none` means the model will not call any tool and instead generates a message. `auto` means the model can pick between generating a message or calling one or more tools. `required` means the model must call one or more tools.

noneautorequired

 One of the following: 

functionOpenAI.ToolChoiceFunction

Use this option to force the model to call a specific function.

typeenumrequired

For function calling, the type is always `function`.

function

namestringrequired

The name of the function to call.

mcpOpenAI.ToolChoiceMCP

Use this option to force the model to call a specific tool on a remote MCP server.

typeenumrequired

For MCP tools, the type is always `mcp`.

mcp

server\_labelstringrequired

The label of the MCP server to use.

namestring | null

allowed\_toolsOpenAI.ToolChoiceAllowed

Constrains the tools available to the model to a pre-defined set.

typeenumrequired

Allowed tool configuration type. Always `allowed_tools`.

allowed\_tools

modeenumrequired

Constrains the tools available to the model to a pre-defined set. `auto` allows the model to pick from among the allowed tools and generate a message. `required` requires the model to call one or more of the allowed tools.

autorequired

toolsobject[]required

A list of tool definitions that the model should be allowed to call. For the Responses API, the list of tool definitions might look like: `json [ { "type": "function", "name": "get_weather" }, { "type": "mcp", "server_label": "deepwiki" }, { "type": "image_generation" } ] `

customOpenAI.ToolChoiceCustom

Use this option to force the model to call a specific custom tool.

typeenumrequired

For custom tool calling, the type is always `custom`.

custom

namestringrequired

The name of the custom tool to call.

programmatic\_tool\_callingOpenAI.SpecificProgrammaticToolCallingParam

typeenumrequired

The tool to call. Always `programmatic_tool_calling`.

programmatic\_tool\_calling

apply\_patchOpenAI.SpecificApplyPatchParam

Forces the model to call the apply\_patch tool when executing a tool call.

typeenumrequired

The tool to call. Always `apply_patch`.

apply\_patch

shellOpenAI.SpecificFunctionShellParam

Forces the model to call the shell tool when a tool call is required.

typeenumrequired

The tool to call. Always `shell`.

shell

file\_searchOpenAI.ToolChoiceFileSearch

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

file\_search

web\_search\_previewOpenAI.ToolChoiceWebSearchPreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview

computer\_use\_previewOpenAI.ToolChoiceComputerUsePreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use\_preview

web\_search\_preview\_2025\_03\_11OpenAI.ToolChoiceWebSearchPreview20250311

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview\_2025\_03\_11

image\_generationOpenAI.ToolChoiceImageGeneration

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

image\_generation

code\_interpreterOpenAI.ToolChoiceCodeInterpreter

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

code\_interpreter

computerOpenAI.ToolChoiceComputer

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer

computer\_useOpenAI.ToolChoiceComputerUse

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use

promptOpenAI.Prompt

Reference to a prompt template and its variables. [Learn more](https://developers.openai.com/api/docs/guides/text?api-mode=responses#version-prompts-in-code).

idstringrequired

The unique identifier of the prompt template to use.

versionstring | null

variablesOpenAI.ResponsePromptVariables | null

Optional map of values to substitute in for variables in your prompt. The substitution values can either be strings, or other Response input types like images or files.

[key: string]string | OpenAI.InputTextContent | OpenAI.InputImageContent | OpenAI.InputFileContent

 Any of the following: 

string

typeenumrequired

The type of the input item. Always `input_text`.

input\_text

textstringrequired

The text input to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_image`.

input\_image

image\_urlstring | null

file\_idstring | null

detailenumrequired

lowhighautooriginal

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_file`.

input\_file

file\_idstring | null

filenamestring

The name of the file to be sent to the model.

file\_datastring

The content of the file to be sent to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

file\_urlstring

The URL of the file to be sent to the model.

detailenum

autolowhigh

imageOpenAI.ResolvedImageOptions

context\_compressionenumrequired

enableddisabled

service\_tierenum

Specifies the processing type used for serving the request. - If set to 'auto', then the request will be processed with the service tier configured in the Project settings. Unless otherwise configured, the Project will use 'default'. - If set to 'default', then the request will be processed with the standard pricing and performance for the selected model. - If set to '[flex](https://developers.openai.com/api/docs/guides/flex-processing)', then the request will be processed with the Flex Processing service tier. - To opt-in to [Fast mode](https://developers.openai.com/api/docs/guides/fast-mode) at the request level, include the `service_tier=fast` or `service_tier=priority` parameter for Responses or Chat Completions. The response will show `service_tier=priority` regardless of if you specify `service_tier=fast` or `priority` in your request. - If set to 'ultrafast', then the request will be processed with the access-controlled Ultrafast Processing service tier. This tier is currently available for `gpt-5.6-sol`; a response served through it will show `service_tier=ultrafast`. - When not set, the default behavior is 'auto'. When the `service_tier` parameter is set, the response body will include the `service_tier` value based on the processing mode actually used to serve the request. This response value may be different from the value set in the parameter.

autodefaultflexscalepriorityfastultrafast

truncationenum

autodisabled

idstringrequired

Unique identifier for this Response.

objectenumrequired

The object type of this resource - always set to `response`.

response

statusenum

The status of the response generation. One of `completed`, `failed`, `in_progress`, `cancelled`, `queued`, or `incomplete`.

completedfailedin\_progresscancelledqueuedincomplete

access\_programsOpenAI.AccessProgramsBody | nullrequired

cyberenumrequired

standarddaybreak\_bluedaybreak\_red

created\_atintegerrequired

Unix timestamp (in seconds) of when this Response was created.

completed\_atinteger | null

errorOpenAI.ResponseError | nullrequired

An error object returned when the model fails to generate a Response.

typestring | null

The original error type, or null if it was not recorded.

paramstring | null

The request parameter associated with the error, or null if none was recorded.

codeenumrequired

The error code for the response.

server\_errorrate\_limit\_exceededinvalid\_promptdata\_residency\_mismatchbio\_policymisalignment\_policy\_violationvector\_store\_timeoutinvalid\_imageinvalid\_image\_formatinvalid\_base64\_imageinvalid\_image\_urlimage\_too\_largeimage\_too\_smallimage\_parse\_errorimage\_content\_policy\_violationinvalid\_image\_modeimage\_file\_too\_largeunsupported\_image\_media\_typeempty\_image\_filefailed\_to\_download\_imageimage\_file\_not\_found

messagestringrequired

A human-readable description of the error.

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

incomplete\_detailsOpenAI.ResponseIncompleteDetails | nullrequired

reasonenum

max\_output\_tokensmax\_messagescontent\_filtersteered

outputOpenAI.OutputItem[]required

An array of content items generated by the model. - The length and order of items in the `output` array is dependent on the model's response. - Rather than accessing the first item in the `output` array and assuming it's an `assistant` message with the content generated by the model, you might consider using the `output_text` property where supported in SDKs.

reasoningOpenAI.Reasoning | null

Configuration options for [reasoning models](https://developers.openai.com/api/docs/guides/reasoning).

modestring | enum

 Any of the following: 

string

enum

standardpro

effortstring | enum | null

Constrains effort on reasoning for reasoning models. Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max`. Reducing reasoning effort can result in faster responses and fewer tokens used on reasoning in a response. Not all reasoning models support every value. See the [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) for model-specific support.

 Any of the following: 

string

enum

noneminimallowmediumhighxhighmax

summaryenum

autoconcisedetailed

contextenum

autocurrent\_turnall\_turns

generate\_summaryenum

autoconcisedetailed

instructionsstring | OpenAI.InputItem[] | nullrequired

 Any of the following: 

string

OpenAI.InputItem[]

output\_textstring | null

usageOpenAI.ResponseUsage | null

Represents token usage details including input tokens, output tokens, a breakdown of output tokens, and the total tokens used.

input\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ResponseUsageInputTokensDetailsrequired

cached\_tokensintegerrequired

cache\_write\_tokensintegerrequired

cache\_write\_tokens\_detailsOpenAI.CacheWriteTokensDetails

ttl\_30m\_tokensintegerrequired

ttl\_12h\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ResponseUsageOutputTokensDetailsrequired

reasoning\_tokensintegerrequired

total\_tokensintegerrequired

tool\_usageOpenAI.ResponseToolUsage

Aggregated usage details for billable tools that ran while generating the response.

image\_genOpenAI.ImageGenToolUsagerequired

Token usage for image generation tool calls in a response.

input\_tokensintegerrequired

total\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ImageGenOutputTokensDetails

The output token details for the image generation.

image\_tokensintegerrequired

text\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ImageGenInputUsageDetailsrequired

The input tokens detailed information for the image generation.

text\_tokensintegerrequired

image\_tokensintegerrequired

cached\_tokensinteger

cached\_tokens\_detailsOpenAI.CachedUsageDetails

cached\_text\_tokensintegerrequired

cached\_image\_tokensintegerrequired

web\_searchOpenAI.WebSearchUsagerequired

Usage details for web search requests that ran while generating the response.

num\_requestsintegerrequired

prompt\_cache\_optionsOpenAI.PromptCacheOptions

The prompt-caching options that were applied to the response. Supported for `gpt-5.6` and later models.

ttlenumrequired

The minimum lifetime applied to each cache breakpoint.

30m12h

modeenumrequired

implicitexplicit

comparison\_response\_idstring | null

prompt\_cache\_diagnosticscache\_miss | cache\_hit | comparison\_response\_not\_found | unavailable

Prompt cache diagnostics requested for this response.

 One of the following: 

cache\_missOpenAI.PromptCacheMissDiagnosticsBody

typeenumrequired

cache\_miss

reasonenumrequired

model\_changedprompt\_cache\_key\_changedtools\_changedtext\_format\_changedreasoning\_effort\_changedverbosity\_changedcontext\_compactedinput\_changedservice\_tier\_changed

cache\_missed\_tokensintegerrequired

comparison\_reusable\_tokensinteger

cache\_hitOpenAI.PromptCacheHitDiagnosticsBody

typeenumrequired

cache\_hit

comparison\_response\_not\_foundOpenAI.PromptCacheComparisonResponseNotFoundDiagnosticsBody

typeenumrequired

comparison\_response\_not\_found

unavailableOpenAI.PromptCacheUnavailableDiagnosticsBody

typeenumrequired

unavailable

moderationOpenAI.Moderation | null

Moderation results or errors for the response input and output.

inputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

outputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

parallel\_tool\_callsbooleanrequired

Whether to allow the model to run tool calls in parallel.

conversationOpenAI.ResponseConversation | null

The conversation that this response belonged to. Input items and output items from this response were automatically added to this conversation.

idstringrequired

The unique ID of the conversation that this response was associated with.

max\_output\_tokensinteger | null

agent\_referenceAgentReference | nullrequired

The agent used for this response

typeenumrequired

agent\_reference

namestringrequired

The name of the agent.

versionstring

The version identifier of the agent.

model\_selection\_detailsModelSelectionDetails

Model selection metadata providing visibility into routing decisions.

model\_router\_detailsModelRouterDetailsrequired

Routing decision metadata from Model Router.

modestring | enumrequired

The routing mode used by Model Router for the request.

 Any of the following: 

string

enum

balancedcostquality

session\_affinitySessionAffinityDetails

Effective Model Router session affinity metadata for a request.

strategystring | enumrequired

Effective strategies reported for Model Router session affinity.

 Any of the following: 

string

enum

stickyadaptivenone

sourcestring | enum

Conversation identifier sources supported by Model Router session affinity.

 Any of the following: 

string

enum

session\_id\_payloadsession\_id\_headernot\_availablederived\_fingerprint

decisionstring | enum

Final outcomes reported for Model Router session affinity.

 Any of the following: 

string

enum

initializeretainswitch

routing\_traceRoutingTraceEntry[]required

Ordered trace of routing decisions. Contains one entry for Chat Completions, and may contain multiple entries for Responses API or agent scenarios where multiple inference turns occur.

content\_filtersContentFilterResult[]

The content filter evaluation results.

sequence\_numberintegerrequired

typeenumrequired

The event type identifier.

response.custom\_tool\_call\_input.delta

sequence\_numberintegerrequired

output\_indexintegerrequired

item\_idstringrequired

Unique identifier for the API item associated with this event.

deltastringrequired

The incremental input data (delta) for the custom tool call.

typeenumrequired

The type of the event. Always `response.audio.done`.

response.audio.done

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.audio.transcript.done`.

response.audio.transcript.done

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.code_interpreter_call_code.done`.

response.code\_interpreter\_call\_code.done

output\_indexintegerrequired

item\_idstringrequired

The unique identifier of the code interpreter tool call item.

codestringrequired

The final code snippet output by the code interpreter.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.code_interpreter_call.completed`.

response.code\_interpreter\_call.completed

output\_indexintegerrequired

item\_idstringrequired

The unique identifier of the code interpreter tool call item.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.completed`.

response.completed

responseOpenAI.Responserequired

metadataOpenAI.Metadata | null

Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

[key: string]string

top\_logprobsinteger | null

temperaturenumber | null

top\_pnumber | null

userstring | null

This field is being replaced by `safety_identifier` and `prompt_cache_key`. Use `prompt_cache_key` instead to maintain caching optimizations. A stable identifier for your end-users. Used to boost cache hit rates by better bucketing similar requests and to help OpenAI detect and prevent abuse. [Learn more](https://developers.openai.com/api/docs/guides/safety-best-practices#implement-safety-identifiers).

safety\_identifierstring | null

prompt\_cache\_keystring | null

prompt\_cache\_retentionenum

in\_memory24h

previous\_response\_idstring | null

modelstring

The model deployment to use for the creation of this response.

backgroundboolean | null

max\_tool\_callsinteger | null

textOpenAI.ResponseTextParam

Configuration options for a text response from the model. Can be plain text or structured JSON data. Learn more: - [Text inputs and outputs](https://developers.openai.com/api/docs/guides/text) - [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)

formatjson\_schema | text | json\_object

An object specifying the format that the model must output. Configuring `{ "type": "json_schema" }` enables Structured Outputs, which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs). The default format is `{ "type": "text" }` with no additional options. *Not recommended for gpt-4o and newer models:*\* Setting to `{ "type": "json_object" }` enables the older JSON mode, which ensures the message the model generates is valid JSON. Using `json_schema` is preferred for models that support it.

 One of the following: 

json\_schemaOpenAI.TextResponseFormatJsonSchema

JSON Schema response format. Used to generate structured JSON responses. Learn more about [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs).

typeenumrequired

The type of response format being defined. Always `json_schema`.

json\_schema

descriptionstring

A description of what the response format is for, used by the model to determine how to respond in the format.

namestringrequired

The name of the response format. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64.

schemaOpenAI.ResponseFormatJsonSchemaSchemarequired

The schema for the response format, described as a JSON Schema object. Learn how to build JSON schemas [here](https://json-schema.org/).

strictboolean | null

textOpenAI.TextResponseFormatConfigurationResponseFormatText

Default response format. Used to generate text responses.

typeenumrequired

The type of response format being defined. Always `text`.

text

json\_objectOpenAI.TextResponseFormatConfigurationResponseFormatJsonObject

JSON object response format. An older method of generating JSON responses. Using `json_schema` is recommended for models that support it. Note that the model will not generate JSON without a system or user message instructing it to do so.

typeenumrequired

The type of response format being defined. Always `json_object`.

json\_object

verbosityenum

Constrains the verbosity of the model's response. Lower values will result in more concise responses, while higher values will result in more verbose responses. Currently supported values are `low`, `medium`, and `high`. The default is `medium`.

lowmediumhigh

toolsOpenAI.Tool[]

An array of tools the model may call while generating a response. You can specify which tool to use by setting the `tool_choice` parameter. We support the following categories of tools: - **Built-in tools**: Tools that are provided by OpenAI that extend the model's capabilities, like [web search](https://developers.openai.com/api/docs/guides/tools-web-search) or [file search](https://developers.openai.com/api/docs/guides/tools-file-search). Learn more about [built-in tools](https://developers.openai.com/api/docs/guides/tools). - **MCP Tools**: Integrations with third-party systems via custom MCP servers or predefined connectors such as Google Drive and SharePoint. Learn more about [MCP Tools](https://developers.openai.com/api/docs/guides/tools-connectors-mcp). - **Function calls (custom tools)**: Functions that are defined by you, enabling the model to call your own code with strongly typed arguments and outputs. Learn more about [function calling](https://developers.openai.com/api/docs/guides/function-calling). You can also use custom tools to call your own code.

tool\_choiceenum | OpenAI.ToolChoiceParam

 One of the following: 

enum

Controls which (if any) tool is called by the model. `none` means the model will not call any tool and instead generates a message. `auto` means the model can pick between generating a message or calling one or more tools. `required` means the model must call one or more tools.

noneautorequired

 One of the following: 

functionOpenAI.ToolChoiceFunction

Use this option to force the model to call a specific function.

typeenumrequired

For function calling, the type is always `function`.

function

namestringrequired

The name of the function to call.

mcpOpenAI.ToolChoiceMCP

Use this option to force the model to call a specific tool on a remote MCP server.

typeenumrequired

For MCP tools, the type is always `mcp`.

mcp

server\_labelstringrequired

The label of the MCP server to use.

namestring | null

allowed\_toolsOpenAI.ToolChoiceAllowed

Constrains the tools available to the model to a pre-defined set.

typeenumrequired

Allowed tool configuration type. Always `allowed_tools`.

allowed\_tools

modeenumrequired

Constrains the tools available to the model to a pre-defined set. `auto` allows the model to pick from among the allowed tools and generate a message. `required` requires the model to call one or more of the allowed tools.

autorequired

toolsobject[]required

A list of tool definitions that the model should be allowed to call. For the Responses API, the list of tool definitions might look like: `json [ { "type": "function", "name": "get_weather" }, { "type": "mcp", "server_label": "deepwiki" }, { "type": "image_generation" } ] `

customOpenAI.ToolChoiceCustom

Use this option to force the model to call a specific custom tool.

typeenumrequired

For custom tool calling, the type is always `custom`.

custom

namestringrequired

The name of the custom tool to call.

programmatic\_tool\_callingOpenAI.SpecificProgrammaticToolCallingParam

typeenumrequired

The tool to call. Always `programmatic_tool_calling`.

programmatic\_tool\_calling

apply\_patchOpenAI.SpecificApplyPatchParam

Forces the model to call the apply\_patch tool when executing a tool call.

typeenumrequired

The tool to call. Always `apply_patch`.

apply\_patch

shellOpenAI.SpecificFunctionShellParam

Forces the model to call the shell tool when a tool call is required.

typeenumrequired

The tool to call. Always `shell`.

shell

file\_searchOpenAI.ToolChoiceFileSearch

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

file\_search

web\_search\_previewOpenAI.ToolChoiceWebSearchPreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview

computer\_use\_previewOpenAI.ToolChoiceComputerUsePreview

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use\_preview

web\_search\_preview\_2025\_03\_11OpenAI.ToolChoiceWebSearchPreview20250311

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

web\_search\_preview\_2025\_03\_11

image\_generationOpenAI.ToolChoiceImageGeneration

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

image\_generation

code\_interpreterOpenAI.ToolChoiceCodeInterpreter

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

code\_interpreter

computerOpenAI.ToolChoiceComputer

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer

computer\_useOpenAI.ToolChoiceComputerUse

Indicates that the model should use a built-in tool to generate a response. [Learn more about built-in tools](https://platform.openai.com/docs/guides/tools).

typeenumrequired

computer\_use

promptOpenAI.Prompt

Reference to a prompt template and its variables. [Learn more](https://developers.openai.com/api/docs/guides/text?api-mode=responses#version-prompts-in-code).

idstringrequired

The unique identifier of the prompt template to use.

versionstring | null

variablesOpenAI.ResponsePromptVariables | null

Optional map of values to substitute in for variables in your prompt. The substitution values can either be strings, or other Response input types like images or files.

[key: string]string | OpenAI.InputTextContent | OpenAI.InputImageContent | OpenAI.InputFileContent

 Any of the following: 

string

typeenumrequired

The type of the input item. Always `input_text`.

input\_text

textstringrequired

The text input to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_image`.

input\_image

image\_urlstring | null

file\_idstring | null

detailenumrequired

lowhighautooriginal

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

typeenumrequired

The type of the input item. Always `input_file`.

input\_file

file\_idstring | null

filenamestring

The name of the file to be sent to the model.

file\_datastring

The content of the file to be sent to the model.

prompt\_cache\_breakpointOpenAI.PromptCacheBreakpointConfig

Marks the exact end of a reusable prompt prefix. When `ttl` is omitted, the breakpoint inherits the request's `prompt_cache_options.ttl`; the boundary is not rounded to a token block.

modeenumrequired

The breakpoint mode. Always `explicit`.

explicit

ttlenum

The minimum lifetime of this cache breakpoint. Defaults to the request TTL.

30m12h

file\_urlstring

The URL of the file to be sent to the model.

detailenum

autolowhigh

imageOpenAI.ResolvedImageOptions

context\_compressionenumrequired

enableddisabled

service\_tierenum

Specifies the processing type used for serving the request. - If set to 'auto', then the request will be processed with the service tier configured in the Project settings. Unless otherwise configured, the Project will use 'default'. - If set to 'default', then the request will be processed with the standard pricing and performance for the selected model. - If set to '[flex](https://developers.openai.com/api/docs/guides/flex-processing)', then the request will be processed with the Flex Processing service tier. - To opt-in to [Fast mode](https://developers.openai.com/api/docs/guides/fast-mode) at the request level, include the `service_tier=fast` or `service_tier=priority` parameter for Responses or Chat Completions. The response will show `service_tier=priority` regardless of if you specify `service_tier=fast` or `priority` in your request. - If set to 'ultrafast', then the request will be processed with the access-controlled Ultrafast Processing service tier. This tier is currently available for `gpt-5.6-sol`; a response served through it will show `service_tier=ultrafast`. - When not set, the default behavior is 'auto'. When the `service_tier` parameter is set, the response body will include the `service_tier` value based on the processing mode actually used to serve the request. This response value may be different from the value set in the parameter.

autodefaultflexscalepriorityfastultrafast

truncationenum

autodisabled

idstringrequired

Unique identifier for this Response.

objectenumrequired

The object type of this resource - always set to `response`.

response

statusenum

The status of the response generation. One of `completed`, `failed`, `in_progress`, `cancelled`, `queued`, or `incomplete`.

completedfailedin\_progresscancelledqueuedincomplete

access\_programsOpenAI.AccessProgramsBody | nullrequired

cyberenumrequired

standarddaybreak\_bluedaybreak\_red

created\_atintegerrequired

Unix timestamp (in seconds) of when this Response was created.

completed\_atinteger | null

errorOpenAI.ResponseError | nullrequired

An error object returned when the model fails to generate a Response.

typestring | null

The original error type, or null if it was not recorded.

paramstring | null

The request parameter associated with the error, or null if none was recorded.

codeenumrequired

The error code for the response.

server\_errorrate\_limit\_exceededinvalid\_promptdata\_residency\_mismatchbio\_policymisalignment\_policy\_violationvector\_store\_timeoutinvalid\_imageinvalid\_image\_formatinvalid\_base64\_imageinvalid\_image\_urlimage\_too\_largeimage\_too\_smallimage\_parse\_errorimage\_content\_policy\_violationinvalid\_image\_modeimage\_file\_too\_largeunsupported\_image\_media\_typeempty\_image\_filefailed\_to\_download\_imageimage\_file\_not\_found

messagestringrequired

A human-readable description of the error.

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

incomplete\_detailsOpenAI.ResponseIncompleteDetails | nullrequired

reasonenum

max\_output\_tokensmax\_messagescontent\_filtersteered

outputOpenAI.OutputItem[]required

An array of content items generated by the model. - The length and order of items in the `output` array is dependent on the model's response. - Rather than accessing the first item in the `output` array and assuming it's an `assistant` message with the content generated by the model, you might consider using the `output_text` property where supported in SDKs.

reasoningOpenAI.Reasoning | null

Configuration options for [reasoning models](https://developers.openai.com/api/docs/guides/reasoning).

modestring | enum

 Any of the following: 

string

enum

standardpro

effortstring | enum | null

Constrains effort on reasoning for reasoning models. Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max`. Reducing reasoning effort can result in faster responses and fewer tokens used on reasoning in a response. Not all reasoning models support every value. See the [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) for model-specific support.

 Any of the following: 

string

enum

noneminimallowmediumhighxhighmax

summaryenum

autoconcisedetailed

contextenum

autocurrent\_turnall\_turns

generate\_summaryenum

autoconcisedetailed

instructionsstring | OpenAI.InputItem[] | nullrequired

 Any of the following: 

string

OpenAI.InputItem[]

output\_textstring | null

usageOpenAI.ResponseUsage | null

Represents token usage details including input tokens, output tokens, a breakdown of output tokens, and the total tokens used.

input\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ResponseUsageInputTokensDetailsrequired

cached\_tokensintegerrequired

cache\_write\_tokensintegerrequired

cache\_write\_tokens\_detailsOpenAI.CacheWriteTokensDetails

ttl\_30m\_tokensintegerrequired

ttl\_12h\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ResponseUsageOutputTokensDetailsrequired

reasoning\_tokensintegerrequired

total\_tokensintegerrequired

tool\_usageOpenAI.ResponseToolUsage

Aggregated usage details for billable tools that ran while generating the response.

image\_genOpenAI.ImageGenToolUsagerequired

Token usage for image generation tool calls in a response.

input\_tokensintegerrequired

total\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ImageGenOutputTokensDetails

The output token details for the image generation.

image\_tokensintegerrequired

text\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ImageGenInputUsageDetailsrequired

The input tokens detailed information for the image generation.

text\_tokensintegerrequired

image\_tokensintegerrequired

cached\_tokensinteger

cached\_tokens\_detailsOpenAI.CachedUsageDetails

cached\_text\_tokensintegerrequired

cached\_image\_tokensintegerrequired

web\_searchOpenAI.WebSearchUsagerequired

Usage details for web search requests that ran while generating the response.

num\_requestsintegerrequired

prompt\_cache\_optionsOpenAI.PromptCacheOptions

The prompt-caching options that were applied to the response. Supported for `gpt-5.6` and later models.

ttlenumrequired

The minimum lifetime applied to each cache breakpoint.

30m12h

modeenumrequired

implicitexplicit

comparison\_response\_idstring | null

prompt\_cache\_diagnosticscache\_miss | cache\_hit | comparison\_response\_not\_found | unavailable

Prompt cache diagnostics requested for this response.

 One of the following: 

cache\_missOpenAI.PromptCacheMissDiagnosticsBody

typeenumrequired

cache\_miss

reasonenumrequired

model\_changedprompt\_cache\_key\_changedtools\_changedtext\_format\_changedreasoning\_effort\_changedverbosity\_changedcontext\_compactedinput\_changedservice\_tier\_changed

cache\_missed\_tokensintegerrequired

comparison\_reusable\_tokensinteger

cache\_hitOpenAI.PromptCacheHitDiagnosticsBody

typeenumrequired

cache\_hit

comparison\_response\_not\_foundOpenAI.PromptCacheComparisonResponseNotFoundDiagnosticsBody

typeenumrequired

comparison\_response\_not\_found

unavailableOpenAI.PromptCacheUnavailableDiagnosticsBody

typeenumrequired

unavailable

moderationOpenAI.Moderation | null

Moderation results or errors for the response input and output.

inputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

outputerror | moderation\_resultrequired

Moderation results or an error for a response moderation check.

 One of the following: 

errorOpenAI.ModerationErrorBody

An error produced while attempting moderation for the response input or output.

typeenumrequired

The object type, which was always `error` for moderation failures.

error

codestringrequired

The error code.

messagestringrequired

The error message.

moderation\_resultOpenAI.ModerationResultBody

A moderation result produced for the response input or output.

typeenumrequired

The object type, which was always `moderation_result` for successful moderation results.

moderation\_result

modelstringrequired

The moderation model that produced this result.

flaggedbooleanrequired

A boolean indicating whether the content was flagged by any category.

categoriesobjectrequired

A dictionary of moderation categories to booleans, True if the input is flagged under this category.

[key: string]boolean

category\_scoresobjectrequired

A dictionary of moderation categories to scores.

[key: string]number

category\_applied\_input\_typesobjectrequired

Which modalities of input are reflected by the score for each category.

[key: string]enum[]

parallel\_tool\_callsbooleanrequired

Whether to allow the model to run tool calls in parallel.

conversationOpenAI.ResponseConversation | null

The conversation that this response belonged to. Input items and output items from this response were automatically added to this conversation.

idstringrequired

The unique ID of the conversation that this response was associated with.

max\_output\_tokensinteger | null

agent\_referenceAgentReference | nullrequired

The agent used for this response

typeenumrequired

agent\_reference

namestringrequired

The name of the agent.

versionstring

The version identifier of the agent.

model\_selection\_detailsModelSelectionDetails

Model selection metadata providing visibility into routing decisions.

model\_router\_detailsModelRouterDetailsrequired

Routing decision metadata from Model Router.

modestring | enumrequired

The routing mode used by Model Router for the request.

 Any of the following: 

string

enum

balancedcostquality

session\_affinitySessionAffinityDetails

Effective Model Router session affinity metadata for a request.

strategystring | enumrequired

Effective strategies reported for Model Router session affinity.

 Any of the following: 

string

enum

stickyadaptivenone

sourcestring | enum

Conversation identifier sources supported by Model Router session affinity.

 Any of the following: 

string

enum

session\_id\_payloadsession\_id\_headernot\_availablederived\_fingerprint

decisionstring | enum

Final outcomes reported for Model Router session affinity.

 Any of the following: 

string

enum

initializeretainswitch

routing\_traceRoutingTraceEntry[]required

Ordered trace of routing decisions. Contains one entry for Chat Completions, and may contain multiple entries for Responses API or agent scenarios where multiple inference turns occur.

content\_filtersContentFilterResult[]

The content filter evaluation results.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.content_part.done`.

response.content\_part.done

item\_idstringrequired

The ID of the output item that the content part was added to.

output\_indexintegerrequired

content\_indexintegerrequired

sequence\_numberintegerrequired

partoutput\_text | refusal | reasoning\_textrequired

 One of the following: 

output\_textOpenAI.OutputContentOutputTextContent

A text output from the model.

typeenumrequired

The type of the output text. Always `output_text`.

output\_text

textstringrequired

The text output from the model.

annotationsOpenAI.Annotation[]

The annotations of the text output.

logprobsOpenAI.LogProb[]

refusalOpenAI.OutputContentRefusalContent

A refusal from the model.

typeenumrequired

The type of the refusal. Always `refusal`.

refusal

refusalstringrequired

The refusal explanation from the model.

reasoning\_textOpenAI.OutputContentReasoningTextContent

Reasoning text from the model.

typeenumrequired

The type of the reasoning text. Always `reasoning_text`.

reasoning\_text

textstringrequired

The reasoning text from the model.

typeenumrequired

The type of the event. Always `response.file_search_call.completed`.

response.file\_search\_call.completed

output\_indexintegerrequired

item\_idstringrequired

The ID of the output item that the file search call is initiated.

sequence\_numberintegerrequired

typeenumrequired

response.function\_call\_arguments.done

item\_idstringrequired

The ID of the item.

output\_indexintegerrequired

sequence\_numberintegerrequired

argumentsstringrequired

The function-call arguments.

typeenumrequired

The type of the event. Always `response.output_item.done`.

response.output\_item.done

output\_indexintegerrequired

sequence\_numberintegerrequired

itemstructured\_outputs | workflow\_action | oauth\_consent\_request | bing\_grounding\_call | bing\_grounding\_call\_output | sharepoint\_grounding\_preview\_call | sharepoint\_grounding\_preview\_call\_output | azure\_ai\_search\_call | azure\_ai\_search\_call\_output | bing\_custom\_search\_preview\_call | bing\_custom\_search\_preview\_call\_output | openapi\_call | openapi\_call\_output | browser\_automation\_preview\_call | browser\_automation\_preview\_call\_output | fabric\_dataagent\_preview\_call | fabric\_dataagent\_preview\_call\_output | azure\_function\_call | azure\_function\_call\_output | a2a\_preview\_call | a2a\_preview\_call\_output | memory\_search\_call | memory\_command\_preview\_call | memory\_command\_preview\_call\_output | output\_message | file\_search\_call | function\_call | function\_call\_output | web\_search\_call | computer\_call | computer\_call\_output | reasoning | program | program\_output | tool\_search\_call | tool\_search\_output | additional\_tools | compaction | image\_generation\_call | code\_interpreter\_call | local\_shell\_call | local\_shell\_call\_output | shell\_call | shell\_call\_output | apply\_patch\_call | apply\_patch\_call\_output | mcp\_call | mcp\_list\_tools | mcp\_approval\_request | mcp\_approval\_response | custom\_tool\_call | custom\_tool\_call\_outputrequired

 One of the following: 

structured\_outputsStructuredOutputsOutputItem

typeenumrequired

structured\_outputs

outputStructuredOutputsOutputItemrequired

The structured output captured during the response.

workflow\_actionWorkflowActionOutputItem

typeenumrequired

workflow\_action

kindstringrequired

The kind of CSDL action (e.g., 'SetVariable', 'InvokeAzureAgent').

action\_idstringrequired

Unique identifier for the action.

parent\_action\_idstring

ID of the parent action if this is a nested action.

previous\_action\_idstring

ID of the previous action if this action follows another.

statusenumrequired

Status of the action (e.g., 'in\_progress', 'completed', 'failed', 'cancelled').

completedfailedin\_progresscancelled

oauth\_consent\_requestOAuthConsentRequestOutputItem

Request from the service for the user to perform OAuth consent.

idstringrequired

typeenumrequired

oauth\_consent\_request

consent\_linkstringrequired

The link the user can use to perform OAuth consent.

server\_labelstringrequired

The server label for the OAuth consent request.

bing\_grounding\_callBingGroundingToolCall

A Bing grounding tool call.

typeenumrequired

bing\_grounding\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

bing\_grounding\_call\_outputBingGroundingToolCallOutput

The output of a Bing grounding tool call.

typeenumrequired

bing\_grounding\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

sharepoint\_grounding\_preview\_callSharepointGroundingToolCall

A SharePoint grounding tool call.

typeenumrequired

sharepoint\_grounding\_preview\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

sharepoint\_grounding\_preview\_call\_outputSharepointGroundingToolCallOutput

The output of a SharePoint grounding tool call.

typeenumrequired

sharepoint\_grounding\_preview\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

azure\_ai\_search\_callAzureAISearchToolCall

A Foundry IQ (Azure AI Search) tool call.

typeenumrequired

azure\_ai\_search\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

azure\_ai\_search\_call\_outputAzureAISearchToolCallOutput

The output of a Foundry IQ (Azure AI Search) tool call.

typeenumrequired

azure\_ai\_search\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

bing\_custom\_search\_preview\_callBingCustomSearchToolCall

A Bing custom search tool call.

typeenumrequired

bing\_custom\_search\_preview\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

bing\_custom\_search\_preview\_call\_outputBingCustomSearchToolCallOutput

The output of a Bing custom search tool call.

typeenumrequired

bing\_custom\_search\_preview\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

openapi\_callOpenApiToolCall

An OpenAPI tool call.

typeenumrequired

openapi\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

namestringrequired

The name of the OpenAPI operation being called.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

openapi\_call\_outputOpenApiToolCallOutput

The output of an OpenAPI tool call.

typeenumrequired

openapi\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

namestringrequired

The name of the OpenAPI operation that was called.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

browser\_automation\_preview\_callBrowserAutomationToolCall

A browser automation tool call.

typeenumrequired

browser\_automation\_preview\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

browser\_automation\_preview\_call\_outputBrowserAutomationToolCallOutput

The output of a browser automation tool call.

typeenumrequired

browser\_automation\_preview\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

fabric\_dataagent\_preview\_callFabricDataAgentToolCall

A Fabric data agent tool call.

typeenumrequired

fabric\_dataagent\_preview\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

fabric\_dataagent\_preview\_call\_outputFabricDataAgentToolCallOutput

The output of a Fabric data agent tool call.

typeenumrequired

fabric\_dataagent\_preview\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

azure\_function\_callAzureFunctionToolCall

An Azure Function tool call.

typeenumrequired

azure\_function\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

namestringrequired

The name of the Azure Function being called.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

azure\_function\_call\_outputAzureFunctionToolCallOutput

The output of an Azure Function tool call.

typeenumrequired

azure\_function\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

namestringrequired

The name of the Azure Function that was called.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

a2a\_preview\_callA2AToolCall

An A2A (Agent-to-Agent) tool call.

typeenumrequired

a2a\_preview\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

namestringrequired

The name of the A2A agent card being called.

argumentsstringrequired

A JSON string of the arguments to pass to the tool.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

a2a\_preview\_call\_outputA2AToolCallOutput

The output of an A2A (Agent-to-Agent) tool call.

typeenumrequired

a2a\_preview\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

namestringrequired

The name of the A2A agent card that was called.

outputobject | string | any[]

The output content from a tool call, which can be a dictionary, string, or array.

 Any of the following: 

object

string

any[]

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

memory\_search\_callMemorySearchToolCall

A memory search tool call.

typeenumrequired

memory\_search\_call

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

memoriesMemoryItem[] | null

The results returned from the memory search.

memory\_command\_preview\_callMemoryCommandToolCall

A memory command tool call.

typeenumrequired

memory\_command\_preview\_call

call\_idstringrequired

The unique ID of the tool call generated by the model.

argumentsstringrequired

A JSON string of the arguments to pass to the tool, including `action` (`remember` or `forget`) and `content`.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

memory\_command\_preview\_call\_outputMemoryCommandToolCallOutput

The output of a memory command tool call.

typeenumrequired

memory\_command\_preview\_call\_output

call\_idstringrequired

The unique ID of the tool call generated by the model.

statusenumrequired

The status of a tool call.

in\_progresscompletedincompletefailed

output\_messageOpenAI.OutputItemOutputMessage

An output message from the model.

idstringrequired

The unique ID of the output message.

typeenumrequired

The type of the output message. Always `message`.

output\_message

roleenumrequired

The role of the output message. Always `assistant`.

assistant

contentOpenAI.OutputMessageContent[]required

The content of the output message.

phaseenum

Labels an `assistant` message as intermediate commentary (`commentary`) or the final answer (`final_answer`). For models like `gpt-5.3-codex` and beyond, when sending follow-up requests, preserve and resend phase on all assistant messages — dropping it can degrade performance. Not used for user messages.

commentaryfinal\_answer

statusenumrequired

The status of the message input. One of `in_progress`, `completed`, or `incomplete`. Populated when input items are returned via API.

in\_progresscompletedincomplete

file\_search\_callOpenAI.OutputItemFileSearchToolCall

The results of a file search tool call. See the [file search guide](https://developers.openai.com/api/docs/guides/tools-file-search) for more information.

idstringrequired

The unique ID of the file search tool call.

typeenumrequired

The type of the file search tool call. Always `file_search_call`.

file\_search\_call

statusenumrequired

The status of the file search tool call. One of `in_progress`, `searching`, `incomplete` or `failed`,

in\_progresssearchingcompletedincompletefailed

queriesstring[]required

The queries used to search for files.

resultsOpenAI.FileSearchToolCallResults[] | null

function\_callOpenAI.OutputItemFunctionToolCall

A tool call to run a function. See the [function calling guide](https://developers.openai.com/api/docs/guides/function-calling) for more information.

idstringrequired

The unique ID of the function tool call.

typeenumrequired

The type of the function tool call. Always `function_call`.

function\_call

call\_idstringrequired

The unique ID of the function tool call generated by the model.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCaller

typeenumrequired

direct

programOpenAI.ProgramToolCallCaller

typeenumrequired

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

namespacestring

The namespace of the function to run.

namestringrequired

The name of the function to run.

argumentsstringrequired

A JSON string of the arguments to pass to the function.

statusenum

The status of the item. One of `in_progress`, `completed`, or `incomplete`. Populated when items are returned via API.

in\_progresscompletedincomplete

asyncboolean

Whether the function tool call runs asynchronously.

function\_call\_outputOpenAI.OutputItemFunctionToolCallOutput

The output of a function tool call.

idstringrequired

The unique ID of the function tool call output. Populated when this item is returned via API.

typeenumrequired

The type of the function tool call output. Always `function_call_output`.

function\_call\_output

call\_idstring

The unique ID of the function tool call generated by the model.

namestring

The name of the tool that produced the output.

namespacestring

The namespace of the tool that produced the output.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCallerParam

typeenumrequired

The caller type. Always `direct`.

direct

programOpenAI.ProgramToolCallCallerParam

typeenumrequired

The caller type. Always `program`.

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

outputstring | OpenAI.FunctionAndCustomToolCallOutput[]required

The output from the function call generated by your code. Can be a string or an list of output content.

 One of the following: 

string

OpenAI.FunctionAndCustomToolCallOutput[]

statusenum

The status of the item. One of `in_progress`, `completed`, or `incomplete`. Populated when items are returned via API.

in\_progresscompletedincomplete

web\_search\_callOpenAI.OutputItemWebSearchToolCall

The results of a web search tool call. See the [web search guide](https://developers.openai.com/api/docs/guides/tools-web-search) for more information.

idstringrequired

The unique ID of the web search tool call.

typeenumrequired

The type of the web search tool call. Always `web_search_call`.

web\_search\_call

statusenumrequired

in\_progresssearchingcompletedfailedincomplete

actionOpenAI.WebSearchActionSearch | OpenAI.WebSearchActionOpenPage | OpenAI.WebSearchActionFind

An object describing the specific action taken in this web search call. Includes details on how the model used the web (search, open\_page, find\_in\_page).

 One of the following: 

typeenumrequired

The action type.

search

querystring

The search query.

queriesstring[]

The search queries.

sourcesOpenAI.WebSearchActionSearchSources[]

The sources used in the search.

typeenumrequired

The action type.

open\_page

urlstring | null

The URL opened by the model.

typeenumrequired

The action type.

find\_in\_page

urlstring | null

The URL of the page searched for the pattern, when available.

patternstringrequired

The pattern or text to search for within the page.

computer\_callOpenAI.OutputItemComputerToolCall

A tool call to a computer use tool. See the [computer use guide](https://developers.openai.com/api/docs/guides/tools-computer-use) for more information.

typeenumrequired

The type of the computer call. Always `computer_call`.

computer\_call

idstringrequired

The unique ID of the computer call.

call\_idstringrequired

An identifier used when responding to the tool call with output.

actionclick | double\_click | drag | keypress | move | screenshot | scroll | type | wait

 One of the following: 

clickOpenAI.ClickParam

A click action.

typeenumrequired

Specifies the event type. For a click action, this property is always `click`.

click

buttonenumrequired

leftrightwheelbackforward

xintegerrequired

yintegerrequired

keysstring[] | null

double\_clickOpenAI.DoubleClickAction

A double click action.

typeenumrequired

Specifies the event type. For a double click action, this property is always set to `double_click`.

double\_click

xintegerrequired

yintegerrequired

keysstring[] | nullrequired

dragOpenAI.DragParam

A drag action.

typeenumrequired

Specifies the event type. For a drag action, this property is always set to `drag`.

drag

pathOpenAI.CoordParam[]required

An array of coordinates representing the path of the drag action. Coordinates will appear as an array of objects, eg `[ { x: 100, y: 200 }, { x: 200, y: 300 } ]`

keysstring[] | null

keypressOpenAI.KeyPressAction

A collection of keypresses the model would like to perform.

typeenumrequired

Specifies the event type. For a keypress action, this property is always set to `keypress`.

keypress

keysstring[]required

The combination of keys the model is requesting to be pressed. This is an array of strings, each representing a key.

moveOpenAI.MoveParam

A mouse move action.

typeenumrequired

Specifies the event type. For a move action, this property is always set to `move`.

move

xintegerrequired

yintegerrequired

keysstring[] | null

screenshotOpenAI.ScreenshotParam

A screenshot action.

typeenumrequired

Specifies the event type. For a screenshot action, this property is always set to `screenshot`.

screenshot

scrollOpenAI.ScrollParam

A scroll action.

typeenumrequired

Specifies the event type. For a scroll action, this property is always set to `scroll`.

scroll

xintegerrequired

yintegerrequired

scroll\_xintegerrequired

scroll\_yintegerrequired

keysstring[] | null

typeOpenAI.TypeParam

An action to type in text.

typeenumrequired

Specifies the event type. For a type action, this property is always set to `type`.

type

textstringrequired

The text to type.

waitOpenAI.WaitParam

A wait action.

typeenumrequired

Specifies the event type. For a wait action, this property is always set to `wait`.

wait

actionsOpenAI.ComputerAction[]

Flattened batched actions for `computer_use`. Each action includes an `type` discriminator and action-specific fields.

pending\_safety\_checksOpenAI.ComputerCallSafetyCheckParam[]required

The pending safety checks for the computer call.

statusenumrequired

The status of the item. One of `in_progress`, `completed`, or `incomplete`. Populated when items are returned via API.

in\_progresscompletedincomplete

computer\_call\_outputOpenAI.OutputItemComputerToolCallOutput

The output of a computer tool call.

typeenumrequired

The type of the computer tool call output. Always `computer_call_output`.

computer\_call\_output

idstringrequired

The ID of the computer tool call output.

call\_idstringrequired

The ID of the computer tool call that produced the output.

acknowledged\_safety\_checksOpenAI.ComputerCallSafetyCheckParam[]

The safety checks reported by the API that have been acknowledged by the developer.

outputOpenAI.ComputerScreenshotImagerequired

A computer screenshot image used with the computer use tool.

typeenumrequired

Specifies the event type. For a computer screenshot, this property is always set to `computer_screenshot`.

computer\_screenshot

image\_urlstring

The URL of the screenshot image.

file\_idstring

The identifier of an uploaded file that contains the screenshot.

statusenum

The status of the message input. One of `in_progress`, `completed`, or `incomplete`. Populated when input items are returned via API.

in\_progresscompletedincomplete

reasoningOpenAI.OutputItemReasoningItem

A description of the chain of thought used by a reasoning model while generating a response. Be sure to include these items in your `input` to the Responses API for subsequent turns of a conversation if you are manually [managing context](https://developers.openai.com/api/docs/guides/conversation-state).

typeenumrequired

The type of the object. Always `reasoning`.

reasoning

idstringrequired

The unique identifier of the reasoning content.

encrypted\_contentstring | null

summaryOpenAI.SummaryTextContent[]required

Reasoning summary content.

contentOpenAI.ReasoningTextContent[]

Reasoning text content.

statusenum

The status of the item. One of `in_progress`, `completed`, or `incomplete`. Populated when items are returned via API.

in\_progresscompletedincomplete

programOpenAI.OutputItemProgram

typeenumrequired

The type of the item. Always `program`.

program

idstringrequired

The unique ID of the program item.

call\_idstringrequired

The stable call ID of the program item.

codestringrequired

The JavaScript source executed by programmatic tool calling.

fingerprintstringrequired

Opaque program replay fingerprint that must be round-tripped.

program\_outputOpenAI.OutputItemProgramOutput

typeenumrequired

The type of the item. Always `program_output`.

program\_output

idstringrequired

The unique ID of the program output item.

call\_idstringrequired

The call ID of the program item.

resultstringrequired

The result produced by the program item.

statusenumrequired

completedincomplete

tool\_search\_callOpenAI.OutputItemToolSearchCall

typeenumrequired

The type of the item. Always `tool_search_call`.

tool\_search\_call

idstringrequired

The unique ID of the tool search call item.

call\_idstring | nullrequired

executionenumrequired

serverclient

argumentsOpenAI.OutputItemToolSearchCallrequired

Arguments used for the tool search call.

statusenumrequired

in\_progresscompletedincomplete

created\_bystring

The identifier of the actor that created the item.

tool\_search\_outputOpenAI.OutputItemToolSearchOutput

typeenumrequired

The type of the item. Always `tool_search_output`.

tool\_search\_output

idstringrequired

The unique ID of the tool search output item.

call\_idstring | nullrequired

executionenumrequired

serverclient

toolsOpenAI.Tool[]required

The loaded tool definitions returned by tool search.

statusenumrequired

in\_progresscompletedincomplete

created\_bystring

The identifier of the actor that created the item.

additional\_toolsOpenAI.OutputItemAdditionalTools

typeenumrequired

The type of the item. Always `additional_tools`.

additional\_tools

idstringrequired

The unique ID of the additional tools item.

roleenumrequired

unknownuserassistantsystemcriticdiscriminatordevelopertool

toolsOpenAI.Tool[]required

The additional tool definitions made available at this item.

compactionOpenAI.OutputItemCompactionBody

A compaction item generated by the [`v1/responses/compact` API](https://developers.openai.com/api/reference/resources/responses/methods/compact).

typeenumrequired

The type of the item. Always `compaction`.

compaction

idstringrequired

The unique ID of the compaction item.

encrypted\_contentstringrequired

The encrypted content that was produced by compaction.

created\_bystring

The identifier of the actor that created the item.

image\_generation\_callOpenAI.OutputItemImageGenToolCall

An image generation request made by the model.

typeenumrequired

The type of the image generation call. Always `image_generation_call`.

image\_generation\_call

idstringrequired

The unique ID of the image generation call.

statusenumrequired

The status of the image generation call.

in\_progresscompletedgeneratingfailed

resultstring | nullrequired

errorOpenAI.ImageGenToolCallError

codestring | nullrequired

typestringrequired

The error type.

messagestringrequired

A description of the error.

paramstring | nullrequired

moderation\_detailsOpenAI.ImageGenToolCallModerationDetails

moderation\_stageenumrequired

The stage where moderation blocked the image generation call.

inputoutputunknown

categoriesstring[]required

Public moderation categories. New category values may be added over time.

sizestring | enum | null

 Any of the following: 

string

enum

1024x10241024x15361536x1024

qualityenum

lowmediumhighxhighmaxauto

actionenum

generateeditauto

backgroundenum

transparentopaqueauto

output\_formatenum

pngwebpjpeggifsvg

svg\_usageOpenAI.SvgUsage

modelstringrequired

input\_tokensintegerrequired

output\_tokensintegerrequired

total\_tokensintegerrequired

reasoning\_tokensintegerrequired

revised\_promptstring | null

code\_interpreter\_callOpenAI.OutputItemCodeInterpreterToolCall

A tool call to run code.

typeenumrequired

The type of the code interpreter tool call. Always `code_interpreter_call`.

code\_interpreter\_call

idstringrequired

The unique ID of the code interpreter tool call.

statusenumrequired

The status of the code interpreter tool call. Valid values are `in_progress`, `completed`, `incomplete`, `interpreting`, and `failed`.

in\_progresscompletedincompleteinterpretingfailed

container\_idstringrequired

The ID of the container used to run the code.

codestring | nullrequired

outputs(OpenAI.CodeInterpreterOutputLogs | OpenAI.CodeInterpreterOutputImage)[] | nullrequired

local\_shell\_callOpenAI.OutputItemLocalShellToolCall

A tool call to run a command on the local shell.

typeenumrequired

The type of the local shell call. Always `local_shell_call`.

local\_shell\_call

idstringrequired

The unique ID of the local shell call.

call\_idstringrequired

The unique ID of the local shell tool call generated by the model.

actionOpenAI.LocalShellExecActionrequired

Execute a shell command on the server.

typeenumrequired

The type of the local shell action. Always `exec`.

exec

commandstring[]required

The command to run.

timeout\_msinteger | null

working\_directorystring | null

envobjectrequired

Environment variables to set for the command.

[key: string]string

userstring | null

statusenumrequired

The status of the local shell call.

in\_progresscompletedincomplete

local\_shell\_call\_outputOpenAI.OutputItemLocalShellToolCallOutput

The output of a local shell tool call.

typeenumrequired

The type of the local shell tool call output. Always `local_shell_call_output`.

local\_shell\_call\_output

idstringrequired

The unique ID of the local shell tool call generated by the model.

outputstringrequired

A JSON string of the output of the local shell tool call.

statusenum

in\_progresscompletedincomplete

shell\_callOpenAI.OutputItemFunctionShellCall

A tool call that executes one or more shell commands in a managed environment.

typeenumrequired

The type of the item. Always `shell_call`.

shell\_call

idstringrequired

The unique ID of the shell tool call. Populated when this item is returned via API.

call\_idstringrequired

The unique ID of the shell tool call generated by the model.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCaller

typeenumrequired

direct

programOpenAI.ProgramToolCallCaller

typeenumrequired

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

actionOpenAI.FunctionShellActionrequired

Execute a shell command.

commandsstring[]required

timeout\_msinteger | nullrequired

max\_output\_lengthinteger | nullrequired

statusenumrequired

in\_progresscompletedincomplete

environmentlocal | container\_reference | nullrequired

 One of the following: 

localOpenAI.LocalEnvironmentResource

Represents the use of a local environment to perform shell actions.

typeenumrequired

The environment type. Always `local`.

local

container\_referenceOpenAI.ContainerReferenceResource

Represents a container created with /v1/containers.

typeenumrequired

The environment type. Always `container_reference`.

container\_reference

container\_idstringrequired

created\_bystring

The ID of the entity that created this tool call.

shell\_call\_outputOpenAI.OutputItemFunctionShellCallOutput

The output of a shell tool call that was emitted.

typeenumrequired

The type of the shell call output. Always `shell_call_output`.

shell\_call\_output

idstringrequired

The unique ID of the shell call output. Populated when this item is returned via API.

call\_idstringrequired

The unique ID of the shell tool call generated by the model.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCaller

typeenumrequired

direct

programOpenAI.ProgramToolCallCaller

typeenumrequired

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

statusenumrequired

in\_progresscompletedincomplete

outputOpenAI.FunctionShellCallOutputContent[]required

An array of shell call output contents

max\_output\_lengthinteger | nullrequired

created\_bystring

The identifier of the actor that created the item.

apply\_patch\_callOpenAI.OutputItemApplyPatchToolCall

A tool call that applies file diffs by creating, deleting, or updating files.

typeenumrequired

The type of the item. Always `apply_patch_call`.

apply\_patch\_call

idstringrequired

The unique ID of the apply patch tool call. Populated when this item is returned via API.

call\_idstringrequired

The unique ID of the apply patch tool call generated by the model.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCaller

typeenumrequired

direct

programOpenAI.ProgramToolCallCaller

typeenumrequired

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

statusenumrequired

in\_progresscompleted

operationcreate\_file | delete\_file | update\_filerequired

One of the create\_file, delete\_file, or update\_file operations applied via apply\_patch.

 One of the following: 

create\_fileOpenAI.ApplyPatchCreateFileOperation

Instruction describing how to create a file via the apply\_patch tool.

typeenumrequired

Create a new file with the provided diff.

create\_file

pathstringrequired

Path of the file to create.

diffstringrequired

Diff to apply.

delete\_fileOpenAI.ApplyPatchDeleteFileOperation

Instruction describing how to delete a file via the apply\_patch tool.

typeenumrequired

Delete the specified file.

delete\_file

pathstringrequired

Path of the file to delete.

update\_fileOpenAI.ApplyPatchUpdateFileOperation

Instruction describing how to update a file via the apply\_patch tool.

typeenumrequired

Update an existing file with the provided diff.

update\_file

pathstringrequired

Path of the file to update.

diffstringrequired

Diff to apply.

created\_bystring

The ID of the entity that created this tool call.

apply\_patch\_call\_outputOpenAI.OutputItemApplyPatchToolCallOutput

The output emitted by an apply patch tool call.

typeenumrequired

The type of the item. Always `apply_patch_call_output`.

apply\_patch\_call\_output

idstringrequired

The unique ID of the apply patch tool call output. Populated when this item is returned via API.

call\_idstringrequired

The unique ID of the apply patch tool call generated by the model.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCaller

typeenumrequired

direct

programOpenAI.ProgramToolCallCaller

typeenumrequired

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

statusenumrequired

completedfailed

outputstring | null

created\_bystring

The ID of the entity that created this tool call output.

mcp\_callOpenAI.OutputItemMcpToolCall

An invocation of a tool on an MCP server.

typeenumrequired

The type of the item. Always `mcp_call`.

mcp\_call

idstringrequired

The unique ID of the tool call.

server\_labelstringrequired

The label of the MCP server running the tool.

namestringrequired

The name of the tool that was run.

argumentsstringrequired

A JSON string of the arguments passed to the tool.

outputstring | null

errorobject

The error from the tool call, if any.

statusenum

in\_progresscompletedincompletecallingfailed

approval\_request\_idstring | null

mcp\_list\_toolsOpenAI.OutputItemMcpListTools

A list of tools available on an MCP server.

typeenumrequired

The type of the item. Always `mcp_list_tools`.

mcp\_list\_tools

idstringrequired

The unique ID of the list.

server\_labelstringrequired

The label of the MCP server.

toolsOpenAI.MCPListToolsTool[]required

The tools available on the server.

errorprotocol\_error | tool\_execution\_error | http\_error

 One of the following: 

protocol\_errorOpenAI.RealtimeMCPProtocolError

typeenumrequired

protocol\_error

codeintegerrequired

messagestringrequired

tool\_execution\_errorOpenAI.RealtimeMCPToolExecutionError

typeenumrequired

tool\_execution\_error

messagestringrequired

http\_errorOpenAI.RealtimeMCPHTTPError

typeenumrequired

http\_error

codeintegerrequired

messagestringrequired

mcp\_approval\_requestOpenAI.OutputItemMcpApprovalRequest

A request for human approval of a tool invocation.

typeenumrequired

The type of the item. Always `mcp_approval_request`.

mcp\_approval\_request

idstringrequired

The unique ID of the approval request.

server\_labelstringrequired

The label of the MCP server making the request.

namestringrequired

The name of the tool to run.

argumentsstringrequired

A JSON string of arguments for the tool.

mcp\_approval\_responseOpenAI.OutputItemMcpApprovalResponseResource

A response to an MCP approval request.

typeenumrequired

The type of the item. Always `mcp_approval_response`.

mcp\_approval\_response

idstringrequired

The unique ID of the approval response

approval\_request\_idstringrequired

The ID of the approval request being answered.

approvebooleanrequired

Whether the request was approved.

reasonstring | null

custom\_tool\_callOpenAI.OutputItemCustomToolCallResource

typeenumrequired

The type of the custom tool call. Always `custom_tool_call`.

custom\_tool\_call

idstring

The unique ID of the custom tool call in the OpenAI platform.

call\_idstringrequired

An identifier used to map this custom tool call to a tool call output.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCaller

typeenumrequired

direct

programOpenAI.ProgramToolCallCaller

typeenumrequired

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

namespacestring

The namespace of the custom tool being called.

namestringrequired

The name of the custom tool being called.

inputstringrequired

The input for the custom tool call generated by the model.

asyncboolean

Whether the custom tool call runs asynchronously.

statusenumrequired

in\_progresscompletedincomplete

created\_bystring

The identifier of the actor that created the item.

custom\_tool\_call\_outputOpenAI.OutputItemCustomToolCallOutputResource

typeenumrequired

The type of the custom tool call output. Always `custom_tool_call_output`.

custom\_tool\_call\_output

idstring

The unique ID of the custom tool call output in the OpenAI platform.

call\_idstringrequired

The call ID, used to map this custom tool call output to a custom tool call.

callerdirect | program | null

The execution context that produced this tool call.

 One of the following: 

directOpenAI.DirectToolCallCallerParam

typeenumrequired

The caller type. Always `direct`.

direct

programOpenAI.ProgramToolCallCallerParam

typeenumrequired

The caller type. Always `program`.

program

caller\_idstringrequired

The call ID of the program item that produced this tool call.

outputstring | OpenAI.FunctionAndCustomToolCallOutput[]required

The output from the custom tool call generated by your code. Can be a string or an list of output content.

 One of the following: 

string

OpenAI.FunctionAndCustomToolCallOutput[]

statusenumrequired

in\_progresscompletedincomplete

created\_bystring

The identifier of the actor that created the item.

typeenumrequired

The type of the event. Always `response.reasoning_summary_part.done`.

response.reasoning\_summary\_part.done

item\_idstringrequired

The ID of the item this summary part is associated with.

output\_indexintegerrequired

summary\_indexintegerrequired

statusenum

The completion status of the summary part. Omitted when the part completed normally and set to `incomplete` when generation was interrupted.

incomplete

sequence\_numberintegerrequired

partOpenAI.ResponseReasoningSummaryPartDoneEventPartrequired

typeenumrequired

summary\_text

textstringrequired

typeenumrequired

The type of the event. Always `response.reasoning_summary_text.done`.

response.reasoning\_summary\_text.done

item\_idstringrequired

The ID of the item this summary text is associated with.

output\_indexintegerrequired

summary\_indexintegerrequired

textstringrequired

The full text of the completed reasoning summary.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.reasoning_text.done`.

response.reasoning\_text.done

item\_idstringrequired

The ID of the item this reasoning text is associated with.

output\_indexintegerrequired

content\_indexintegerrequired

textstringrequired

The full text of the completed reasoning content.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.refusal.done`.

response.refusal.done

item\_idstringrequired

The ID of the output item that the refusal text is finalized.

output\_indexintegerrequired

content\_indexintegerrequired

refusalstringrequired

The refusal text that is finalized.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always `response.output_text.done`.

response.output\_text.done

item\_idstringrequired

The ID of the output item that the text content is finalized.

output\_indexintegerrequired

content\_indexintegerrequired

textstringrequired

The text content that is finalized.

sequence\_numberintegerrequired

logprobsOpenAI.ResponseLogProb[]required

The log probabilities of the tokens in the delta.

typeenumrequired

The type of the event. Always `response.web_search_call.completed`.

response.web\_search\_call.completed

output\_indexintegerrequired

item\_idstringrequired

Unique ID for the output item associated with the web search call.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always 'response.image\_generation\_call.completed'.

response.image\_generation\_call.completed

output\_indexintegerrequired

sequence\_numberintegerrequired

item\_idstringrequired

The unique identifier of the image generation item being processed.

typeenumrequired

The type of the event. Always 'response.mcp\_call\_arguments.done'.

response.mcp\_call\_arguments.done

output\_indexintegerrequired

item\_idstringrequired

The unique identifier of the MCP tool call item being processed.

argumentsstringrequired

A JSON string containing the finalized arguments for the MCP tool call.

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always 'response.mcp\_call.completed'.

response.mcp\_call.completed

item\_idstringrequired

The ID of the MCP tool call item that completed.

output\_indexintegerrequired

sequence\_numberintegerrequired

typeenumrequired

The type of the event. Always 'response.mcp\_list\_tools.completed'.

response.mcp\_list\_tools.completed

item\_idstringrequired

The ID of the MCP tool call item that produced this output.

output\_indexintegerrequired

sequence\_numberintegerrequired

typeenumrequired

The event type identifier.

response.custom\_tool\_call\_input.done

sequence\_numberintegerrequired

output\_indexintegerrequired

item\_idstringrequired

Unique identifier for the API item associated with this event.

inputstringrequired

The complete input data for the custom tool call.

Client error

### Body

Content-Type: application/json

errorOpenAI.Errorrequired

codestring | nullrequired

messagestringrequired

paramstring | null

typestring

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

detailsOpenAI.Error[]

Additional errors that contributed to this failure.

additionalInfoobject

Additional structured information about the failure.

debugInfoobject

Diagnostic information supplied by the service for troubleshooting.

Server error

### Body

Content-Type: application/json

errorOpenAI.Errorrequired

codestring | nullrequired

messagestringrequired

paramstring | null

typestring

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

detailsOpenAI.Error[]

Additional errors that contributed to this failure.

additionalInfoobject

Additional structured information about the failure.

debugInfoobject

Diagnostic information supplied by the service for troubleshooting.

## Request

```curl
curl https://api.openai.com/v1/responses/resp_123 \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $OPENAI_API_KEY"
```

```javascript
import OpenAI from "openai";
const client = new OpenAI();

const response = await client.responses.retrieve("resp_123");
console.log(response);
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
for response in client.responses.retrieve(
    response_id="resp_677efb5139a88190b512bc3fef8e535d",
):
  print(response)
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const response = await client.responses.retrieve('resp_677efb5139a88190b512bc3fef8e535d');

console.log(response.id);
```

```go
package main

import (
    "context"
    "fmt"

    "github.com/openai/openai-go"
    "github.com/openai/openai-go/option"
    "github.com/openai/openai-go/responses"
)

func main() {
    client := openai.NewClient(
        option.WithAPIKey("My API Key"),
    )
    response, err := client.Responses.Get(
        context.TODO(),
        "resp_677efb5139a88190b512bc3fef8e535d",
        responses.ResponseGetParams{},
    )
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", response.ID)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.responses.Response;
import com.openai.models.responses.ResponseRetrieveParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        Response response = client.responses().retrieve("resp_677efb5139a88190b512bc3fef8e535d");
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

response = openai.responses.retrieve("resp_677efb5139a88190b512bc3fef8e535d")

puts(response)
```

## Response

```json
{
  "id": "resp_67cb71b351908190a308f3859487620d06981a8637e6bc44",
  "object": "response",
  "created_at": 1741386163,
  "status": "completed",
  "completed_at": 1741386164,
  "error": null,
  "incomplete_details": null,
  "instructions": null,
  "max_output_tokens": null,
  "model": "gpt-4o-2024-08-06",
  "output": [
    {
      "type": "message",
      "id": "msg_67cb71b3c2b0819084d481baaaf148f206981a8637e6bc44",
      "status": "completed",
      "role": "assistant",
      "content": [
        {
          "type": "output_text",
          "text": "Silent circuits hum,
Thoughts emerge in data streams—
Digital dawn breaks.",
          "annotations": []
        }
      ]
    }
  ],
  "parallel_tool_calls": true,
  "previous_response_id": null,
  "reasoning": {
    "effort": null,
    "summary": null
  },
  "store": true,
  "temperature": 1.0,
  "text": {
    "format": {
      "type": "text"
    }
  },
  "tool_choice": "auto",
  "tools": [],
  "top_p": 1.0,
  "truncation": "disabled",
  "usage": {
    "input_tokens": 32,
    "input_tokens_details": {
      "cached_tokens": 0
    },
    "output_tokens": 18,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 50
  },
  "user": null,
  "metadata": {}
}
```