您可以使用 AgentKit 预置模板、自定义模板以及 [VeADK](https://docs.veadk.xyz/productions/veadk/preview) 内置模板来扩展 Agent 的能力。

## 模板类型介绍

> **注意**

> 如果您直接用平台已内置的运行环境，选择**预置模板**。如果您已有自己的容器镜像，希望以容器镜像方式部署沙箱模板，选择**自定义**。

* **沙箱模板**

   * **预置模板**：提供 ArkClaw Sandbox、Hermes Sandbox、AIO Sandbox、Skills Sandbox 和 Code Sandbox 预置模板。

      * [ArkClaw](https://docs.volcengine.com/docs/arkclaw) Sandbox：内置 ArkClaw，面向个人用户与轻办公场景，支持以自然语言完成日常事务处理与轻量办公自动化。

      * **Hermes Sandbox**：内置可持续学习的 Hermes Agent，支持长期记忆、技能进化、多模型切换及复杂任务自动化。

      * **AIO Sandbox**：是AI Agent的一体化综合运行环境，包含 Browser、Terminal、Code 运行环境，适配多步骤复杂任务，支持自动根据任务切换运行环境。

      * **Skills Sandbox**：内置了常用Skills和可执行Skills的智能体，使用过程中将涉及模型调用费用。如需同时使用 VeADK 内置的 run_code 和 execute_skill 能力，请创建 Skills Sandbox 类型。

      * **Code Sandbox**：内置代码执行环境，支持代码生成、项目调试、依赖安装、脚本执行和测试验证。如需专注处理代码开发类任务，请创建 Code Sandbox 类型。

   * **自定义模板**：支持选择自定义容器镜像部署模板。

* **VeADK 内置模板**：VeADK 已集成多种内置模板，无需额外部署，参考调用示例即可快速在 Agent 中集成。

### 预置模板总览

|**模板类型** |**核心内置能力** |**面向读者/场景** |**典型任务** |
|---|---|---|---|
|ArkClaw Sandbox |内置 ArkClaw |个人用户与轻办公 |用自然语言处理日常事务、轻量办公自动化 |
|Hermes Sandbox |持续记忆 + 主动学习 + 技能沉淀 |需要长期演化的复杂任务 |多轮长记忆对话、能力持续积累、复杂决策 |
|AIO Sandbox |Browser + Terminal + Code 一体化，按任务自动切换 |场景不固定，需要灵活切换 |混合型 Agent 任务，同一实例内交叉执行浏览器/命令/代码 |
|Skills Sandbox |预置常用 Skills，自动选取执行 |需要「技能编排」能力 |同时使用 VeADK 的 run_code 和 execute_skill；调用预置 Skills |
|Code Sandbox |内置 Codex CLI |纯代码开发链路 |代码生成、项目调试、依赖安装、脚本执行、测试验证、工程化任务 |

### 预置模板详细说明

#### ArkClaw Sandbox

* **内置能力：** 内置 ArkClaw。

* **适用场景：** 面向个人用户与轻办公场景，支持以自然语言完成日常事务处理与轻量办公自动化，例如日程整理、文档摘要、简单查询等。

* **不适用场景：** 涉及企业级安全审计、系统对接、大量代码开发等重场景（可选择 OpenClaw 或 Code Sandbox）。

#### Hermes Sandbox

* **内置能力：** 内置 Hermes，支持持续记忆、主动学习与技能沉淀。

* **适用场景：** 任务需要跨多轮、跨会话保留上下文，需要 Agent 在使用过程中不断积累专属技能的复杂任务场景。

* **不适用场景：** 一次性、无需长期记忆的简单任务（可选择 ArkClaw Sandbox 或 AIO Sandbox）。

#### AIO Sandbox

* **内置能力：** AIO Sandbox（一体化模板集）内置 Browser、Terminal、Code 三种运行环境，支持根据任务自动切换。

* **适用场景：** 场景不固定、需要在同一实例内交叉调用浏览器、命令行与代码执行能力的混合型任务。

* **不适用场景：** 仅需要单一能力（例如只做代码开发），可选择更聚焦的 Code Sandbox。

#### Skills Sandbox

* **内置能力：** 内置常用 Skills，支持根据任务自动选取执行。

* **适用场景：** 希望同时使用 VeADK 内置的 run_code 和 execute_skill 能力，或希望复用平台预置 Skills 的场景。

* **不适用场景：** 只需要基础运行环境、不涉及技能编排的任务（可选择 AIO Sandbox 或 Code Sandbox）。

#### Code Sandbox

* **内置能力：** 内置 Codex CLI，适合代码生成、项目调试、依赖安装、脚本执行、测试验证与工程化任务处理等场景。

* **适用场景：** 任务专注在代码开发链路上，不需要浏览器或复杂技能编排。

* **不适用场景：** 需要浏览器交互、复杂技能编排或企业级系统对接的任务。

## 预置 Skills 列表

|**skills** |**描述** |
|---|---|
|tos\-file\-access |将文件或目录上传至火山引擎 TOS ，从 URL 下载文件。在以下情况使用此技能：<br><br><br>* 将智能体生成的文件或目录（如视频、图像、报告、输出文件夹）上传至 TOS 以便共享。<br><br>* 在智能体处理前从 URL 下载文件。 |
|code\-optimization |通过迭代改进（最多2轮）优化代码性能。对执行时间和内存使用情况进行基准测试，与基准实现进行比较，并生成详细的优化报告。支持 C++、Python、Java、Rust 等语言。 |
|veadk\-python |基于 VeADK 框架实现一个可运行 Agent。 |
|internal\-comms |企业内部沟通模板。用于撰写正式邮件、全员公告、周报汇总以及会议通知，适配不同职场氛围。 |
|skill\-creator  |技能生成模板，辅助定义新的智能体技能。自动生成技能描述、JSON Schema 参数定义及 Mock 测试数据。 |

## VeADK内置模板

|内置模板 |说明 |
|---|---|
|web_search |基于字节跳动强大的检索能力的高级网页搜索插件，具有智能搜索、网站过滤、时间范围控制和全面结果格式化功能。 |
|image_generate |图片生成模板，支持根据您输入的文本提示词生成图片。 |
|image_edit |图片编辑模板，支持根据您输入的参考图片和文本提示词生成修改后的图片。 |
|video_generate |视频生成模板，支持根据您输入的图片及文本信息生成视频。 |
