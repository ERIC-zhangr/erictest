环境变量用于存放智能体运行所需的非代码类配置信息，包含接口密钥、服务地址、功能开关、限流阈值、模型参数等。 修改环境变量仅保存草稿，**不会即时生效**；修改完成后必须执行发布操作生成新版本，后续调用智能体时将自动加载最新版本配置。

## 适用场景

遇到以下情况时，您需要更新智能体运行时的环境变量：

1. **密钥凭证变更**：第三方 API‑Key、访问 Token、账号密钥过期、轮换更新。

2. **运行环境切换**：智能体切换测试 / 预发 / 生产环境，修改数据库地址、回调域名、后端服务地址。

3. **业务参数调整**：调整超时时间、日志等级、请求上限、功能开关等运行控制参数。

4. **配置迭代更新**：新增智能体依赖的环境变量，或移除废弃无用的旧变量。

5. **异常配置修复**：原有变量填写错误，引发智能体调用报错、运行异常，修正配置。

## 使用说明

* **版本要求**：预览模式下，仅 Latest 版本支持更新配置。非预览模式下，无需指定版本，直接更新。

* **生效条件**：更新环境变量后，需**重新发布**才能使新配置生效，同时会生成一个新版本。发布后，新调用的智能体运行时将自动使用最新版本。[查看发布记录](https://www.volcengine.com/docs/86681/2179034)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“智能体运行时”。

3. 在智能体运行时列表中，单击目标智能体运行时的名称。

4. 在**配置信息**页签的“环境变量”区域，单击“编辑”按钮 **。**

   > **注意**

   > 预览模式下，仅 Latest 版本支持更新配置。请先将版本切换为 Latest，再进行操作。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dc346352c224540a91bafcf90a126866.png)

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3c48e8586979935db7c59fa2633d2ae1.png)

5. 在“编辑环境变量”面板中，按需**添加**或**修改**环境变量。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_984d84b92dc88341c99f621d05a0376d.png)

6. 单击“确定”按钮，保存配置。

7. 发布智能体运行时，使新配置生效：

   * 预览模式：单击“保存”按钮，保存配置。保存后，您可以基于 Latest 版本调试或[发布正式版本](https://www.volcengine.com/docs/86681/2173218)。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c910b8ac4100263209f8e458467ae0de.png)

   * 非预览模式：更新配置后，单击页面右上角的“发布”，重新发布才能使新配置生效。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_af9b0717315056b25f4bf72a15ce6588.png)
