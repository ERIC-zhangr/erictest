---
title: "ContainerImage"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ContainerImage?hl=zh-cn
---

用于启动笔记本实例的容器映像的定义，其中包含已安装在容器中的环境。

| JSON 表示法 |
| --- |
| ``` { "repository": string, "tag": string } ``` |

| 字段 |  |
| --- | --- |
| `repository` | `string` 必需。容器映像代码库的路径。例如：`gcr.io/{projectId}/{imageName}` |
| `tag` | `string` 容器映像的标记。如果未指定，则默认为最新标记。 |
