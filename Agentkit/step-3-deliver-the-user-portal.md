本文介绍企业管理员如何把 DeliveryAI 的用户端入口交付给空间管理员、空间成员，帮助空间管理员、空间成员登录用户端并开始后续使用。交付方式分为两种：交付 Web 访问入口，以及交付桌面客户端下载链接。

## 操作场景

当企业管理员已经完成企业系统集成和 Agent 服务依赖配置后，就可以把用户端访问方式交付给空间管理员、空间成员。空间管理员、空间成员拿到入口后，可以登录用户端，进入对应空间开展后续的需求交付与协作工作。

如果空间管理员、空间成员希望直接通过浏览器进入用户端，可以交付“服务总览”页面中的访问入口；如果空间管理员、空间成员需要安装桌面客户端，可以交付“客户端下载”页面中的安装包下载链接。

## 前提条件

企业管理员已完成 **Step 1：集成企业现有系统**和 **Step 2 配置 Agent 服务依赖**。

## 操作步骤

### 方式一：交付 Web 访问入口

1. 在[AgentKit控制台](https://console.volcengine.com/agentkit)左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“服务总览”页签。

3. 在“交付用户端口”区域，找到登录链接和“访问用户端”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_bcb8eacda6107b8d050311e8b08a3fd0.png)

4. 单击“访问用户端”确认入口可正常打开后，复制地址栏 URL，交付给空间管理员。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4a2aae6daf1285cf07706139cf0e5eb3.png)

### 方式二：交付客户端安装包链接

1. 在[AgentKit控制台](https://console.volcengine.com/agentkit)左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“客户端下载”页签。

3. 根据空间管理员使用的操作系统，单击目标版本右侧的“复制链接”。

   |**参数** |**说明** |
   |---|---|
   |macOS · Apple 芯片版 |适用于 Apple 芯片设备，例如搭载 M 系列芯片的 Mac。 |
   |macOS · Intel 版 |适用于 Intel 芯片设备的 Mac。 |
   |Windows x64 版 |适用于 64 位 Windows 设备。 |

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_204935773a7be81cd2bf5243aec867c7.png)

4. 将复制得到的下载链接发送给空间管理员，提示其下载并安装客户端。
