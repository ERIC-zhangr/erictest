本文指导**企业管理员**在 DeliveryAI 控制台完成两项关键的初始化配置——配置飞书作为员工登录认证方式、配置回调信息，使企业员工能够登录 DeliveryAI 用户端。目标读者为**企业管理员**。

> **说明**

> 此方式使用企业飞书应用提供的 SSO 能力，适用于正在使用企业飞书进行团队协作、希望复用现有的飞书账号体系免去单独建账号。

## 前提条件

* 已开通 DeliveryAI 服务并具备企业管理员权限。

* 已具备可用的飞书企业账号，并拥有该飞书组织的开发者/自建应用创建权限。

* 待导入员工的邮箱（或手机号/用户名）与飞书组织成员一致，用于唯一标识匹配。

## 步骤一：配置飞书应用和权限信息

### 步骤一：创建飞书企业应用

1. 登录 [飞书开发者平台](https://open.larkoffice.com/app?lang=zh-CN)，单击“创建企业自建应用”按钮。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ecd03a1a4852b5a0ade099375d15769c.png)

2. 配置应用名称、描述及图标信息，单击“创建”按钮，完成操作。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2c43cf28a87a676cc6e230512208665b.png)

### 步骤二：配置飞书应用权限

1. （可选）在 [飞书开发者平台](https://open.larkoffice.com/app?lang=zh-CN)，单击进入新创建的企业自建应用（本例中名为“DeliveryAI”），如果您已在应用开发页面，请跳过此步骤。

2. 在左侧目录树选择“开发配置 \> 权限管理”，单击“批量导入/导出权限”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_36edbb3938475f6fc86104a368b809b8.png)

3. 在“导入”页签中，将如下权限替换原有示例，单击“下一步，确认新增权限”按钮。

   ```Python
   {
     "scopes": {
       "tenant": [
         "contact:user.base:readonly",
         "contact:user.email:readonly"
       ],
       "user": []
     }
   }
   ```

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_482b155211fe6b6422c604b04dbe13af.png)

4. 确认权限无误后，单击“申请开通”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7b60823d593b2e4d1e7944ae69b1b2f9.png)

5. 配置权限可访问的数据范围，默认与应用的可用范围一致，配置后保存然后单击“确认”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2e99567b3bc08093af9a56b7353a6d17.png)

6. 在左侧目录树选择“应用发布 \> 版本管理与发布”，单击“创建版本”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f058dd575c29e7eb525cf8c4d179c6e4.png)

7. 输入应用版本号和更新说明，单击“可用范围”处的“编辑”按钮，配置生效可用范围。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7bde4bc429365a4494073ce40528f76b.png)

8. 设置该企业应用的可用范围，添加需要使用 DeliveryAI 的目标部门或是企业员工的企业飞书账号，完成后单击“确定”按钮。

   > **说明**

   > 可以通过配置应用可见性范围来限定有哪些员工可以使用 DeliveryAI，如果对企业内使用 DeliveryAI 的人员不作限制，可配置为“全部成员”，配置后企业内的所有员工均可使用 DeliveryAI。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_269ed0eb3889ca18e93a5e0748ed7509.png)

9. 单击页面底部的“保存”按钮，创建版本。

   > **说明**

   > 如果您不是企业飞书的管理员，在申请企业应用时申请理由需要填写实际的业务场景和功能描述，以帮助企业飞书管理员审批此次企业应用的申请。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b585d192c788ec32cb0751206c6ffe45.png)

10. 发布应用。

   * 如果您此次申请免审批，单击页面右上角的“确认发布”按钮，完成应用发布。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c1fd39023993ece8150480ad3cdf93cf.png)

   * 如果您此次申请需要审批，单击页面右上角的“申请线上发布”按钮，等待企业飞书管理员审核通过后，完成应用发布。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7913960ffabb4a615aabff00ae086c88.png)

### 步骤三：获取企业认证信息

1. （可选）在 [飞书开发者平台](https://open.larkoffice.com/app?lang=zh-CN)，单击进入新创建的企业自建应用（本例中名为“DeliveryAI”），如果您已在应用开发页面，请跳过此步骤。

2. 在左侧目录树选择“基础信息 \> 凭证与基础信息”，复制并保存 App ID 和 App Secret。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_683b07819c40e737643aceb54076e384.png)

## 步骤二：DeliveryAI 服务配置

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“用户管理”页签。

3. 单击切换至“登录配置”页签。

4. 在“基础配置信息”区域右上角，单击“编辑”按钮。

5. 在“员工认证方式”页面，参考下表配置相关信息。

   |配置项 |说明 |
   |---|---|
   |选择协议 |配置企业员工访问控制信息，此处选择**飞书。**  |
   |飞书登录配置 |配置企业系统权限所在的企业飞书应用信息，用于后续企业其他员工基于他们自己的飞书租户 SSO，登录并使用 DeliveryAI。<br><br><br>* App ID：输入企业飞书应用的 App ID。<br><br>* App Secret：输入企业飞书应用的 App Secret。 |
   |唯一标识符策略 |选择员工身份匹配字段。可选择“手机号”或“邮箱”，需要与后续批量导入员工信息时选择的匹配方式保持一致。 |

6. 配置完成后单击“保存配置”按钮，完成员工认证方式配置操作。

## 步骤三：配置回调信息

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

   2. 在“DeliveryAI”页面，单击切换至“用户管理”页签。

   3. 单击切换至“登录配置”页签。

4. 单击“登录 Callback 地址”后面的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_853b8594d5dded0729fe89fbec66a9dc.png)图标复制信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1c8e250493f45670c94f3dd1992db6aa.png)

   5. （可选）在 [飞书开发者平台](https://open.larkoffice.com/app?lang=zh-CN)，单击进入新创建的企业自建应用（本例中名为“DeliveryAI”），如果您已在应用开发页面，请跳过此步骤。

6. 在左侧目录树选择“开发配置 \> 安全设置”。

   7. 把从 DeliveryAI 中复制的“登录 Callback 地址”粘贴至**重定向 URL**（Redirect URL）中，单击“添加”按钮，添加后立即生效。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_af519caf4ae199c4eaaaf866dec4d3cf.png)

   8. 返回 [AgentKit 控制台](https://console.volcengine.com/agentkit)，在左侧导航树中，选择“DeliveryAI”。

9. 选择“服务总览”，获取员工登录链接信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e845986e096ad4775fb8ffcd5eb2ee06.png)

## 步骤四：（可选）导入用户信息

> **说明**

* > 导入用户信息不是必选步骤。您可以按实际管理需要选择是否导入员工信息，用于集中管理员工账号状态与权限。

* > 无论是否导入用户信息，员工需要至少完成一次登录，系统才会在“员工列表”中显示该员工的账号记录（即首次登录后才会出现新用户）。

   1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

   2. 在“DeliveryAI”页面，单击切换至“用户管理”页签。

   3. 单击切换至“员工列表”页签。

4. 单击“添加员工”按钮。

5. 在添加员工页面，导入用户信息。

      1. 在“唯一标识符策略”区域，选择匹配方式：邮箱匹配、手机号匹配或用户名匹配。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2a5e2a96887c6fe297bae70d0645c550.png)

   2. 单击“下载 CSV 模板”或“下载 XLSX 模板”，获取标准文件。

   3. 按照模板要求填写员工信息，然后将文件上传至窗口。

   4. 单击“下一步”按钮。

   5. 按页面提示核对预览数据，如有异常记录，根据页面提示修正或处理后，单击“下一步”。

   6. 查看导入结果，单击“完成”按钮，完成员工信息上传操作。

      > **说明**

      > 若存在导入失败的用户信息，请根据界面提示排查问题后重新导入。

6. 导入用户信息后请在用户管理页签下启用目标用户，待用户状态从“待激活”变为“正常”后，用户可正常使用 DeliveryAI。

   > **说明**

   > 若需要让用户成为空间管理员，请启用目标用户的“允许创建空间”开关。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_88a2e533c9ac6cc753a194c32d19ad92.png)

## 步骤五：发放员工登录地址

通过企业任意一种消息传递方式（飞书、邮件等），把“服务总览”中的员工登录链接发放给需要使用 DeliveryAI 的员工，企业员工可通过企业飞书 SSO 认证，登录并使用 DeliveryAI。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e845986e096ad4775fb8ffcd5eb2ee06.png)
