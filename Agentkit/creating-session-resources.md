本文介绍如何在 AgentKit 控制台中创建会话资源。创建后，AgentKit 可使用该资源存储和管理应用的会话数据。

## 使用说明

当前仅支持创建 [Serverless PostgreSQL](https://docs.volcengine.com/docs/87275/2105774?lang=zh) 类型的会话资源。如需使用 [RDS PostgreSQL](https://www.volcengine.com/docs/6438/79217) 类型或 [RDS MySQL](https://www.volcengine.com/docs/6313/74502) 类型的会话资源，请先在对应产品控制台完成实例、数据库和账号创建，再导入 AgentKit 使用。具体操作，请参见[导入会话资源](https://www.volcengine.com/docs/86681/2221520)。

## Serverless PostgreSQL 费用说明

在 AgentKit 中创建并使用 Serverless PostgreSQL 数据库服务时，产生的费用由 Serverless PostgreSQL 服务按照各自的计费规则独立收取，**AgentKit 不统一收取或代收相关费用**。详情请参见 [计费项与价格](https://docs.volcengine.com/docs/aidap/Billing_items_and_prices?lang=zh)。

## 操作步骤

1. 登录[AgentKit控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“基础组件 \> 会话管理”。

3. 单击“创建资源”按钮。

4. 如果是首次创建资源，系统会提示开通 **Serverless PostgreSQL（AIDAP）**  服务，请根据页面提示完成开通后再继续创建。

5. 在弹出的对话框中，配置以下参数。

   |参数 |说明 |示例 |
   |---|---|---|
   |名称 |自定义会话数据库资源名称。<br><br>建议使用能体现用途或业务场景的名称，便于后续在资源列表中识别和管理。 |![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0a04576fd69320139f36fa0df3a7a92f.png)<br><br><br> |
   |类型 |当前仅支持 Serverless PostgreSQL。<br><br>> 火山引擎 Serverless PostgreSQL 是免运维、弹性按量计费的轻量化 PG 数据库，在 AgentKit 会话管理中存储智能体对话短期上下文，适配系统压力小、需要弹性扩缩资源的业务场景。 ||
   |访问模式 |选择 AgentKit 智能体运行时访问会话资源的网络方式。会话资源主要用于存储会话数据。<br><br><br>* 公网访问：默认访问方式，不支持取消。<br><br>   > **Serverless PostgreSQL ** 服务提供的公网连接带宽有限，存在一定的稳定性风险，强烈建议您在公网连接下仅进行测试验证，在生产业务场景建议优先使用私网连接。   <br>   <br><br>* 私网访问：可在公网访问的基础上额外开启。若智能体运行时部署在私有网络，或希望会话数据走私网链路获得更好的安全性与稳定性，建议开启私网访问，并选择与 AgentKit 智能体运行时一致的私网网络与子网。如无可用私有网络，可单击**创建私有网络**前往创建后，刷新列表重新选择。每个可用区支持最多选择一个子网。 ||

6. 单击“确定”按钮，完成操作。
