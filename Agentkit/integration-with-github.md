将 DeliveryAI 与 GitHub 代码仓库连接，用于读取仓库、提交代码、创建合并请求，以及在需求流转中执行与代码相关的自动化操作。

> **注意**

> 受网络环境影响，访问 GitHub 可能出现连接不稳定的情况。如您的代码仓库部署在中国大陆，建议优先使用 GitLab 等国内代码托管服务，以获得更稳定的访问体验。

## 前提条件

已开通 DeliveryAI 服务，具体操作请参见[开通服务](https://docs.volcengine.com/docs/86681/2624343)。

## 配置企业集成

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit)左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“企业集成”页签。

3. 在企业集成页签中选择“GitHub”，单击卡片右下角的“配置”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6a93bb6c4e6e1d677dc16a03a4cbdb29.png)

4. 在“配置 GitHub”弹窗中，确认 **API URL** 显示为 `https://api.github.com`。

   > **说明**

   > 系统已预置 **API URL**，无需配置。

5. 单击“确定”按钮保存配置，单击 GitHub 卡片右上角的开关，启用此配置。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_53484b29168b58152124d69ea328fcc5.png)

6. 单击 GitHub 卡片下方的“测试”按钮进行连通性测试，待页面提示成功后表明连接测试通过。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6d86b163ea4b15f1c45e6c2da0b47087.png)
