## AgentKit Studio 简介

AgentKit Studio 是 VeADK 提供的可视化工作台，支持在一个界面内完成智能体的创建、调试、部署和日常管理，适合需要快速搭建、多人协作配置或集中管理 Agent 的团队。Studio 通过标准化配置与发布流程降低上手和交付成本，同时集中展示运行时版本、部署状态与关键操作入口，可以是开发团队更高效地推进 Agent 发布、验证与迭代。[了解更多](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio)

## Studio 与 Agent 生命周期

Studio 主要承担 Agent 开发、部署与迭代的工作台入口，并在交互过程中聚合部分观测与评测功能。

* **开发（Develop）** ：支持创建或导入 Agent 项目，并完成模型、提示词、工具、记忆、知识库与技能的配置，同时提供多智能体拓扑的编排能力。

* **测试（Test）** ：支持在临时进程中运行与调试智能体，并提供对话调试能力；当需要离线交付或留存时，也可以下载 ZIP 包。

* **部署（Deploy）** ：支持将项目部署到 AgentKit，并在 Studio 工作台中集中展示智能体运行时（Runtime）的版本信息与部署状态。

* **评测与优化（Evaluate/Optimize）** ：在切换智能体时，Studio 可以自动加载会话列表、智能体信息、能力配置与自动评测状态，帮助您基于结果进行调整与优化。

* **迭代（Iterate）** ：支持在同一 Runtime 上持续更新版本，并且在需要时支持升级已部署的 Studio，以获取最新能力与修复。

## 核心组件

Studio 的关键组成与职责如下：

|核心组件 |主要职责 |关键模块/能力 |
|---|---|---|
|[Studio 工作台](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio) |提供端到端的可视化操作入口，覆盖开发、调试与管理流程 |对话与会话历史、工作区（项目/文件）、多智能体画布、系统状态与任务提示 |
|[Agent 管理](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio#%E5%88%9B%E5%BB%BA%E6%99%BA%E8%83%BD) |负责智能体项目的创建、导入、配置及云端部署，并进行版本管理与迭代 |Agent 创建/导入/迁移、模型配置、工具/技能接入、知识库与记忆绑定、部署任务与进度 |
|[持久化存储](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio#studio-%E6%8C%81%E4%B9%85%E5%8C%96%E5%AD%98%E5%82%A8) |提供素材与产物的持久化保存能力 |素材与资源库、项目版本与产物持久化、评测相关数据持久化 |
|[权限与角色](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio#studio-%E8%A7%92%E8%89%B2%E4%B8%8E-runtime-%E6%9D%83%E9%99%90) |控制不同用户对资源的可见范围与可操作权限 |基于用户组的角色控制、Runtime 管理权限约束 |
|[对话调用链路与问题反馈](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio#对话调用链路与问题反馈)<br><br> |在对话侧提供链路查看与问题上报入口，便于定位单轮执行问题 |Tracing 火焰图、链路查询、问题反馈 |
|[自动评测与优化反馈](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio#自动评测与优化反馈) |对已部署 Runtime 的对话质量进行自动评估，并基于评测沉淀优化建议 |正向/负向案例（Good/Bad Case）评测集、自动评测回流 |

## 使用流程

Studio 的典型使用流程主要包括如下步骤。

1. [安装 Studio](https://docs.veadk.xyz/productions/veadk/preview/zh/get-started/installation)：安装 VeADK 及相关依赖。

2. 启动 Studio：

   * [本地启动](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio#%E6%9C%AC%E5%9C%B0%E5%90%AF%E5%8A%A8)：适用于首次体验 Studio，希望尽快打开工作台并了解核心流程的场景。

   * [云端部署](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio#%E4%BA%91%E7%AB%AF%E9%83%A8%E7%BD%B2)：适用于需要让多个成员通过统一公网地址访问 Studio，减少本地环境差异带来的问题的场景。

3. [创建 Agent 并部署为 Runtime](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio#%E5%88%9B%E5%BB%BA%E6%99%BA%E8%83%BD%E4%BD%93)：在 Studio 中创建或导入项目，并完成模型、系统提示词、工具/技能、知识库与记忆配置，最终将 Agent 部署至 AgentKit，生成 Runtime。

4. [对话调用链路与问题反馈](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio#%E5%AF%B9%E8%AF%9D%E8%B0%83%E7%94%A8%E9%93%BE%E8%B7%AF%E4%B8%8E%E9%97%AE%E9%A2%98%E5%8F%8D%E9%A6%88)：通过对话页面的调用链路查看和问题反馈入口，排查单轮执行问题。

5. [自动评测与优化反馈](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio#%E8%87%AA%E5%8A%A8%E8%AF%84%E6%B5%8B%E4%B8%8E%E4%BC%98%E5%8C%96%E5%8F%8D%E9%A6%88)：在 Studio 工作台中查看 Agent 的自动评测状态与结果，验证效果并进行优化。

6. [更新已部署的 Runtime](https://docs.veadk.xyz/productions/veadk/preview/zh/components/frontend/studio#%E6%9B%B4%E6%96%B0%E5%B7%B2%E9%83%A8%E7%BD%B2%E7%9A%84%E6%99%BA%E8%83%BD%E4%BD%93)：基于可观测与评测结果更新 Agent 配置，并将其发布为对应 Runtime 的新版本。
