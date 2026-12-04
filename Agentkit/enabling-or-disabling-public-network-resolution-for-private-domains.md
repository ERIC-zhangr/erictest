当您需要在 AgentKit 平台通过私网域名**调试**资源（如：MCP 服务），但本机未配置将 DNS 请求转发至火山引擎私网 DNS 时，您可为该私网域名开启公网解析，让公网递归 DNS 也能解析该私网域名，便于在公网网络环境完成域名解析侧的验证。本文介绍如何为**专属网关**和**共享网关**下的资源开启/关闭私网域名公网解析。

## 操作说明

* 公网环境复杂，无法确保域名解析的准确性与时效性，**仅建议用于非生产环境。** 生产环境更推荐使用 DNS Forward，将本地 DNS 请求转发至火山引擎私网 DNS，以获得更稳定的解析效果。

* 公网解析后得到的仍是私网 IP 地址（PrivateLink Endpoint 地址），不具备“公网可达”能力，即**解析结果不变**。

* 开启/关闭公网解析后，短时间内可能出现解析未生效或解析失败的情况，请耐心等待 DNS 缓存刷新。

## 前提条件

* 您的客户端网络已具备到目标 VPC 的网络连通性（例如通过 VPN、专线等方式打通）。相关配置可参考 [中转路由器 TR - 搭建云上 VPC 网络与云下 IDC 的独立互通](https://docs.volcengine.com/docs/6979/1127486?lang=zh)、[专线连接-最佳实践](https://docs.volcengine.com/docs/6407/1328785?lang=zh)。

* **专属网关**：已创建专属网关实例，且网关实例网络访问模式包含私网访问，您可在专属网关实例配置信息中查看网关的网络访问模式。操作详见 [创建网关实例](https://docs.volcengine.com/docs/86681/2650647?lang=zh)。

* **共享网关**：根据实际调试需求创建对应的资源（如 MCP 服务），且资源的网络访问模式包含私网访问，您可在资源配置信息中查看网络访问模式。

   * MCP 服务：[创建 MCP 服务](https://docs.volcengine.com/docs/86681/1844857)。

   * MCP 工具集：[创建 MCP 工具集](https://docs.volcengine.com/docs/86681/1844858)。

   * 智能体运行时：[创建运行时](https://docs.volcengine.com/docs/86681/1844831)。

## 操作步骤

### 专属网关

如果待调试资源的网关模式为**专属网关**，您需要在专属网关实例中开启/关闭私网域名公网解析。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> 网关总览”，在“专属网关”页签下，单击目标网关实例名称。

3. 在**配置信息**页签下**网络配置**区域，单击“私网域名公网解析”下的开关图标。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_eaee2066f498f7adc63b9147518e3b04.png)

4. 开启/关闭私网域名公网解析功能。

   * **开启**：在弹出的对话框中单击“启用”按钮，开启私网域名公网解析功能。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7ab5c823985cedb5af23c11436f74edf.png)

   * **关闭**：在弹出的对话框中单击“关闭”按钮，关闭私网域名公网解析功能。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_725c7bee130912a34a10675567857fe0.png)

### 共享网关

如果待调试资源的网关模式为**共享网关**，您需要前往对应资源中去开启/关闭私网域名公网解析。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 进入目标资源详情页。

   * **MCP 服务**：在左侧导航树中选择“网关 \> MCP”，在“MCP 服务”页签下，单击目标 MCP 服务名称。

   * **MCP 工具集**：在左侧导航树中选择“网关 \> MCP”，在“MCP 工具集”页签下，单击目标 MCP 工具集名称。

   * **智能体运行时**：在左侧导航树中选择“智能体运行时”，单击目标智能体运行时名称。

3. 在**配置信息**页签下**网络配置**区域，单击“私网域名公网解析”下的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7bc931226e49ac6c47615e764762697c.png)图标。

4. 开启/关闭私网域名公网解析功能。

   * **开启**：在弹出的对话框中单击“启用”按钮，开启私网域名公网解析功能。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7ab5c823985cedb5af23c11436f74edf.png)

   * **关闭**：在弹出的对话框中单击“关闭”按钮，关闭私网域名公网解析功能。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_725c7bee130912a34a10675567857fe0.png)
