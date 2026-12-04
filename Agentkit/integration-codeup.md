将 DeliveryAI 与 Codeup 代码仓库连接，用于读取仓库、提交代码、创建合并请求，以及在需求流转中执行与代码相关的自动化操作。

> **说明**

> 集成阿里云 Codeup后，支持用户在[个人授权](https://docs.volcengine.com/docs/agentkit/manage-personal-settings#cc5OpddG)中配置个人 Access Token，管理员无需配置用户 Token。

## 前提条件

* 已开通 DeliveryAI 服务，具体操作请参见[开通服务](https://docs.volcengine.com/docs/86681/2624343)。

* 已具备阿里云 Codeup 管理权限。

## 配置企业集成

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit)左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“企业集成”页签。

3. 在企业集成页签中选择“阿里云 Codeup”，参考下表配置参数。

   |**参数** |**说明** |
   |---|---|
   |API URL |Codeup OpenAPI 服务地址。<br><br>> **说明**<br><br><br>> 请先确认[组织版本](https://help.aliyun.com/zh/yunxiao/user-guide/organization-version-description)：<br><br><br><br>* > 中心版（中心组织）使用公共服务地址。<br><br><br>* > Region 版（地域组织）使用专属域名。<br> |
   |组织 ID |组织拥有者或组织管理员账号。<br><br>> **说明**<br><br><br>> 仅中心版（中心组织）必填组织 ID，Region 版（地域组织）无需填写。查询组织 ID 具体操作请参见[新建和管理组织](https://help.aliyun.com/zh/yunxiao/user-guide/new-standard-enterprise#46742dd0ea6sx)。<br> |

4. 单击“确定”按钮保存配置，单击阿里云 Codeup 卡片右上角的开关，启用此配置。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_fb1021b51726b041b864b63910cd7d45.png)

5. 单击阿里云 Codeup 卡片下方的“测试”按钮进行连通性测试，待页面提示成功后表明连接测试通过。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d0c8d75464dd8dd96f37353e2332fd64.png)
