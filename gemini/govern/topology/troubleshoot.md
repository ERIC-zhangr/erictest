---
title: "排查查询问题"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/troubleshoot?hl=zh-cn
---

本文档中的信息可帮助您识别和解决查询未返回任何结果或似乎缺少数据的问题。

## 验证要求

查看查看拓扑和底层数据的要求。

- [Gemini Enterprise Agent Platform **拓扑**页面](view-project-topology.md#requirements)
- [Agent Registry 中拓扑的要求](view-agent-registry-topology.md#requirements)

您还可以查看 App Topology [限制](../topology.md#limitations)，了解其他注意事项。

## 查询未返回数据

如果查询未返回数据，请尝试从预定义的查询开始，或扩大查询范围。一次只更改一个方面，以便跟踪哪些更改可以改善查询结果。

1. 尝试建议的查询。预定义的查询建议旨在返回与大多数环境相关的结果。如果建议的查询有效，请尝试修改它，以更好地满足您的需求。
2. 测试更广泛的查询。例如，如果查询通过 `Where` 子句过滤节点，请移除 `Where` 子句并再次运行查询。如果范围更广的查询有效，则原始查询可能过于具体，无法与现有数据匹配。
3. 检查查询逻辑。避免组合过多的限制条件，以免无意中排除所有结果。例如，如果测试项目没有有效部署，那么在有效部署中查找 `Critical` 漏洞将不会产生任何结果。

## 数据缺失或看起来过旧

如果某些数据似乎缺失或已过时，请尝试执行以下步骤：

1. 等待几分钟，让数据同步完成。新创建或更新的资源可能需要几分钟才能显示在查询结果中。例如，如果用户刚刚部署了新的工作负载或更新了 IAM 政策，则这些更改可能需要过一段时间才能反映在查询结果中。
2. 某些类型的数据不受支持，或者数据同步的延迟时间可能较长。请参阅[限制](../topology.md#limitations)列表。
