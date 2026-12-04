---
title: "BigQuerySource"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQuerySource?hl=zh-cn
---

The BigQuery location for the input content.

Fields

`inputUri`

`string`

Required. BigQuery URI to a table, up to 2000 characters long. Accepted forms:

- BigQuery path. For example: `bq://projectId.bqDatasetId.bqTableId`.

| JSON representation |
| --- |
| ``` { "inputUri": string } ``` |
