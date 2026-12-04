MCP 服务创建或发布失败时，您可以查看启动失败日志，获取失败原因并定位配置问题。该日志适合用于排查镜像、启动命令、环境变量、网络连通性或后端依赖异常等问题。本文介绍如何查看MCP 服务的启动失败日志。

> **注意**

> 本文仅适用于接入方式为**部署**类型的 MCP 服务。当 MCP 服务状态为**不可用**时，您可查看 MCP 服务的发布失败日志。如果需要支持请 [提交工单](https://console.volcengine.com/workorder/create)。

### 应用场景

* MCP 服务状态显示为**不可用**。

* 通过部署 MCP 服务方式创建的服务启动失败。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> MCP 接入”，单击“MCP 服务”页签。

3. 在 MCP 服务列表中，将鼠标悬停至目标MPC服务状态列的“不可用”，然后单击“查看日志”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3e397c1ccb711ac4e4e44b538eea0f87.png)

4. 弹出的“MCP 服务日志”对话框中，查看 MCP 服务发布失败原因。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8598e963f144ab871bb329387dce27a6.png)
