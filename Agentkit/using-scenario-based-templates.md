AgentKit 应用广场支持 Agent 模板便捷部署，开发者可通过 “一键部署” 完成基础参数配置，快速生成智能体运行时实例并进行 **在线测试**，在让用户体验 AgentKit 平台全流程的同时，快速体验行业场景下的 Agent 案例。同时配套开源代码，开发者可基于自己的业务需求，快速进行二次开发。

## 模版详情

在应用广场，单击应用卡片进入应用模板的详情页面。

在应用模板详情页面可以查看应用的**模版简介**、**场景案例**、**技术架构与功能模块**、**操作步骤**、**资源清除、关联模型及云产品**。

## 代码查看

支持 GitHub 开源，提供丰富代码资源，助力开发者自由使用、修改并将其应用于各类场景，单击应用卡片上的“查看代码”，即可跳转 Github 源址。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_5b1fc94383f1a12c65012d93a7d2262c.png)

## 一键部署

* 支持的模板

   仅部分模板支持一键部署，实际情况以控制台为准。

   > 支持多次部署，单击应用卡片上的“再次部署”，即可再次部署应用。

   > ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e8faca2f90eda22a260f597d63bb4671.png)

* 操作步骤

   单击“一键部署”，在“Agent 应用部署”页面，您仅需简单修改**名称**、**IAM角色**、选择**关联组件及创建方式、所属项目**等，然后单击“创建”，即可部署应用。详细参数说明，请参见[创建智能体运行时](https://www.volcengine.com/docs/86681/1844831)。

   > 每个智能体的详细操作步骤说明，请参见模版详情中的操作步骤。

   * 调试 Agent

   部署成功后，会在智能体运行时列表中生成一个智能体实例，单击智能体实例操作列的“在线测试”按钮，即可验证 Agent 是否正常工作。同时，您还可以查看 Session、Events 和 Trace 信息。

   > **说明**

   * > 仅一键部署应用支持 ChatUI（智能对话界面）调试。非一键部署应用的调试方式，请参见应用模板 **README.md**文件中的**调试方法**。

   * > 若多次部署同一模板，并从应用广场进行**在线测试**，将默认体验**最近一次部署的 Agent**。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_03b634bf14d74403e199f6907ac780bb.png)

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c40bdfb2233ade4d775dc1c7bad9f6ba.png)

## 观测 Agent

调试成功后，您可以在“数据观测”页面查看 Agent 的运行时监控、会话分析、Trace 分析、模型监控、日志分析。详情请参见[数据观测](https://www.volcengine.com/docs/86681/1873528)。

## 评测 Agent

如需对发布的 Agent 进行系统化的能力评测，您可以在“评测 \> 实验”页面通过组合评测集、评测对象与评估器，自动执行评测，并根据结果在在效果、性能、成本等方面对 Agent 进行优化。详情请参见[评测](https://www.volcengine.com/docs/86681/1873446)。

对于部分应用模板，AgentKit 已提供实验模板，您可在创建实验时，直接选择实验模板来快速新建指定评测对象在某些场景下的评测实验并跟效果变化趋势。详细操作请参见[评估实验](https://docs.volcengine.com/docs/agentkit/evaluate-experiment-overview?lang=zh)。
