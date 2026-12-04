---
title: "VmImage"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/VmImage?hl=zh-cn
---

自定义 Compute Engine 虚拟机映像的定义，用于启动笔记本实例，并将环境直接安装在虚拟机上。

| JSON 表示法 |
| --- |
| ``` { "project": string, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "imageName": string, "imageFamily": string // End of mutually exclusive fields. } ``` |

| 字段 |  |
| --- | --- |
| `project` | `string` 必需。相应虚拟机映像所属的 Google Cloud 项目的名称。格式：`{projectId}` |
| 对外部 Compute Engine 虚拟机映像的引用。以下是互斥字段的列表。在响应中，最多只能设置以下字段之一： |  |
| `imageName` | `string` 使用虚拟机映像名称查找映像。 |
| `imageFamily` | `string` 使用此虚拟机映像系列查找映像；系统将使用此系列中的最新映像。 |
| 互斥字段的结束。 |  |
