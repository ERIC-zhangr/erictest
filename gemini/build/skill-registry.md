---
title: "技能注册概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry?hl=zh-cn
---

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

> **注意：**您可以在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 中集中管理和治理独立 skill。如需了解详情，请参阅[注册技能](https://docs.cloud.google.com/agent-registry/register-skills?hl=zh-cn)。

Skill Registry 是一个安全、私密且低延迟的代码库，用于管理智能体技能。每项技能都是一个独立的软件包，其中包含结构化指令、可执行代码和文档，旨在扩展智能体的功能。

通过集中管理这些技能，技能注册表使智能体能够根据用户意图动态发现和加载最相关的功能，从而优化性能并确保安全的执行环境。

## 主要概念

技能注册表引入了两个顶级标准 API 实体，用于管理生命周期和版本控制：

| 概念 | 说明 |
| --- | --- |
| **技能** | 一个可变的顶级实体，包含元数据（例如显示名称、创建和更新时间戳以及标签）、默认修订版本和技能的内容。 如需查看预期技能结构的示例，请参阅 [Google Cloud Skills 代码库](https://github.com/google/skills/tree/main)中的 `SKILL.md` 文件。 |
| **技能修订版本** | 特定技能版本的不可变快照。它包含名称、说明和对父级技能资源的不可变引用。 |

## 技能载荷验证

为确保智能体能够使用有效的技能内容，系统会在创建或更新期间自动验证所有技能载荷。这些验证是异步执行的。

如果系统检测到以下任何情况，异步操作将失败并显示验证错误：

- 该文件不是正确的 ZIP 文件，或缺少关键信息。
- ZIP 文件为空。
- ZIP 文件包含超过 10,000 项内容。
- ZIP 文件中的文件或文件夹名称包含 `..`，或以 `/` 或 `\\` 开头。
- ZIP 文件包含符号链接。
- ZIP 文件中存在重复的文件或文件夹名称。
- ZIP 文件中所有文件解压后的总大小超过 500 MB。
- 文件压缩率过高，压缩比超过 100。
- ZIP 文件中的文件夹深度超过 8 层。
- 此 ZIP 文件不包含 `SKILL.md` 文件。
- `SKILL.md` 文件存在以下问题：

  - `SKILL.md` 文件缺少必需的 YAML 前言或预期的 Markdown 内容。
  - YAML front matter 中的名称字段缺失、超过 64 个字符、以连字符开头或结尾，或者包含小写字母、数字和连字符以外的字符。
  - YAML 前置元数据中的 description 字段缺失或超过 1024 个字符。
  - YAML front matter 中的 license 字段超过了 1024 个字符。
  - `SKILL.md` 文件中的指令超过了 500,000 个字符。

- ZIP 归档文件的大小超过 10 MB。

## 内置 skill

Skill Registry 包含一个内置 `gcp-skill-registry` skill。此技能使智能体能够与技能注册表进行交互，以创建、搜索和管理可用技能，从而注册新功能或发现现有功能。Google 负责管理此内置技能的生命周期、发布和版本控制，确保其开箱即用。

> **注意：**当您首次对技能注册表进行 API 调用时，系统会启动内置技能提取流水线。由于系统会在首次调用期间预配此技能，因此您的第一个 API 响应不包含此技能；它会出现在所有后续调用中。

## 后续步骤

        指南

### [创建和管理技能](skill-registry/create-manage.md)

了解如何在技能注册表中创建、更新、搜索和删除技能。
