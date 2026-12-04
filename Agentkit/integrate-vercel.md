将 DeliveryAI 与 Vercel 应用托管服务连接，用于发布 Vercel 应用。完成配置后，产品空间可通过 Vercel CLI 关联 Team、Project 和部署环境；用户可通过 OAuth 2.0 绑定个人 Vercel 身份。

## 前提条件

已开通 DeliveryAI 服务，具体操作请参见[开通服务](https://docs.volcengine.com/docs/86681/2624343)。

## 配置企业集成

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit)左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“企业集成”页签。

3. 在企业集成页签中选择“Vercel”，单击卡片右下角的“配置”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_98ea4971d7624f6e8d52582f603c9446.png)

4. 在“配置 Vercel”弹窗中，确认 **API URL** 显示为 `https://api.vercel.com`。

   > **说明**

   > 系统已预置 **API URL**，无需配置。

5. 单击“确定”按钮保存配置，单击 Vercel 卡片右上角的开关，启用此配置。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_332d49187dfa786e0dfccdc903757632.png)

6. 单击 Vercel 卡片下方的“测试”按钮进行连通性测试，待页面提示成功后表明连接测试通过。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0d27ba63e2118d5faa8cca495e76ffd6.png)
