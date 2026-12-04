如果某个 MCP 服务不再使用，您可以在 AgentKit 控制台删除该服务。删除前请确认没有智能体、CLI 或外部系统继续调用该服务，避免删除后导致业务调用失败。本文介绍如何删除 MCP 服务。

## 应用场景

* 测试用 MCP 服务已完成验证，不再需要保留。

* 服务已迁移到新的 MCP 服务实例，旧服务可以下线。

* 错误创建的 MCP 服务需要清理。

> **警告**

* > 删除 MCP 服务后无法恢复。删除后，依赖该服务的智能体、IDE、CLI 或外部系统将无法继续调用对应工具。请先确认调用方已切换或停止使用该服务。

* > 如果待删除的 MCP 服务已关联专属网关，且被配置为网关凭据转换插件规则的生效资源，删除 MCP 服务时，系统将自动将其从所有关联插件规则的“生效资源”中移除。

## 前提条件

* 已创建 MCP 服务，操作详情参见 [创建 MCP 服务](https://www.volcengine.com/docs/86681/1844857)。

* 已确认该 MCP 服务不再被业务流程、智能体或外部客户端使用。

* 如需保留配置信息，请在删除前记录服务名称、网络配置、入站身份认证方式、后端服务配置和工具列表。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 服务”页签。

3. 在 MCP 服务列表中，单击目标服务操作列的“删除”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2a41fe51a8e2df9c103f493e5fb176ed.png)

4. 在弹出的对话框中确认本次操作无误后，单击“删除”按钮，系统提示“删除成功”表明目标 MCP 服务已被删除。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d65b3b60e96b844daf6226b8ce0fe17d.png)
