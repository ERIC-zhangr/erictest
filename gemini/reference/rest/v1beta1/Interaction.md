---
title: "Interaction"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Interaction?hl=zh-cn
---

Response for InteractionService.CreateInteraction.

Fields

`id`

`string`

Required. Output only. A unique identifier for the interaction completion.

`status`

`enum (Status)`

Required. Output only. The status of the interaction.

`created`

`string`

Required. Output only. The time at which the response was created in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).

`updated`

`string`

Required. Output only. The time at which the response was last updated in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).

`systemInstruction`

`string`

System instruction for the interaction.

`tools[]`

`object (Tool)`

A list of tool declarations the model may call during interaction.

`usage`

`object (Usage)`

Output only. Statistics on the interaction request's token usage.

`responseModalities[](deprecated)`

`enum (ResponseModality)`

> This item is deprecated!

The requested modalities of the response (TEXT, IMAGE, AUDIO).

`responseMimeType(deprecated)`

`string`

> This item is deprecated!

The mime type of the response. This is required if responseFormat is set.

`previousInteractionId`

`string`

The id of the previous interaction, if any.

`environmentId`

`string`

Output only. The environment id for the interaction. Only populated if environment config is set in the request.

`steps[]`

`object (Step)`

Required. Output only. The steps that make up the interaction, when included in the response.

`safetySettings[]`

`object (SafetySetting)`

Safety settings for the interaction.

`labels`

`map (key: string, value: string)`

The labels with user-defined metadata for the request.

label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. label values are optional. label keys must start with a letter.

`errors[]`

`object (Error)`

Output only. Diagnostic faults / platform errors recorded on the interaction.

`input`

`Union type`

The input for the interaction. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`contentList(deprecated)`

`object (ContentList)`

> This item is deprecated!

The inputs for the interaction.

`stringContent`

`string`

A string input for the interaction, it will be processed as a single text input.

`turnList(deprecated)`

`object (TurnList)`

> This item is deprecated!

The turns for the interaction.

`stepList`

`object (StepList)`

Input only. The steps for the interaction.

`content`

`object (Content)`

The content for the interaction.

End of mutually exclusive fields.

`response_format_config`

`Union type`

Enforces that the generated response is a JSON object that complies with the JSON schema specified in this field. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`responseFormatList`

`object (ResponseFormatList)`

`responseFormatSingleton`

`object (ResponseFormat)`

End of mutually exclusive fields.

`request_type`

`Union type`

The request type for the interaction. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`modelInteraction`

`object (ModelInteraction)`

Interaction for generating the completion using models.

`agentInteraction`

`object (AgentInteraction)`

Interaction for generating the completion using agents.

End of mutually exclusive fields.

`environment`

`Union type`

The environment configuration for the interaction. Can be an object specifying remote environment sources or a string referencing an existing environment ID. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`envId`

`string`

The environment id for the interaction. Can be 'remote' for default environment.

`remoteEnvironment`

`object (EnvironmentConfig)`

`localEnvironment`

`object (LocalEnvironmentConfig)`

The agent's environment lives on the client connection: its built-in environment operations (filesystem ops and running commands) are yielded to the client to execute, instead of running in a server-managed sandbox. Mutually exclusive with `remoteEnvironment`. (Independent of any client-declared function tools, which are always executed on the client regardless of this field.)

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` Status ``` |

## Tool

A tool that can be used by the model.

Fields

`type`

`Union type`

The tool to use. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`function`

`object (Function)`

A function that can be used by the model.

`codeExecution`

`object (CodeExecution)`

A tool that can be used by the model to execute code.

`urlContext`

`object (UrlContext)`

A tool that can be used by the model to fetch URL context.

`computerUse`

`object (ComputerUse)`

Tool to support the model interacting directly with the computer.

`mcpServer`

`object (McpServer)`

A MCPServer is a server that can be called by the model to perform actions.

`googleSearch`

`object (GoogleSearch)`

A tool that can be used by the model to search Google.

`fileSearch`

`object (FileSearch)`

A tool that can be used by the model to search files.

`googleMaps`

`object (GoogleMaps)`

A tool that can be used by the model to search Google Maps.

`retrieval`

`object (Retrieval)`

A tool that can be used by the model to retrieve files.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` Function ``` |

## Function

A tool that can be used by the model.

Fields

`name`

`string`

The name of the function.

`description`

`string`

A description of the function.

`parameters`

`object (Value)`

The JSON Schema for the function's parameters.

Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced.

| JSON representation |
| --- |
| ``` Value ``` |

## CodeExecution

This type has no fields.

A tool that can be used by the model to execute code.

## UrlContext

This type has no fields.

A tool that can be used by the model to fetch URL context.

## ComputerUse

A tool that can be used by the model to interact with the computer.

Fields

`environment`

`enum (Environment)`

The environment being operated.

`excludedPredefinedFunctions[]`

`string`

The list of predefined functions that are excluded from the model call.

`enablePromptInjectionDetection`

`boolean`

Whether enable the prompt injection detection check on computer-use request.

`disabledSafetyPolicies[]`

`enum (SafetyPolicy)`

Optional. disabled safety policies for computer use.

| JSON representation |
| --- |
| ``` Environment ``` |

## Environment

Represents the environment being operated, such as a web browser.

| Enums |  |
| --- | --- |
| `ENVIRONMENT_UNSPECIFIED` | Defaults to browser. |
| `BROWSER` | Operates in a web browser. |
| `MOBILE` | Operates in a mobile environment. |
| `DESKTOP` | Operates in a desktop environment. |

## SafetyPolicy

| Enums |  |
| --- | --- |
| `SAFETY_POLICY_UNSPECIFIED` | Unspecified safety policy. |
| `FINANCIAL_TRANSACTIONS` | Safety policy for financial transactions. |
| `SENSITIVE_DATA_MODIFICATION` | Safety policy for sensitive data modification. |
| `COMMUNICATION_TOOL` | Safety policy for communication tools (e.g. Gmail, Chat, Meet). |
| `ACCOUNT_CREATION` | Safety policy for account creation. |
| `DATA_MODIFICATION` | Safety policy for data modification. |
| `USER_CONSENT_MANAGEMENT` | Safety policy for user consent management. |
| `LEGAL_TERMS_AND_AGREEMENTS` | Safety policy for legal terms and agreements. |

## McpServer

A MCPServer is a server that can be called by the model to perform actions.

Fields

`name`

`string`

The name of the MCPServer.

`headers`

`map (key: string, value: string)`

Optional: Fields for authentication headers, timeouts, etc., if needed.

`allowedTools[]`

`object (AllowedTools)`

The allowed tools.

`transport`

`Union type`

The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`url`

`string`

The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp"

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` AllowedTools ``` |

## AllowedTools

The configuration for allowed tools.

Fields

`mode`

`enum (ToolChoiceType)`

The mode of the tool choice.

`tools[]`

`string`

The names of the allowed tools.

| JSON representation |
| --- |
| ``` ToolChoiceType ``` |

## ToolChoiceType

The type of tool choice.

| Enums |  |
| --- | --- |
| `TOOL_CHOICE_TYPE_UNSPECIFIED` | Default value. This value is unused. |
| `AUTO` | Auto tool choice. |
| `ANY` | Any tool choice. |
| `NONE` | No tool choice. |
| `VALIDATED` | Validated tool choice. |

## GoogleSearch

A tool that can be used by the model to search Google.

Fields

`searchTypes[]`

`enum (SearchType)`

The types of search grounding to enable.

| JSON representation |
| --- |
| ``` SearchType ``` |

## FileSearch

A tool that can be used by the model to search files.

Fields

`fileSearchStoreNames[]`

`string`

The file search store names to search.

`topK`

`integer`

The number of semantic retrieval chunks to retrieve.

`metadataFilter`

`string`

metadata filter to apply to the semantic retrieval documents and chunks.

| JSON representation |
| --- |
| ``` { "fileSearchStoreNames": [ string ], "topK": integer, "metadataFilter": string } ``` |

## GoogleMaps

A tool that can be used by the model to call Google Maps.

Fields

`enableWidget`

`boolean`

Whether to return a widget context token in the tool call result of the response.

`latitude`

`number`

The latitude of the user's location.

`longitude`

`number`

The longitude of the user's location.

| JSON representation |
| --- |
| ``` { "enableWidget": boolean, "latitude": number, "longitude": number } ``` |

## Retrieval

A tool that can be used by the model to retrieve files.

Fields

`retrievalTypes[]`

`enum (RetrievalType)`

The types of file retrieval to enable.

`vertexAiSearchConfig`

`object (VertexAISearchConfig)`

Used to specify configuration for VertexAISearch.

`exaAiSearchConfig`

`object (ExaAISearchConfig)`

Used to specify configuration for ExaAISearch.

`parallelAiSearchConfig`

`object (ParallelAISearchConfig)`

Used to specify configuration for ParallelAISearch.

`ragStoreConfig`

`object (RagStoreConfig)`

Used to specify configuration for RagStore.

| JSON representation |
| --- |
| ``` RetrievalType ``` |

## VertexAISearchConfig

Used to specify configuration for VertexAISearch.

Fields

`engine`

`string`

Optional. Used to specify Agent Platform Search engine.

`datastores[]`

`string`

Optional. Used to specify Agent Platform Search datastores.

| JSON representation |
| --- |
| ``` { "engine": string, "datastores": [ string ] } ``` |

## ExaAISearchConfig

Used to specify configuration for ExaAISearch.

Fields

`apiKey`

`string`

Required. The API key for ExaAiSearch.

`customConfig`

`object (Struct format)`

Optional. This field can be used to pass any parameter from the Exa.ai Search API.

| JSON representation |
| --- |
| ``` { "apiKey": string, "customConfig": { object } } ``` |

## ParallelAISearchConfig

Used to specify configuration for ParallelAISearch.

Fields

`apiKey`

`string`

Optional. The API key for ParallelAiSearch.

`customConfig`

`object (Struct format)`

Optional. Custom configs for ParallelAiSearch.

| JSON representation |
| --- |
| ``` { "apiKey": string, "customConfig": { object } } ``` |

## RagStoreConfig

Use to specify configuration for RAG Store.

Fields

`ragResources[]`

`object (RagResource)`

Optional. The representation of the rag source.

`similarityTopK(deprecated)`

`integer`

> This item is deprecated!

Optional. Number of top k results to return from the selected corpora.

`vectorDistanceThreshold(deprecated)`

`number`

> This item is deprecated!

Optional. Only return results with vector distance smaller than the threshold.

`ragRetrievalConfig`

`object (RagRetrievalConfig)`

Optional. The retrieval config for the Rag query.

| JSON representation |
| --- |
| ``` RagResource ``` |

## RagResource

The definition of the Rag resource.

Fields

`ragCorpus`

`string`

Optional. RagCorpora resource name.

`ragFileIds[]`

`string`

Optional. ragFileId. The files should be in the same ragCorpus set in ragCorpus field.

| JSON representation |
| --- |
| ``` { "ragCorpus": string, "ragFileIds": [ string ] } ``` |

## RagRetrievalConfig

Specifies the context retrieval config.

Fields

`topK`

`integer`

Optional. The number of contexts to retrieve.

`hybridSearch`

`object (HybridSearch)`

Optional. Config for Hybrid Search.

`filter`

`object (Filter)`

Optional. Config for filters.

`ranking`

`object (Ranking)`

Optional. Config for ranking and reranking.

| JSON representation |
| --- |
| ``` HybridSearch ``` |

## HybridSearch

Config for Hybrid Search.

Fields

`alpha`

`number`

Optional. Alpha value controls the weight between dense and sparse vector search results.

| JSON representation |
| --- |
| ``` { "alpha": number } ``` |

## Filter

Config for filters.

Fields

`metadataFilter`

`string`

Optional. String for metadata filtering.

`vector_db_threshold`

`Union type`

Filter contexts retrieved from the vector DB based on either vector distance or vector similarity. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`vectorDistanceThreshold`

`number`

Optional. Only returns contexts with vector distance smaller than the threshold.

`vectorSimilarityThreshold`

`number`

Optional. Only returns contexts with vector similarity larger than the threshold.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` { "metadataFilter": string, // vector_db_threshold "vectorDistanceThreshold": number, "vectorSimilarityThreshold": number // Union type } ``` |

## Ranking

Config for ranking and reranking.

Fields

`ranking_config`

`Union type`

Config options for ranking. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`rankService`

`object (RankService)`

Config for Rank service.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` RankService ``` |

## RankService

Config for Rank service.

Fields

`modelName`

`string`

Optional. The model name of the rank service.

| JSON representation |
| --- |
| ``` { "modelName": string } ``` |

## StepList

A list of Steps.

Fields

`steps[]`

`object (Step)`

The steps of the list.

| JSON representation |
| --- |
| ``` Step ``` |

## ResponseFormatList

Fields

`responseFormats[]`

`object (ResponseFormat)`

| JSON representation |
| --- |
| ``` ResponseFormat ``` |

## ResponseFormat

Fields

`type`

`Union type`

The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`audio`

`object (AudioResponseFormat)`

`text`

`object (TextResponseFormat)`

`image`

`object (ImageResponseFormat)`

`video`

`object (VideoResponseFormat)`

`structValue`

`object (Struct)`

Multi-discriminator values is already enabled in GAOS

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` AudioResponseFormat ``` |

## AudioResponseFormat

Configuration for audio output format.

Fields

`mimeType`

`enum (MimeType)`

The MIME type of the audio output.

`delivery`

`enum (Delivery)`

The delivery mode for the audio output.

`sampleRate`

`integer`

Sample rate in Hz.

`bitRate`

`integer`

Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus).

| JSON representation |
| --- |
| ``` MimeType ``` |

## MimeType

Supported MIME types for audio output.

| Enums |  |
| --- | --- |
| `TYPE_UNSPECIFIED` | Default value. This value is unused. |
| `TYPE_MP3` | MP3 audio format. |
| `TYPE_OGG_OPUS` | OGG Opus audio format. |
| `TYPE_L16` | Raw PCM (L16) audio format. |
| `TYPE_WAV` | WAV audio format. |
| `TYPE_ALAW` | A-law audio format. |
| `TYPE_MULAW` | Mu-law audio format. |

## Delivery

Delivery mode for audio output.

| Enums |  |
| --- | --- |
| `DELIVERY_UNSPECIFIED` | Default value. This value is unused. |
| `INLINE` | Audio data is returned inline in the response. |
| `URI` | Audio data is returned as a URI. |

## TextResponseFormat

Configuration for text output format.

Fields

`mimeType`

`enum (MimeType)`

The MIME type of the text output.

`schema`

`object (Struct)`

The JSON schema that the output should conform to. Only applicable when mimeType is application/json.

Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced; validate these in your application. `minItems` and `maxItems` are enforced. Schemas that are too complex to enforce (for example, large `maxItems` on nested arrays) return a 400 INVALID_ARGUMENT error.

| JSON representation |
| --- |
| ``` MimeType ``` |

## MimeType

Supported MIME types for text output.

| Enums |  |
| --- | --- |
| `TYPE_UNSPECIFIED` | Default value. This value is unused. |
| `TYPE_APPLICATION_JSON` | JSON output format. |
| `TYPE_TEXT_PLAIN` | Plain text output format. |

## ImageResponseFormat

Configuration for image output format.

Fields

`mimeType`

`enum (MimeType)`

The MIME type of the image output.

`delivery`

`enum (Delivery)`

The delivery mode for the image output.

`aspectRatio`

`enum (AspectRatio)`

The aspect ratio for the image output.

`imageSize`

`enum (ImageSize)`

The size of the image output.

| JSON representation |
| --- |
| ``` MimeType ``` |

## MimeType

Supported MIME types for image output.

| Enums |  |
| --- | --- |
| `TYPE_UNSPECIFIED` | Default value. This value is unused. |
| `TYPE_JPEG` | JPEG image format. |

## Delivery

Delivery mode for image output.

| Enums |  |
| --- | --- |
| `DELIVERY_UNSPECIFIED` | Default value. This value is unused. |
| `INLINE` | Image data is returned inline in the response. |
| `URI` | Image data is returned as a URI. |

## AspectRatio

Supported aspect ratios for image output.

| Enums |  |
| --- | --- |
| `ASPECT_RATIO_UNSPECIFIED` | Default value. This value is unused. |
| `ASPECT_RATIO_ONE_BY_ONE` | 1:1 aspect ratio. |
| `ASPECT_RATIO_TWO_BY_THREE` | 2:3 aspect ratio. |
| `ASPECT_RATIO_THREE_BY_TWO` | 3:2 aspect ratio. |
| `ASPECT_RATIO_THREE_BY_FOUR` | 3:4 aspect ratio. |
| `ASPECT_RATIO_FOUR_BY_THREE` | 4:3 aspect ratio. |
| `ASPECT_RATIO_FOUR_BY_FIVE` | 4:5 aspect ratio. |
| `ASPECT_RATIO_FIVE_BY_FOUR` | 5:4 aspect ratio. |
| `ASPECT_RATIO_NINE_BY_SIXTEEN` | 9:16 aspect ratio. |
| `ASPECT_RATIO_SIXTEEN_BY_NINE` | 16:9 aspect ratio. |
| `ASPECT_RATIO_TWENTY_ONE_BY_NINE` | 21:9 aspect ratio. |
| `ASPECT_RATIO_ONE_BY_EIGHT` | 1:8 aspect ratio. |
| `ASPECT_RATIO_EIGHT_BY_ONE` | 8:1 aspect ratio. |
| `ASPECT_RATIO_ONE_BY_FOUR` | 1:4 aspect ratio. |
| `ASPECT_RATIO_FOUR_BY_ONE` | 4:1 aspect ratio. |

## ImageSize

Supported image sizes for image output.

| Enums |  |
| --- | --- |
| `IMAGE_SIZE_UNSPECIFIED` | Default value. This value is unused. |
| `IMAGE_SIZE_FIVE_TWELVE` | 512px image size. |
| `IMAGE_SIZE_ONE_K` | 1K image size. |
| `IMAGE_SIZE_TWO_K` | 2K image size. |
| `IMAGE_SIZE_FOUR_K` | 4K image size. |

## VideoResponseFormat

Configuration for video output format.

Fields

`delivery`

`enum (Delivery)`

The delivery mode for the video output.

`gcsUri`

`string`

The Cloud Storage URI to store the video output. Required for Vertex if delivery mode is URI.

`aspectRatio`

`enum (AspectRatio)`

The aspect ratio for the video output.

`duration`

`string (Duration format)`

The duration for the video output.

A duration in seconds with up to nine fractional digits, ending with '`s`'. Example: `"3.5s"`.

`resolution`

`enum (Resolution)`

The video output resolution. Defaults to 720p.

| JSON representation |
| --- |
| ``` Delivery ``` |

## Delivery

Delivery mode for video output.

| Enums |  |
| --- | --- |
| `DELIVERY_UNSPECIFIED` | Default value. This value is unused. |
| `INLINE` | Video data is returned inline in the response. |
| `URI` | Video data is returned as a URI. |

## AspectRatio

Supported aspect ratios for video output.

| Enums |  |
| --- | --- |
| `ASPECT_RATIO_UNSPECIFIED` | Default value. This value is unused. |
| `ASPECT_RATIO_SIXTEEN_BY_NINE` | 16:9 aspect ratio. |
| `ASPECT_RATIO_NINE_BY_SIXTEEN` | 9:16 aspect ratio. |

## Resolution

Supported resolutions for video output.

| Enums |  |
| --- | --- |
| `RESOLUTION_UNSPECIFIED` | Default value. This value is unused. |
| `RESOLUTION_THREE_SIXTY_P` | 360p resolution. |
| `RESOLUTION_SEVEN_TWENTY_P` | 720p resolution. |
| `RESOLUTION_TEN_EIGHTY_P` | 1080p resolution. |
| `RESOLUTION_FOUR_K` | 4K resolution. |

## ModelInteraction

Interaction for generating the completion using models.

Fields

`model`

`string`

The name of the `Model` used for generating the completion.

`generationConfig`

`object (GenerationConfig)`

Input only. Configuration parameters for the model interaction.

| JSON representation |
| --- |
| ``` GenerationConfig ``` |

## GenerationConfig

Configuration parameters for model interactions.

Fields

`temperature(deprecated)`

`number`

> This item is deprecated!

Controls the randomness of the output.

`topP(deprecated)`

`number`

> This item is deprecated!

The maximum cumulative probability of tokens to consider when sampling.

`seed`

`integer`

Seed used in decoding for reproducibility.

`stopSequences[]`

`string`

A list of character sequences that will stop output interaction.

`thinkingLevel`

`enum (ThinkingLevel)`

The level of thought tokens that the model should generate.

`thinkingSummaries`

`enum (ThinkingSummaries)`

Whether to include thought summaries in the response.

`maxOutputTokens`

`integer`

The maximum number of tokens to include in the response.

`imageConfig(deprecated)`

`object (ImageConfig)`

> This item is deprecated!

Configuration for image interaction.

`videoConfig`

`object (VideoConfig)`

Configuration for video generation.

`transcriptionConfig`

`object (TranscriptionConfig)`

Optional. Configuration for speech recognition (transcription). If present, ASR is enabled.

`tool_choice`

`Union type`

The tool choice configuration. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`toolChoiceMode`

`enum (ToolChoiceType)`

The mode of the tool choice.

`toolChoiceConfig`

`object (ToolChoiceConfig)`

The config for the tool choice.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` ThinkingLevel ``` |

## ToolChoiceConfig

The tool choice configuration containing allowed tools.

Fields

`allowedTools`

`object (AllowedTools)`

The allowed tools.

| JSON representation |
| --- |
| ``` AllowedTools ``` |

## ThinkingLevel

The level of thought tokens that the model should generate.

| Enums |  |
| --- | --- |
| `THINKING_LEVEL_UNSPECIFIED` | Default value. This value is unused. |
| `THINKING_LEVEL_MINIMAL` | Little to no thinking. |
| `THINKING_LEVEL_LOW` | Low thinking level. |
| `THINKING_LEVEL_MEDIUM` | Medium thinking level. |
| `THINKING_LEVEL_HIGH` | High thinking level. |
| `THINKING_LEVEL_XHIGH` | Extra high thinking level, above `high`. |

## ThinkingSummaries

Whether to include thought summaries in the response.

| Enums |  |
| --- | --- |
| `THINKING_SUMMARIES_UNSPECIFIED` | Default value. This value is unused. |
| `THINKING_SUMMARIES_AUTO` | Auto thinking summaries. |
| `THINKING_SUMMARIES_NONE` | No thinking summaries. |

## ImageConfig

> This item is deprecated!

The configuration for image interaction.

Fields

`aspectRatio`

`string`

The aspect ratio of the image to generate. Supported aspect ratios: 1:1, 2:3, 3:2, 3:4, 4:3, 9:16, 16:9, 21:9.

If not specified, the model will choose a default aspect ratio based on any reference images provided.

`imageSize`

`string`

Specifies the size of generated images. Supported values are `1K`, `2K`, `4K`. If not specified, the model will use default value `1K`.

| JSON representation |
| --- |
| ``` { "aspectRatio": string, "imageSize": string } ``` |

## VideoConfig

Configuration options for video generation.

Fields

`task`

`enum (Task)`

Optional task mode for video generation. If not specified, the model automatically determines the appropriate mode based on the provided text prompt and input media.

| JSON representation |
| --- |
| ``` Task ``` |

## Task

Supported video generation tasks.

| Enums |  |
| --- | --- |
| `TASK_UNSPECIFIED` | Unspecified task. The task is inferred from the input prompt and media. |
| `TEXT_TO_VIDEO` | Generates video solely from a text prompt. |
| `IMAGE_TO_VIDEO` | Generates video from one or two source images. The first image defines the starting frame, and the optional second image defines the ending frame. |
| `REFERENCE_TO_VIDEO` | Generates video using reference media (such as images, audio, or video). |
| `EDIT` | Modifies an existing input video. |
| `EXTEND` | Extends an existing input video. |

## TranscriptionConfig

Configuration for speech recognition (transcription).

Fields

`languageCodes[]`

`string`

Optional. BCP-47 language codes providing hints about the languages present in the audio. If omitted or empty, defaults to automatic language detection.

`customVocabulary[]`

`string`

Optional. A list of custom vocabulary phrases to bias the speech recognition model toward recognizing specific terms.

`timestampGranularities[](deprecated)`

`string`

> This item is deprecated!

Optional. The granularity of timestamps to include in the transcription output. Supported values: "word". If empty, no timestamps are generated.

`diarizationMode(deprecated)`

`string`

> This item is deprecated!

Optional. Configures speaker diarization. Supported values: "speaker".

`adaptationPhrases[](deprecated)`

`string`

> This item is deprecated!

Optional. A list of phrases to bias the ASR model towards.

| JSON representation |
| --- |
| ``` { "languageCodes": [ string ], "customVocabulary": [ string ], "timestampGranularities": [ string ], "diarizationMode": string, "adaptationPhrases": [ string ] } ``` |

## AgentInteraction

Interaction for generating the completion using agents.

Fields

`agent`

`string`

The name of the `Agent` used for generating the completion.

`agent_config`

`Union type`

Configuration parameters for the agent interaction. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`dynamicConfig`

`object (DynamicAgentConfig)`

`deepResearchConfig`

`object (DeepResearchAgentConfig)`

`codeMenderConfig`

`object (CodeMenderAgentConfig)`

`antigravityConfig`

`object (AntigravityAgentConfig)`

Antigravity agent configuration. This configuration is session-level settings that are passed to the agent runtime on a per-request basis.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` DynamicAgentConfig ``` |

## DynamicAgentConfig

Configuration for dynamic agents.

Fields

`config`

`object (Struct)`

For agents that are not supported statically in the API definition.

| JSON representation |
| --- |
| ``` Struct ``` |

## DeepResearchAgentConfig

Configuration for the Deep Research agent.

Fields

`thinkingSummaries`

`enum (ThinkingSummaries)`

Whether to include thought summaries in the response.

`visualization`

`enum (VisualizationMode)`

Whether to include visualizations in the response.

`collaborativePlanning`

`boolean`

Enables human-in-the-loop planning for the Deep Research agent. If set to true, the Deep Research agent will provide a research plan in its response. The agent will then proceed only if the user confirms the plan in the next turn.

`enableBigqueryTool`

`boolean`

Enables bigquery tool for the Deep Research agent.

| JSON representation |
| --- |
| ``` ThinkingSummaries ``` |

## VisualizationMode

Enum for visualization mode. Eventually we will support an interactive mode where the user can choose whether to include HTML visualizations in the response.

| Enums |  |
| --- | --- |
| `UNSPECIFIED` | The default visualization mode. Will default to AUTO. |
| `OFF` | Do not include visualizations. |
| `AUTO` | Automatically include visualizations. |

## CodeMenderAgentConfig

Configuration for the CodeMender agent.

Fields

`sessionId`

`string`

Parameter for grouping multiple interactions that belong to the same CodeMender session.

`sessionConfig`

`object (SessionConfig)`

Optional session-specific configurations to override default agent behavior.

`model`

`string`

The name of the model to use for the CodeMender agent. One CodeMender session will only use one model.

`request`

`Union type`

CodeMender's request type. Set exactly one of find_request/fix_request only on the first round to start a session; on subsequent rounds (e.g. submitting tool results), leave this unset and identify the session via session_id. This oneof is intentionally not a subtype_source discriminator so it can be omitted on resume rounds. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`findRequest`

`object (FindRequest)`

Parameters for finding vulnerabilities.

`fixRequest`

`object (FixRequest)`

Parameters for fixing vulnerabilities.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` SessionConfig ``` |

## SessionConfig

The configuration of CodeMender sessions.

Fields

`maxRounds`

`integer`

The maximum number of interaction rounds the agent is allowed to perform before reaching a timeout.

| JSON representation |
| --- |
| ``` { "maxRounds": integer } ``` |

## FindRequest

Request parameters specific to FIND sessions, used for discovering vulnerabilities in a codebase.

Fields

`sourceFiles[]`

`object (FileContent)`

A list of source files to provide as context for the scan.

`findingId`

`string`

The identifier of a specific finding to verify. This is primarily used in VERIFY mode to focus the agent's execution-based validation on a single vulnerability.

`description`

`string`

Additional context or custom instructions provided by the user to guide the vulnerability analysis.

`mode`

`enum (Mode)`

The mode of the find session.

| JSON representation |
| --- |
| ``` FileContent ``` |

## FileContent

Content of a single file in the codebase.

Fields

`path`

`string`

The relative path of the file from the project root.

`content`

`string`

The UTF-8 encoded text content of the file.

| JSON representation |
| --- |
| ``` { "path": string, "content": string } ``` |

## Mode

Defines the depth and thoroughness of the find session.

| Enums |  |
| --- | --- |
| `MODE_UNSPECIFIED` | Default value. This value is unused. |
| `MODE_SCAN` | Fast scan using only the initial classifier. |
| `MODE_VERIFY` | Performs classification followed by detailed investigation. |

## FixRequest

Request parameters specific to FIX sessions, used for generating and validating security patches.

Fields

`sourceFiles[]`

`object (FileContent)`

A list of source files providing context for the remediation. These files are typically the ones containing the identified vulnerability.

`findingId`

`string`

The identifier of the specific security finding to be remediated. This id maps to a previously discovered vulnerability.

`description`

`string`

Additional context or custom instructions provided by the user to guide the patch generation process.

| JSON representation |
| --- |
| ``` FileContent ``` |

## AntigravityAgentConfig

Configuration for the Antigravity agent runtime. Provides server-side control over the agent's execution environment and tool configuration.

Fields

`maxTotalTokens`

`string (int64 format)`

Max total tokens for the agent run.

`model_config`

`Union type`

The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`model`

`string`

The model to use for agent reasoning.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` { "maxTotalTokens": string, // model_config "model": string // Union type } ``` |

## EnvironmentConfig

Configuration for a custom environment.

Fields

`sources[]`

`object (Source)`

`environmentId`

`string`

Optional. The environment id for the interaction. If specified, the request will update the existing environment instead of creating a new one; creation-only fields (`env` and `sources`) cannot be updated when resuming an existing environment.

`network`

`Union type`

Network configuration for the environment. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`networkAllowlist`

`object (EnvironmentNetworkEgressAllowlist)`

Allow only specific domains.

`networkMode`

`enum (NetworkMode)`

Network egress mode.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` Source ``` |

## Source

A source to be mounted into the environment.

Fields

`type`

`enum (Type)`

`source`

`string`

The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path.

`target`

`string`

Where the source should appear in the environment.

`content`

`string`

The inline content if `type` is `INLINE`.

`encoding`

`string`

Optional encoding for inline content (e.g. `base64`).

| JSON representation |
| --- |
| ``` Type ``` |

## Type

| Enums |  |
| --- | --- |
| `TYPE_UNSPECIFIED` |  |
| `GCS` | A Cloud Storage bucket. |
| `INLINE` | Inline content. |
| `REPOSITORY` | A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://). |
| `SKILL_REGISTRY` | A skill resource from the Skill Registry service. Skill: projects/{project}/locations/{location}/skills/{skill} SkillRevision: projects/{project}/locations/{location}/skills/{skill}/revisions/{revision} Support mounting all skills under a project: projects/{project}/locations/{location}/skills. |

## EnvironmentNetworkEgressAllowlist

Network egress configuration for the environment.

Fields

`allowlist[]`

`object (EgressRule)`

List of allowed domains and their configurations. Set to `"disabled"` to block all network egress.

| JSON representation |
| --- |
| ``` EgressRule ``` |

## EgressRule

A single domain allowlist rule with optional header injection.

Fields

`domain`

`string`

domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains.

`transform`

`map (key: string, value: string)`

headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). value: header value (e.g., "Bearer your-token").

| JSON representation |
| --- |
| ``` { "domain": string, "transform": { string: string, ... } } ``` |

## NetworkMode

Network egress mode for non-allowlist configurations.

| Enums |  |
| --- | --- |
| `NETWORK_MODE_UNSPECIFIED` | Default value. Unused. |
| `DISABLED` | All network egress is blocked. |

## LocalEnvironmentConfig

This type has no fields.

Configuration for an environment that lives on the client connection rather than in a server-managed sandbox.

When set (via Interaction.local_environment), the agent's filesystem and shell are treated as living on the client: the agent's built-in environment operations (e.g. reading/listing/editing files and running commands) are suspended on the server and yielded back to the client to execute, with their results returned on a subsequent turn. This is mutually exclusive with a server-managed `EnvironmentConfig` (remoteEnvironment), since the environment is either on the client or in a server sandbox, never both.

This governs only the agent's built-in environment. client-declared function tools are always executed on the client regardless of this field.

## SafetySetting

A safety setting that affects the safety-blocking behavior.

A `SafetySetting` consists of a harm `category` and a `threshold` for that category.

Fields

`type`

`enum (HarmCategory)`

Required. The type of harm category to be blocked.

`threshold`

`enum (HarmBlockThreshold)`

Required. The threshold for blocking content. If the harm probability exceeds this threshold, the content will be blocked.

`method`

`enum (HarmBlockMethod)`

Optional. The method for blocking content. If not specified, the default behavior is to use the probability score.

| JSON representation |
| --- |
| ``` HarmCategory ``` |

## HarmCategory

Harm categories that can be detected in user input and model responses.

| Enums |  |
| --- | --- |
| `HARM_CATEGORY_UNSPECIFIED` | Default value. This value is unused. |
| `HARM_CATEGORY_HATE_SPEECH` | Content that promotes violence or incites hatred against individuals or groups based on certain attributes. |
| `HARM_CATEGORY_DANGEROUS_CONTENT` | Content that promotes, facilitates, or enables dangerous activities. |
| `HARM_CATEGORY_HARASSMENT` | Abusive, threatening, or content intended to bully, torment, or ridicule. |
| `HARM_CATEGORY_SEXUALLY_EXPLICIT` | Content that contains sexually explicit material. |
| `HARM_CATEGORY_CIVIC_INTEGRITY` | Deprecated: Election filter is not longer supported. The harm category is civic integrity. > This item is deprecated! |
| `HARM_CATEGORY_IMAGE_HATE` | Images that contain hate speech. |
| `HARM_CATEGORY_IMAGE_DANGEROUS_CONTENT` | Images that contain dangerous content. |
| `HARM_CATEGORY_IMAGE_HARASSMENT` | Images that contain harassment. |
| `HARM_CATEGORY_IMAGE_SEXUALLY_EXPLICIT` | Images that contain sexually explicit content. |
| `HARM_CATEGORY_JAILBREAK` | Prompts designed to bypass safety filters. |

## HarmBlockThreshold

Thresholds for blocking content based on harm probability.

| Enums |  |
| --- | --- |
| `HARM_BLOCK_THRESHOLD_UNSPECIFIED` | The harm block threshold is unspecified. |
| `BLOCK_LOW_AND_ABOVE` | Block content with a low harm probability or higher. |
| `BLOCK_MEDIUM_AND_ABOVE` | Block content with a medium harm probability or higher. |
| `BLOCK_ONLY_HIGH` | Block content with a high harm probability. |
| `BLOCK_NONE` | Do not block any content, regardless of its harm probability. |
| `OFF` | Turn off the safety filter entirely. |

## HarmBlockMethod

The method for blocking content.

| Enums |  |
| --- | --- |
| `HARM_BLOCK_METHOD_UNSPECIFIED` | The harm block method is unspecified. |
| `SEVERITY` | The harm block method uses both probability and severity scores. |
| `PROBABILITY` | The harm block method uses the probability score. |
