## 产品简介

随着企业内部 AI Agent 和 MCP Server 等资产的快速增长，资源发现难、治理难等问题日益凸显。Agent Registry致力于建设**企业级 Agent 资源数据平面与控制平面**，提供资源编录、智能发现、安全治理，实现多协议、多运行时的集中管控。更多信息及最佳实践请参见[应用中心资源注册与使用最佳实践](https://www.volcengine.com/docs/87732/2549790)。

## 核心功能

### Agent 资产目录

覆盖企业内所有 Agent 相关资源：

* 资源类型：Agent（A2A）/ ArkClaw / MCP Server / Skill

* 形成企业 Agent 资产的唯一可信来源

### 智能发现

提供面向人和 Agent 的智能搜索能力：

* MCP / A2A 支持语义向量检索，按能力、场景、工具描述发现资源

### 安全控制

内置安全控制：

* 安全能力：结合 Gateway、Identity，提供 APIKey 与 OAuth 的调用，保证资源访问安全可控

### 协议化接口

Registry 不直接执行 Agent，而是负责发现、解析和治理。

*  通过 MCP Server 暴露搜索与调用等能力

*  为集成平台和工具链提供 CLI / REST
