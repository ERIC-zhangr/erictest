---
title: "使用提示模板"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-templates?hl=zh-cn
---

本文档介绍如何使用提示模板。提示模板是包含可替换变量的提示。借助提示模板，您可以测试不同提示格式在使用不同提示数据时的表现，而无需编写多个单独的提示。

提示模板变量必须满足以下要求：

- 变量必须用花括号括起来。
- 变量名称不得包含空格。

例如，我们看看以下提示及其对应的系统说明：

- **系统指令**：简要回答问题。
- **提示**：

  - 郊狼会吃浆果吗？
  - 老鹰会游泳吗？
  - 松鼠会挖洞吗？

相应的提示模板将如下所示：

- **提示模板**：`Do {animal_name} {animal_activity}?`
- **变量替换**：

  | `animal_name` 替换 | `animal_activity` 替换 |
  | --- | --- |
  | 郊狼 | 吃浆果 |
  | 老鹰 | 游泳 |
  | 松鼠 | 挖洞 |

## 限制

- 不支持系统说明作为提示模板中的可替换变量。
- 提示模板不支持多模态提示。

## 后续步骤

- 开始在 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt?hl=zh-cn) 中使用提示。
- 详细了解[提示策略](prompt-design-strategies.md)。
- 了解 [Responsible AI 最佳实践和 Agent Platform 的安全过滤条件](../responsible-ai.md)。
