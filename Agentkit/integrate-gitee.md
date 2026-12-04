将 DeliveryAI 与 Gitee 代码仓库连接，用于读取仓库、提交代码、创建合并请求，以及在需求流转中执行与代码相关的自动化操作。

## 前提条件

已开通 DeliveryAI 服务，具体操作请参见[开通服务](https://docs.volcengine.com/docs/86681/2624343)。

## 配置企业集成

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit)左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“企业集成”页签。

3. 在企业集成页签中选择“Gitee”，单击卡片右下角的“配置”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ba078be53cf05f330730a32fb1160c1a.png)

4. 在“配置 Gitee”弹窗中，根据 Gitee 的部署方式确认或修改“API URL”。

   > **说明**

   * > 若 Gitee 部署方式是公网版，保留系统预置地址`https://gitee.com/api/v5`，无需修改。

   * > 若 Gitee 部署方式是企业版或私有化版本，请输入当前 Gitee 实例对应的 OpenAPI v5 地址。

5. 单击“确定”按钮保存配置，单击 Gitee 卡片右上角的开关，启用此配置。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ba47204c2bf59bf7bd4082bf7487ac3a.png)

6. 单击 Gitee 卡片下方的“测试”按钮进行连通性测试，待页面提示成功后表明连接测试通过。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_42f44ddcbe2adfd1e4a1f82b70b1fea3.png)
