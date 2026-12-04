---
title: "MultimodalDatasetMetadata"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MultimodalDatasetMetadata?hl=zh-cn
---

The metadata of Multimodal Datasets.

Fields

`inputConfig`

`object (MultimodalDatasetInputConfig)`

Specifies the input source and configuration.

`geminiRequestReadConfig`

`object (GeminiRequestReadConfig)`

The configuration for how to read Gemini requests from the dataset.

`keyColumnName`

`string`

The name of the column in the BigQuery table that contains the keys of the rows.

| JSON representation |
| --- |
| ``` MultimodalDatasetInputConfig ``` |

## MultimodalDatasetInputConfig

Specifies the input source and configuration.

Fields

`source`

`Union type`

The source of the input. We only support BigQuery as source for now. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`bigquerySource`

`object (BigQuerySource)`

BigQuery source table.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` BigQuerySource ``` |

## BigQuerySource

Specifies the BigQuery source.

Fields

`uri`

`string`

The URI of a BigQuery table. e.g. [bq://project.bqDataset.bqTable](bq://project.bqDataset.bqTable)

| JSON representation |
| --- |
| ``` { "uri": string } ``` |
