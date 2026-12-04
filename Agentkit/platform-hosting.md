本文指导**企业管理员**在 DeliveryAI 控制台完成两项关键的初始化配置——配置平台托管作为员工登录认证方式、通过批量上传导入员工数据，使企业员工能够登录 DeliveryAI 用户端。目标读者为**企业管理员**。

> **说明**

> **平台****托管**使用账号和密码登录，适用于无企业 SSO 权限的访问场景。

## 前提条件

已开通 DeliveryAI 服务并具备企业管理员权限。

## 步骤一：DeliveryAI 服务配置

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“用户管理”页签。

3. 单击切换至“登录配置”页签。

4. 在“基础配置信息”区域右上角，单击“编辑”按钮。

5. 在“员工认证方式”页面，“选择协议”下拉框中选择“平台托管”。

6. 配置完成后单击“保存配置”按钮，完成员工认证方式配置操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d7fa7cb0617a4b476a0aff986c447964.png)

## 步骤二：导入用户信息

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

7. 选择“服务总览”，获取员工登录链接信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e845986e096ad4775fb8ffcd5eb2ee06.png)

## 步骤三：发放员工登录地址

通过企业任意一种消息传递方式（飞书、邮件等），把员工登录链接、用户名、密码等信息，发放给需要使用 DeliveryAI 的员工，企业员工可通过相关信息登录并使用 DeliveryAI。
