## 产品概述

火山引擎 **AgentKit** 是面向企业与开发者的智能体（Agent）构建与运行平台，提供从代码侧开发到云端托管运行的全生命周期能力，覆盖制作、配置、部署、调用/测试、观测与评测等关键环节。

随着企业将智能体引入业务流程，往往会遇到“能跑起来但难上线、能调用但难治理”的问题，例如权限边界不清、工具接入分散、缺少可观测与审计链路、上线后排障与质量评估成本高。AgentKit 将这些能力标准化沉淀为平台组件，帮助团队以一致的方式完成交付与运维，降低从 Demo 走向生产的工程复杂度。

## 适用场景

AgentKit 适用于需要将智能体能力工程化落地的企业与开发团队，典型场景包括：

**企业内部员工助手**

![企业内部员工助手](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_19f8cc8fcb92723d0f909d73a917b56f.png)

支持文档问答、工单处理、知识库检索与协作流程自动化。

**业务系统智能化改造**

![业务系统智能化改造](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6af52344214373b9630a16604060eacd.png)

面向工单、订单、审批、CRM 等系统，将存量 API 以 Tool 或 MCP 方式接入，快速赋予系统 Agent 交互能力。

**多 Agent 编排与复杂工作流**

![多 Agent 编排与复杂工作流](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a3645a7356b8d7f66dbb9dd4d7b16aea.png)

支持跨系统调用与长链路任务执行，满足复杂业务流程的编排与治理需求。

**生产级 AI 应用的平台化交付**

![生产级 AI 应用的平台化交付](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_582199ba2f7715f14c115d32cf1525b7.png)

提供统一鉴权、调用审计、全链路观测、评测与运维体系，支撑需要安全合规与稳定性保障的生产部署场景。

## 功能特性

**智能体运行时**

**（Runtime）**

提供托管执行环境与运行管理能力，支撑智能体稳定运行与生产化部署。

**统一鉴权**

**（Identity）**

提供受控访问与凭证/权限边界管理能力，满足企业对安全隔离与合规治理的基础要求。

**工具介入**

**（Gateway）**

智能体访问外部系统与服务的统一入口，负责连接、路由与调用治理。支持通过 Gateway 接入 MCP Server，或将现有 REST/OpenAPI 服务快速转换接入，减少对存量系统的改造成本。

**A2A 协议支持**

**（Agent to Agent）**

基于 A2A 协议，可构建多 Agent 编排场景，实现跨 Agent 的任务分发、结果回传与状态同步，满足复杂工作流中多智能体协同执行的需求。

**会话与记忆管理**

**（Session/Memory）**

提供短期记忆与长期记忆的分层管理能力：Session 负责多轮会话中的上下文持久化，Memory 支持跨会话的信息沉淀与召回，共同保障对话连贯性与个性化交互体验。

**知识检索与调优**

**（Knowledge）**

提供知识检索与调优相关能力，用于构建企业知识问答与检索增强类应用的标准组件。

**全链路观测与排障**

**（Observability）**

提供调用链路观测与问题定位能力，便于区分模型、Runtime、Gateway、Tool、Memory/Knowledge 等环节的异常来源。

**评测与质量闭环**

**（Evaluation）**

提供评测与质量闭环相关能力，支撑上线前验证、上线后持续优化与发布闸门建设。
