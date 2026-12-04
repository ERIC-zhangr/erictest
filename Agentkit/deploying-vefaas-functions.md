函数服务中的函数是计算服务的基本单元。使用函数只需编写业务函数代码，设置函数运行的条件，无需配置和管理服务器等基础设施，实现业务免运维、高可靠地运行。本文为您介绍函数服务的基础能力及使用流程，帮助您快速部署函数服务。

## 前提条件

* 已完成账号注册和认证，操作详情参见 [账号注册流程](https://www.volcengine.com/docs/6261/64925)、[个人认证](https://www.volcengine.com/docs/6261/64936)、[企业认证](https://www.volcengine.com/docs/6261/64937) 。

* 已开通函数服务。您可登录 [函数服务控制台](https://console.volcengine.com/vefaas)，根据控制台指引进行开通。

* （可选）若需要开启私有网络 VPC 调用功能，请确保已开通火山引擎私有网络，已在函数待部署地域创建私有网络、子网和安全组。详细操作请参见 [创建私有网络](https://www.volcengine.com/docs/6401/69467)、[创建安全组](https://www.volcengine.com/docs/6401/68894) 。

* （可选）若需要使用自定义日志集投递函数日志，请确保已开通火山引擎日志服务，已创建日志集。详细操作请参见 [创建日志项目](https://www.volcengine.com/docs/6470/72005#.5Yib5bu65pel5b-X6aG555uu)、[创建日志主题](https://www.volcengine.com/docs/6470/72004#.5Yib5bu65pel5b-X5Li76aKY) 。

## 步骤一：准备函数模版

我们准备了一个 Skill 用于帮助您开发一套完整的函数代码，您也可以根据实际需求自行开发。如果您自行开发，请遵循相关协议约束，详见 [函数服务开发规范](https://docs.volcengine.com/docs/86681/2684795)。

> **说明**

> Skill 开发支持 Python 3.12 和 Node.js 20.x 两种运行时，您可以根据实际需求选择。

### 使用 Skill 开发函数

1. 单击下载如下 Skill 安装包到本地电脑。

   [agentkit-gateway-custom-service-extension.zip](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d71593fb32ca50e9803a1b1fedee4e6d.zip)

2. 把 Skill 安装包发给您的 AI 工具（如 Trae、Codex等），输入提示词：安装这个 Skill。

3. 输入提示词，让 AI 使用 Skill 生成 veFaaS 函数代码包，并保存到本地。

   以 Trae 为例，使用 Skill 期间会询问相关问题，目标对象必须选择“MCP 服务”，其他配置问题根据实际情况选择。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_533b7e8b3ac27c01f34b15dd7822c98a.png)

4. 生成文件并保存在本地，本示例产物为`agentkit-mcp-header-inject-python3.12.zip`。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f7083d0af7a19025a6dfd024ba3ff657.png)

## 步骤二：创建函数

1. 登录 [函数服务控制台](https://console.volcengine.com/vefaas)，在顶部导航栏选择目标地域。

2. 在左侧导航栏选择“函数 \> 函数管理”，单击“创建函数”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ac8086b7e2cd91a5a4df44d792b6a36c.png)

3. 选择**事件函数**或 **Web 应用函数**。本文操作以**事件函数**创建操作进行说明：选择“事件函数”页签，单击“创建事件函数”按钮。

   > **注意**

   > 用于网关规则的函数服务必须为**事件函数**或 **Web 应用函数**。如果使用我们提供的 Skill 开发的函数代码，只能选择**事件函数。**

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_21b431318b3d301b7099ec7e81efe114.png)

4. 参照以下要求配置函数的参数信息，此处仅配置必要参数，其他参数说明详见 [创建事件函数](https://www.volcengine.com/docs/6662/1322677)。

   |**配置项** |**说明** |
   |---|---|
   |名称 |自定义函数名称，本示例设置为 `hello-faas-demo`。<br><br>同一账号下函数名称不可重复，函数名称创建成功后不支持修改。 |
   |运行时 |支持运行函数代码的运行时环境，保持默认 **Python 3.12**。 |
   |代码包类型 |选择**本地代码上传**，单击“点击上传”按钮选择上文使用 Skill 开发的代码包，本文示例为`agentkit-mcp-header-inject-python3.12.zip`。 |

5. 单击“同意并创建”按钮，完成创建函数。

## 步骤三：发布函数

1. 函数服务创建成功后，系统会自动跳转到函数详情页面，单击右上角的“发布”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a785e8142385b569b270dbd0b415ac28.png)

2. 在发布函数面板，选择函数版本、版本描述，设置发布方式，配置完成后单击“确定”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_701917b2e83ec9eabe780cc85040b6e8.png)

3. 等待发布进度变为 100%，表示发布成功，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e6af343daa5887022ef6cda237ff7cd7.png)
