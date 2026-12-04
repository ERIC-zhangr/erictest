MCP 服务的后端服务负责处理业务逻辑并执行具体功能。创建 MCP 服务后，如果后端服务地址、协议、访问方式或接口配置发生变化，您可以在控制台更新后端服务配置，使 MCP 服务继续指向正确的业务服务。本文介绍如何更新 MCP 服务的后端服务。

### 应用场景

* 后端服务迁移到新的地址、端口或访问路径。

* 后端接口升级后，需要同步调整 MCP 服务关联配置。

* 原后端服务不可用，需要切换到新的服务实例。

> **注意**

* > 使用 **ZIP 代码包**方式创建的 MCP 服务不支持修改后端服务，如需修改请使用更新后的 ZIP 代码重新创建 MCP 服务。

* > 修改后端服务配置后，相关实例将触发滚动重启。**重启期间可能出现短暂不可用或调用波动**，建议在业务低峰期操作，并提前通知受影响的调用方。

## 前提条件

* 已创建 MCP 服务，操作详见 [创建 MCP 服务](https://www.volcengine.com/docs/agentkit/mcp-services)。

* 已准备新的后端服务配置，并确认后端服务可访问。

* 如果 MCP 服务使用私网访问，请确认后端服务、VPC、子网和访问白名单配置匹配。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 服务”页签。

3. 在 MCP 服务列表中，单击目标服务名称，在“基本信息”页签，单击“后端服务”区域“编辑”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4f6dca737d575ec36436daa21dfa21fe.png)

4. 在“编辑后端服务”面板中更新服务配置。

   > **说明**

   > 后端配置变更的方式和创建方式类似，具体的参数说明参见 [创建 MCP 服务](https://www.volcengine.com/docs/agentkit/mcp-services) 中**后端配置**说明。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0f069899a467e7afc49ec1af91b643e6.png)

5. 单击“确认”按钮更新完成后，在 MCP 服务详情页查看入站身份认证信息，变更为新的配置。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_125b42138a2b8b32d9bdc0bb610d38a0.png)
