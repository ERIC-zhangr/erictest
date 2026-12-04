**导入知识库**是指将已在火山引擎向量数据库 **VikingDB** 中创建的 Viking 知识库一键关联到 AgentKit 控制台，供智能体运行时中的 Agent 直接调用其检索、召回与问答能力。导入后知识库仍由 VikingDB 托管，文档、切片与向量索引均在 VikingDB 侧维护和计费，AgentKit 通过关联方式使用，不重复存储、不额外计费。

本文介绍如何导入 Viking 知识库。

## 使用说明

华东2（上海）地域支持跨地域导入华北2（北京）地域的 Viking 知识库。

## 知识库费用

使用知识库会按照您创建知识库时所选的计费方式收取费用。知识库支持**按量计费**（后付费）和 **预付费**两种计费方式，同一个知识库只能选择其中一种方式。

* **按量计费（后付费）** ：先使用后付费，费用会计入账单，可在账单出账后进行结算。按量付费的知识库可能产生 **计算资源费用、存储资源费用和模型调用费用**。

* **预付费**：先付费后使用，按订单结算；下单时完成扣费，后续不会再生成对应的使用账单。

具体计费规则、计费项和价格，请参见 [知识库计费](https://docs.volcengine.com/docs/vector_database_vikingdb/Billingofaknowledgebase?lang=zh)。

## 前提条件

已在向量数据库中创建 Viking 知识库并上传文件。详情请参见[创建知识库](https://www.volcengine.com/docs/84313/1254463)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“知识库”。

3. 单击“导入知识库”按钮。

4. 在弹出的对话框中，选择“Viking”。

5. 勾选待导入的知识库，单击“导入”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_cb23fb37ab3370489340f4eb43cb8597.png)

## 后续操作

导入完成后，可在 AgentKit 中对该知识库执行以下操作：

* 在[知识检索](https://docs.volcengine.com/docs/86681/2205639)页面测试召回效果。

* 在[知识问答](https://docs.volcengine.com/docs/86681/2205640)页面基于该知识库直接与大模型交互问答。

* 在[查看原始文档](https://docs.volcengine.com/docs/86681/2205637)、[查看切片详情](https://docs.volcengine.com/docs/86681/2205638)页面确认导入的文档内容和切片结构。

* 在智能体运行时的 [Agent 中接入该知识库](https://docs.volcengine.com/docs/86681/1883770)，让 Agent 在运行时具备知识检索能力。

* [解除关联关系](https://docs.volcengine.com/docs/86681/2205642) **。**
