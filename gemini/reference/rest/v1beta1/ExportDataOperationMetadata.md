---
title: "ExportDataOperationMetadata"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExportDataOperationMetadata?hl=zh-cn
---

Runtime operation information for `DatasetService.ExportData`.

Fields

`genericMetadata`

`object (GenericOperationMetadata)`

The common part of the operation metadata.

`gcsOutputDirectory`

`string`

A Google Cloud Storage directory which path ends with '/'. The exported data is stored in the directory.

| JSON representation |
| --- |
| ``` GenericOperationMetadata ``` |
