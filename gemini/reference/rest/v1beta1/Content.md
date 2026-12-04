---
title: "Content"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content?hl=zh-cn
---

The content of the response.

Fields

`type`

`Union type`

The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`text`

`object (TextContent)`

`image`

`object (ImageContent)`

`audio`

`object (AudioContent)`

`document`

`object (DocumentContent)`

`video`

`object (VideoContent)`

`thought(deprecated)`

`object (ThoughtContent)`

> This item is deprecated!

`toolCall(deprecated)`

`object (ToolCallContent)`

> This item is deprecated!

`toolResult(deprecated)`

`object (ToolResultContent)`

> This item is deprecated!

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` TextContent ``` |

## TextContent

A text content block.

Fields

`text`

`string`

Required. The text content.

`annotations[]`

`object (Annotation)`

Citation information for model-generated content.

| JSON representation |
| --- |
| ``` Annotation ``` |

## ImageContent

An image content block.

Fields

`mimeTypeString`

`string`

Flexible MIME type string of the image, superseding mimeType = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mimeType" JSON key.

`resolution`

`enum (MediaResolution)`

The resolution of the media.

`data_or_uri`

`Union type`

The image content. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`data`

`string (bytes format)`

The image content.

A base64-encoded string.

`uri`

`string`

The URI of the image.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` MediaResolution ``` |

## AudioContent

An audio content block.

Fields

`mimeTypeString`

`string`

Flexible MIME type string of the audio, superseding mimeType = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mimeType" JSON key.

`channels`

`integer`

The number of audio channels.

`sampleRate`

`integer`

The sample rate of the audio.

`data_or_uri`

`Union type`

The audio content. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`data`

`string (bytes format)`

The audio content.

A base64-encoded string.

`uri`

`string`

The URI of the audio.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` { "mimeTypeString": string, "channels": integer, "sampleRate": integer, // data_or_uri "data": string, "uri": string // Union type } ``` |

## DocumentContent

A document content block.

Fields

`mimeTypeString`

`string`

Flexible MIME type string of the document, superseding mimeType = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mimeType" JSON key.

`data_or_uri`

`Union type`

The document content. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`data`

`string (bytes format)`

The document content.

A base64-encoded string.

`uri`

`string`

The URI of the document.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` { "mimeTypeString": string, // data_or_uri "data": string, "uri": string // Union type } ``` |

## VideoContent

A video content block.

Fields

`mimeTypeString`

`string`

Flexible MIME type string of the video, superseding mimeType = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mimeType" JSON key.

`resolution`

`enum (MediaResolution)`

The resolution of the media.

`name`

`string`

A user-defined name for this content block. Can be referenced by the model in the final response.

`data_or_uri`

`Union type`

The video content. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`data`

`string (bytes format)`

The video content.

A base64-encoded string.

`uri`

`string`

The URI of the video.

End of mutually exclusive fields.

`processing`

`Union type`

How the model processes this video for understanding. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`processingType`

`enum (Processing)`

`processingConfig`

`object (MediaProcessing)`

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` MediaResolution ``` |

## FunctionCallContent

> This item is deprecated!

A function tool call content block.

Fields

`name`

`string`

Required. The name of the tool to call.

`arguments`

`object (Struct)`

Required. The arguments to pass to the function.

| JSON representation |
| --- |
| ``` Struct ``` |

## CodeExecutionCallContent

> This item is deprecated!

code execution content.

Fields

`arguments`

`object (CodeExecutionCallArguments)`

Required. The arguments to pass to the code execution.

| JSON representation |
| --- |
| ``` CodeExecutionCallArguments ``` |

## UrlContextCallContent

> This item is deprecated!

URL context content.

Fields

`arguments`

`object (UrlContextCallArguments)`

Required. The arguments to pass to the URL context.

| JSON representation |
| --- |
| ``` UrlContextCallArguments ``` |

## McpServerToolCallContent

MCPServer tool call content.

Fields

`name`

`string`

Required. The name of the tool which was called.

`serverName`

`string`

Required. The name of the used MCP server.

`arguments`

`object (Struct)`

Required. The JSON object of arguments for the function.

| JSON representation |
| --- |
| ``` Struct ``` |

## GoogleSearchCallContent

> This item is deprecated!

Google Search content.

Fields

`arguments`

`object (GoogleSearchCallArguments)`

Required. The arguments to pass to Google Search.

`searchType`

`enum (SearchType)`

The type of search grounding enabled.

| JSON representation |
| --- |
| ``` GoogleSearchCallArguments ``` |

## FileSearchCallContent

This type has no fields.

> This item is deprecated!

File Search content.

## GoogleMapsCallContent

> This item is deprecated!

Google Maps content.

Fields

`arguments`

`object (GoogleMapsCallArguments)`

The arguments to pass to the Google Maps tool.

| JSON representation |
| --- |
| ``` GoogleMapsCallArguments ``` |

## FunctionResultContent

> This item is deprecated!

A function tool result content block.

Fields

`name`

`string`

The name of the tool that was called.

`isError`

`boolean`

Whether the tool call resulted in an error.

`result`

`Union type`

The result of the tool call. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`structResult`

`object (Struct)`

`contentList`

`object (FunctionResultSubcontentList)`

`stringResult`

`string`

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` Struct ``` |

## FunctionResultSubcontentList

Fields

`contents[]`

`object (FunctionResultSubcontent)`

| JSON representation |
| --- |
| ``` FunctionResultSubcontent ``` |

## FunctionResultSubcontent

Fields

`type`

`Union type`

The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`text`

`object (TextContent)`

`image`

`object (ImageContent)`

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` TextContent ``` |

## CodeExecutionResultContent

> This item is deprecated!

code execution result content.

Fields

`result`

`string`

Required. The output of the code execution.

`isError`

`boolean`

Whether the code execution resulted in an error.

| JSON representation |
| --- |
| ``` { "result": string, "isError": boolean } ``` |

## UrlContextResultContent

> This item is deprecated!

URL context result content.

Fields

`result[]`

`object (UrlContextResult)`

Required. The results of the URL context.

`isError`

`boolean`

Whether the URL context resulted in an error.

| JSON representation |
| --- |
| ``` UrlContextResult ``` |

## GoogleSearchResultContent

> This item is deprecated!

Google Search result content.

Fields

`result[]`

`object (GoogleSearchResult)`

Required. The results of the Google Search.

`isError`

`boolean`

Whether the Google Search resulted in an error.

| JSON representation |
| --- |
| ``` GoogleSearchResult ``` |

## McpServerToolResultContent

MCPServer tool result content.

Fields

`name`

`string`

name of the tool which is called for this specific tool call.

`serverName`

`string`

The name of the used MCP server.

`result`

`Union type`

The output from the MCP server call. Can be simple text or rich content. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`structResult`

`object (Struct)`

`contentList`

`object (FunctionResultSubcontentList)`

`stringResult`

`string`

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` Struct ``` |

## FileSearchResultContent

> This item is deprecated!

File Search result content.

Fields

`result[]`

`object (FileSearchResult)`

The results of the File Search.

| JSON representation |
| --- |
| ``` FileSearchResult ``` |

## GoogleMapsResultContent

> This item is deprecated!

Google Maps result content.

Fields

`result[]`

`object (GoogleMapsResult)`

Required. The results of the Google Maps.

| JSON representation |
| --- |
| ``` GoogleMapsResult ``` |
