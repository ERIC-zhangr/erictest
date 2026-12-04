---
title: "RagFileMetadataConfig"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileMetadataConfig?hl=zh-cn
---

metadata config for RagFile.

Fields

`metadata_schema_source`

`Union type`

Specifies the metadata schema source. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`gcsMetadataSchemaSource`

`object (GcsSource)`

Google Cloud Storage location. Supports importing individual files as well as entire Google Cloud Storage directories. Sample formats: - `gs://bucketName/my_directory/objectName/metadataSchema.json` - `gs://bucketName/my_directory` If the user provides a directory, the metadata schema will be read from the files that ends with "metadataSchema.json" in the directory.

`googleDriveMetadataSchemaSource`

`object (GoogleDriveSource)`

Google Drive location. Supports importing individual files as well as Google Drive folders. If the user provides a folder, the metadata schema will be read from the files that ends with "metadataSchema.json" in the directory.

`inlineMetadataSchemaSource`

`string`

Inline metadata schema source. Must be a JSON string.

End of mutually exclusive fields.

`metadata_source`

`Union type`

Specifies the metadata source. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`gcsMetadataSource`

`object (GcsSource)`

Google Cloud Storage location. Supports importing individual files as well as entire Google Cloud Storage directories. Sample formats: - `gs://bucketName/my_directory/objectName/metadata.json` - `gs://bucketName/my_directory` If the user provides a directory, the metadata will be read from the files that ends with "metadata.json" in the directory.

`googleDriveMetadataSource`

`object (GoogleDriveSource)`

Google Drive location. Supports importing individual files as well as Google Drive folders. If the user provides a directory, the metadata will be read from the files that ends with "metadata.json" in the directory.

`inlineMetadataSource`

`string`

Inline metadata source. Must be a JSON string.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` GcsSource ``` |
