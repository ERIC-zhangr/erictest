沙箱模板支持查看当前模板下的业务实例资源使用情况，并按需设置该模板可创建的最大实例数量。本文介绍资源统计指标的含义，以及如何设置实例容量。

## 统计说明

在沙箱模板详情的“概览”页签中，您可以查看以下资源统计信息：

* **实例总数**：当前模板下已创建的业务实例数量。

* **运行实例数**：当前处于运行状态的实例数量。

* **实例容量**：当前模板已创建实例数量、最大实例数量、当前用户配额及容量使用率。容量使用率按“**已创建数量 ÷ 最大实例数量**”计算。

## 注意事项

* 最大实例数量不能超过当前用户配额。[查看配额](https://docs.volcengine.com/docs/agentkit/limits?lang=zh)

* 达到已设置的最大实例数量后，如需继续创建实例，请先在“实例容量”中提高上限，或删除不再使用的实例以释放容量。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模板”，在列表中单击目标沙箱模板名称。

3. 进入“概览”页签，配置实例数量和预热池。

   **实例数量**

1. 在“实例与容量”卡片中，单击![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ac16d12d39a211b3fd4a832cd10b45a0.png)图标。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6dc2e8432591c131aead78abaf4bca29.png)

   2. 输入或使用加减按钮设置最大实例数量，取值范围为 **1** 至当前用户配额。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_58638971bdf20b84d9b57dd60d7b3de2.png)

   3. 单击“保存”按钮，完成操作。修改后立即生效。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d91b825eff395c03820d56e57b9c046b.png)

   **预热池**

1. 在“实例与容量”卡片中，单击预热池的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ac16d12d39a211b3fd4a832cd10b45a0.png)图标。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_37bdce8344531530074d9d0ebf150798.png)

   2. 输入或使用加减按钮设置最大预热实例数量。

      * 取值范围为 **1** 至当前用户配额，设置为 **0 ** 表示关闭预热。

      * 预热池会提前启动并维护空闲实例，创建请求满足兼容条件时优先分配。

      > **注意**

      > **空闲预热实例持续占用计算资源并产生费用**，未创建业务实例不代表没有费用。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_064a84b77166d9e3ee471db1ec3b691d.png)

   3. 单击“保存”按钮，完成预热池配置，配置完成后可刷新查看当前空闲实例。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f12a908ee3516e9f9d13c27ace032f67.png)
