导出凭据列表功能支持将当前账号下所有凭据的基础信息导出为 JSON 文件，便于开展凭据资产盘点、安全审计、使用情况核对及历史配置留档。

> **说明**

> 导出文件仅包含凭据管理信息，不包含 API Key、Client Secret、Access Token、Refresh Token 等敏感值。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“身份与权限 ** \>**  凭据管理”。

3. 单击页面上方的“导出列表”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ca1559c1d7e9c2a3ae749ceab5e9c025.png)

4. 导出完成后，在本地打开`credentials.json` 文件，核对凭据名称、类型、提供方、绑定状态、创建时间、更新时间等字段信息，确认内容符合预期。

   > **说明**

   > 请妥善保管或及时清理导出文件，避免凭据名称、资源标识和绑定关系等信息泄漏。
