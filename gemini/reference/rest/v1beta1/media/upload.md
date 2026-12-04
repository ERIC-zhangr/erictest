---
title: "Method: media.upload"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/media/upload?hl=zh-cn
---

**Full name**: media.upload

Upload a file into a RagCorpus.

### Endpoint

- Upload URI, for media upload requests:

                post

`https://{service-endpoint}/upload/v1beta1/{parent}/ragFiles:upload`

- Metadata URI, for metadata-only requests:

                post

`https://{service-endpoint}/v1beta1/{parent}/ragFiles:upload`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The name of the RagCorpus resource into which to upload the file. Format: `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}`

### Request body

The request body contains data with the following structure:

Fields

`ragFile`

`object (RagFile)`

Required. The RagFile to upload.

`uploadRagFileConfig`

`object (UploadRagFileConfig)`

Required. The config for the RagFiles to be uploaded into the RagCorpus. `VertexRagDataService.UploadRagFile`.

### Response body

Response message for `VertexRagDataService.UploadRagFile`.

If successful, the response body contains data with the following structure:

Fields

`result`

`Union type`

The result of the upload. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`ragFile`

`object (RagFile)`

The RagFile that had been uploaded into the RagCorpus.

`error`

`object (Status)`

The error that occurred while processing the RagFile.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` RagFile ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.ragFiles.upload`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).

## UploadRagFileConfig

Config for uploading RagFile.

Fields

`ragFileChunkingConfig(deprecated)`

`object (RagFileChunkingConfig)`

> This item is deprecated!

Specifies the size and overlap of chunks after uploading RagFile.

`ragFileTransformationConfig`

`object (RagFileTransformationConfig)`

Specifies the transformation config for RagFiles.

`ragFileMetadataConfig(deprecated)`

`object (RagFileMetadataConfig)`

> This item is deprecated!

Optional. Specifies the metadata config for RagFiles. Including paths for metadata schema and metadata. Alteratively, inline metadata schema and metadata can be provided. Deprecated: Not in use.

`ragFileParsingConfig`

`object (RagFileParsingConfig)`

Optional. Specifies the parsing config for RagFiles. RAG will use the default parser if this field is not set.

| JSON representation |
| --- |
| ``` RagFileChunkingConfig ``` |
