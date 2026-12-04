当你需要为记忆库开启私网访问能力时，可以在创建记忆库时直接配置网络，也可以在记忆库创建后按支持范围补充配置。本文介绍如何为记忆库配置私网访问。

## 前提条件

请确保已开通火山引擎私有网络，已在记忆库待部署地域创建私有网络、子网。详细操作请参见 [创建私有网络](https://www.volcengine.com/docs/6401/69467)、[创建子网](https://www.volcengine.com/docs/6401/67823)。

## 创建记忆库时配置私网访问

[创建记忆库](https://www.volcengine.com/docs/86681/1844843)时，在**网络配置**区域，勾选“私网访问”，配置“私有网络”和“子网”。然后按页面流程继续完成记忆库创建。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8046fcf3b3c1bbaa8ba081fe2f1c1baf.png)

## 为已创建的 Viking 记忆库配置私网访问

> **说明**

* > 仅 Viking 记忆库支持创建后或导入后更新私网访问。

* > 如果 Viking 记忆库已配置过私网访问，则仅支持更换子网，不支持更换私有网络和关闭私网访问。

* > 每个可用区支持最多选择一个子网。

1. 登录[AgentKit控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“记忆库”，进入记忆库（Memory）页面。

3. 单击目标记忆库 ID，进入“基本信息”页签。

4. 在“网络配置”区域，单击“编辑”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_02581ca8a93d427002cb980d8ffbd667.png)

5. 在网络面板中，勾选“私网访问”后，按需选择“私有网络”和“子网”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9404395bbc70909b2cf050dab651bc33.png)

6. 单击“确定”按钮，完成操作。
