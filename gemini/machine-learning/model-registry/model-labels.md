---
title: "应用模型标签"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/model-labels?hl=zh-cn
---

在 Gemini Enterprise Agent Platform Model Registry 着陆页中，您可以在一个视图中查看所有模型和默认模型版本。通过添加标签，您可以使用轻量级键标识符来标识和组织模型。您可以在模型级层和版本级层添加标签。

标签不能以 `vertex-ai-` 或 `goog-` 开头。

### 控制台

按照以下说明向模型添加标签。

1. 在 Google Cloud 控制台中，前往 **Model Registry** 页面。

   [前往 Model Registry](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 在 Gemini Enterprise Agent Platform Model Registry 中，找到要标记的模型的名称。选择特定模型的**更多操作**菜单 more_vert。
3. 从下拉列表中选择**修改标签**。
4. 点击**添加标签**操作按钮，然后添加键和值。例如，键可以表示类似 **creating_by** 的值，而值可以是 **datascientist1**。
5. 点击**保存**。

向模型版本添加标签

1. 在 Google Cloud 控制台中，前往 **Model Registry** 页面。

   [前往 Model Registry](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 从 Gemini Enterprise Agent Platform Model Registry 中，选择具有要添加标签的版本的模型的名称。模型详情页面会打开。
3. 选择要添加标签的特定模型版本的**更多操作**菜单 more_vert。
4. 点击**修改标签**。输入要应用于模型版本的新标签的名称。
5. 点击**保存**。
