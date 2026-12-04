本文介绍如何将已有的数据库资源导入为 AgentKit 会话资源。导入后，AgentKit 可以用该数据库存储和管理应用会话数据。

## 前提条件

* （可选）如果使用 [Serverless PostgreSQL](https://www.volcengine.com/docs/87275/2105774) 类型的数据库作为 AgentKit 会话资源，请确认已[创建实例](https://www.volcengine.com/docs/87275/2105774)，并为实例[创建分支](https://www.volcengine.com/docs/87275/2105785)、为分支创建[算力](https://www.volcengine.com/docs/87275/2105795)、[账号](https://www.volcengine.com/docs/87275/2105800)、[数据库](https://www.volcengine.com/docs/87275/2105804)。

* （可选）如果使用 [RDS PostgreSQL](https://www.volcengine.com/docs/6438/79217) 类型的数据库作为 AgentKit 会话资源，请确认已[创建实例](https://www.volcengine.com/docs/6438/79235)，并为实例[创建数据库和账号](https://www.volcengine.com/docs/6438/79236)。

* （可选）如果使用 [RDS MySQL](https://www.volcengine.com/docs/6313/74502) 类型的数据库作为 AgentKit 会话资源，请确认已[创建实例](https://www.volcengine.com/docs/6313/74512)，并为实例[创建数据库和账号](https://www.volcengine.com/docs/6313/74513)。

## 费用说明

在 AgentKit 中使用以下数据库服务时，产生的费用由对应服务按照各自的计费规则独立收取，**AgentKit 不统一收取或代收相关费用**。

* **Serverless PostgreSQL**：根据实际使用的计算资源和存储空间计费。详见[计费项与价格](https://docs.volcengine.com/docs/aidap/Billing_items_and_prices)。

* **RDS PostgreSQL**：根据实例规格、存储空间等资源用量计费。详见[计费项与价格](https://docs.volcengine.com/docs/RDS_for_PG/charge_items_and_price)。

* **云数据库 MySQL 版**：费用可能包括实例规格、数据存储、备份存储、数据库代理服务和外网流量等，具体以实际使用情况为准。详见[计费项与价格](https://docs.volcengine.com/docs/RDS_for_MySQL/charge_items_and_price)。

## 导入会话资源

1. 登录[AgentKit控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“基础组件 \> 会话管理”。

3. 单击“导入资源”按钮。

4. 在弹出的对话框中，选择目标资源类型后，参照下表完成参数配置。

   * **Serverless PostgreSQL**

      > 适用于系统压力小，希望弹性使用的场景。

      |配置项 |说明 |
      |---|---|
      |Workspace |选择承载 Serverless PostgreSQL 资源的 Workspace。<br><br>> Workspace 用于统一管理实例下的分支、算力、账号和数据库，请选择已完成资源准备的 Workspace。 |
      |分支 |选择用于存储会话数据的数据库分支。<br><br>> 分支是 Workspace 下相互隔离的数据库环境，建议选择已为 AgentKit 准备好的业务分支，避免与测试或其他业务数据混用。 |
      |算力 |选择该分支绑定的算力资源。<br><br>> 算力决定数据库处理会话读写请求的能力，请根据应用会话量和并发访问情况选择合适的算力。 |
      |账号 |选择 AgentKit 访问该分支数据库时使用的数据库账号。<br><br>> 该账号需要具备访问目标数据库并执行会话数据读写操作的权限。 |
      |数据库 |选择用于保存 AgentKit 会话数据的数据库。<br><br>> 导入后，AgentKit 会将会话相关数据写入该数据库，请避免选择存放无关业务数据的数据库。 |

   * **RDS PostgreSQL**

      > 适用于会话数据量较大、访问压力较高，或需要使用固定数据库实例承载会话数据的场景。

      |配置项 |说明 |
      |---|---|
      |实例 |选择用于承载会话数据的 RDS PostgreSQL 实例。请确认该实例已创建数据库和账号，并具备满足业务会话读写压力的规格。 |
      |连接 |选择 AgentKit 访问该实例的连接方式。请根据实例网络环境选择可连通的连接地址，确保 AgentKit 可以正常访问目标实例。 |
      |账号 |选择 AgentKit 访问该实例时使用的数据库账号。该账号需要具备访问目标数据库并执行会话数据读写操作的权限。 |
      |数据库 |选择用于保存 AgentKit 会话数据的数据库。建议使用专门为会话管理创建的数据库，便于权限控制和数据维护。 |

   * **RDS MySQL**

      > 适用于已有 MySQL 使用习惯，或希望基于 RDS MySQL 实例承载会话数据的场景。

      |配置项 |说明 |
      |---|---|
      |实例 |选择用于承载会话数据的 RDS MySQL 实例。请确认该实例已创建数据库和账号，并具备满足业务会话读写压力的规格。 |
      |连接 |选择 AgentKit 访问该实例的连接方式。请根据实例网络环境选择可连通的连接地址，确保 AgentKit 可以正常访问目标实例。 |
      |账号 |选择 AgentKit 访问该实例时使用的数据库账号。该账号需要具备访问目标数据库并执行会话数据读写操作的权限。 |
      |数据库 |选择用于保存 AgentKit 会话数据的数据库。建议使用专门为会话管理创建的数据库，便于权限控制和数据维护。 |

5. 单击“确定”按钮，完成操作。
