---
title: "排查在管理已部署的 Agent Runtime 智能体时遇到的问题"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/managing-deployed-agents?hl=zh-cn
---

本文档介绍了如何解决在
[管理已部署的智能体](../scale/runtime/manage-deployed-agents.md)时可能发生的错误。

## 过滤智能体列表时出错

**问题**：

您收到类似于以下内容的错误消息：

```
InvalidArgument: 400 Provided filter is not valid.
```

**可能的原因**：

过滤条件的格式不正确。

**推荐的解决方案**：

更新过滤条件的格式，使其格式正确。例如，您可能使用以下命令按显示名进行过滤。此过滤条件的格式有误，因为它缺少英文引号：

```python
from vertexai import agent_engines

agent_engines.list(filter=f'display_name={DISPLAY_NAME}')
```

在这种情况下，请用英文双引号将 `{DISPLAY_NAME}` 括起来：

```python
from vertexai import agent_engines

agent_engines.list(filter=f'display_name="{DISPLAY_NAME}"')
```
