---
title: "BigQueryDestination"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQueryDestination?hl=zh-cn
---

The BigQuery location for the output content.

Fields

`outputUri`

`string`

Required. BigQuery URI to a project or table, up to 2000 characters long.

When only the project is specified, the Dataset and Table is created. When the full table reference is specified, the Dataset must exist and table must not exist.

Accepted forms:

- BigQuery path. For example: `bq://projectId` or `bq://projectId.bqDatasetId` or `bq://projectId.bqDatasetId.bqTableId`.

| JSON representation |
| --- |
| ``` { "outputUri": string } ``` |
