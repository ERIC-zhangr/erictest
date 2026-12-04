---
title: "优化智能体提示"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/optimize-agent?hl=zh-cn
---

“质量飞轮”是一个持续的评估、分析和优化周期。 您需要评估智能体的表现，分析结果以找出失败的集群，然后进行优化以解决这些特定问题。每次迭代都会提高智能体的质量。

智能体开发套件 (ADK) 提供了一个可扩展的框架，用于自动优化智能体。您可以使用 ADK 的内置 `adk optimize` 命令自动优化智能体。此命令会应用 [GEPA 算法](https://github.com/gepa-ai/gepa)，通过针对测试套件评估根系统指令来迭代优化这些指令。

该框架是可扩展的：您可以实现自定义优化策略，也可以开发与您自己的评估流水线集成的自定义采样器。

如需详细了解如何开始使用 ADK 优化智能体，请参阅 ADK 文档中的[优化智能体](https://adk.dev/optimize/)。
