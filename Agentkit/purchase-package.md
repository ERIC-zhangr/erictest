本文介绍如何在控制台购买套餐包。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航栏，选择“计费管理”。

3. 在**套餐包**页签中，单击“购买套餐包”按钮。

4. 在弹出的对话框中，按需完成以下配置：

   > **注意**

   > 页面展示金额仅供参考，实际金额以官网订单页为准。

   |参数 |说明 |示例 |
   |---|---|---|
   |是否自动续费 |系统默认勾选“自动续费”，以避免到期欠费导致 AgentKit 不可用。您也可手动取消该选项，但需注意在套餐包到期前自行完成手动续费。 |![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_43715f07c3c44abcabea032b08d59b14.png)<br><br> |
   |生效时间 |设置资源包的生效时间。支持选择立即生效或指定时间生效。选择立即生效时，支付成功后生效。 ||
   |AgentKit vCPU 算力包 |选择需要购买的 vCPU 算力包规格。<br><br><br>* 算力包用于抵扣 Runtime、沙箱模板、MCP 资源产生的 vCPU 用量。<br><br>* 支持选择 10,000、50,000、200,000 额度。<br><br><br>> **说明**<br><br><br>> 算力包支持抵扣多种资源类型的用量，但不同资源类型的抵扣规则并不相同。系统会根据资源类型匹配对应的抵扣系数。详细信息请参见 [套餐包概述](https://docs.volcengine.com/docs/agentkit/package-overview?lang=zh#T8WP6IzR)。<br> ||
   |AgentKit 内存包 |选择需要购买的内存包规格。<br><br><br>* 内存包用于抵扣 Runtime、沙箱模板、MCP 资源产生的内存用量。<br><br>* 支持选择 20,000、100,000、400,000 额度。<br><br><br>> **说明**<br><br><br>> 内存包支持抵扣多种资源类型的用量，但不同资源类型的抵扣规则并不相同。系统会根据资源类型匹配对应的抵扣系数。详细信息请参见 [套餐包概述](https://docs.volcengine.com/docs/agentkit/package-overview?lang=zh#T8WP6IzR)。<br> ||
   |购买数量 |设置所选规格的购买份数。购买多份时，系统将按所选规格的单价进行计费。<br><br>> **说明**<br><br><br>> 购买 AgentKit vCPU 算力包时，系统默认会带出同份数的 AgentKit 内存包，您可以根据实际资源使用情况单独调整内存包规格和购买数量。<br> ||

5. 确认套餐信息无误后，单击“购买”按钮。

6. 在跳转后的官网订单页面中，确认订单信息并完成支付。

   支付成功后，套餐包按所选生效时间生效。您可以在 AgentKit 套餐包列表中查看已购买的套餐包。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_476be08074111afd70261aea85144f99.png)
