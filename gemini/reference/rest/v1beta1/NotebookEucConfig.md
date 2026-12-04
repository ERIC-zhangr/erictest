---
title: "NotebookEucConfig"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/NotebookEucConfig?hl=zh-cn
---

The euc configuration of NotebookRuntimeTemplate.

Fields

`eucDisabled`

`boolean`

Input only. Whether EUC is disabled in this NotebookRuntimeTemplate. In proto3, the default value of a boolean is false. In this way, by default EUC will be enabled for NotebookRuntimeTemplate.

`bypassActasCheck`

`boolean`

Output only. Whether ActAs check is bypassed for service account attached to the VM. If false, we need ActAs check for the default Compute Engine service account. When a Runtime is created, a VM is allocated using Default Compute Engine service Account. Any user requesting to use this Runtime requires service Account user (ActAs) permission over this SA. If true, Runtime owner is using EUC and does not require the above permission as VM no longer use default Compute Engine SA, but a P4SA.

| JSON representation |
| --- |
| ``` { "eucDisabled": boolean, "bypassActasCheck": boolean } ``` |
