AgentKit 提供了费用概览能力，帮助用户查看已产生的费用、预估未来支出、了解费用构成。支持费用趋势、明细查询和导出，方便用户核对成本、规划预算。

> **注意**

> 本文图示中的价格仅为示例没有指导意义，具体费用请以控制台实际展示为准。

## 适用场景

* 查看某个日期或日期范围内的云资源费用构成。

* 分析 Runtime、Sandbox 和 Gateway 等组件的主要费用来源。

* 对比各计费项的已发生用量、预测用量和费用占比。

* 导出当前查询范围内的费用明细，用于成本分析。

## **前提条件**

如果您使用火山引擎 IAM 用户进行操作，需要主账号为 IAM 用户授权相关权限后，IAM 用户才可查看费用明细。具体操作请参见 [为 IAM 用户授权使用 AgentKit 权限](https://docs.volcengine.com/docs/agentkit/granting-agentkit-permissions-to-iam-users)。

## 查看 AgentKit 云资源费用趋势

在**金额趋势**模块，您可以查看当前账期内已发生费用与预测费用随时间的变化，并按组件或计费项拆分、按日 / 周 / 月粒度切换统计周期，分析费用走势和构成。

### 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航栏，选择“计费管理”。

3. 在“金额概览”页签，选择需要查看的账期。

   > * 平台默认勾选**显示未来预测**，趋势图将展示截至账期月底的预测数据；取消勾选则仅展示已发生费用。

   > * 若所选账期早于当前月份时，平台不提供未来预测：**显示未来预测** 置灰不可选，**本月预测金额** 显示为 \-\-，并在下方提示"历史账期不提供未来预测"，趋势图仅展示已发生费用。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3e9e4bf7dbd64f00b57ab411dcf876ae.png)

4. 在页面上方查看两个汇总指标：

   * **账期应付金额**：当前账期内已产生的应付费用估算。

   * **本月预测金额**：按当前用量预测的整月费用，统计区间为本月 1 日至月末。

5. 在 **金额趋势** 模块查看费用走势：

   * 实心柱表示账期应付金额（已发生费用），斜纹柱表示预测金额，预测区间会在图中标注起止日期。

   * 在左侧下拉框选择拆分方式：默认为 **不拆分**，也可按组件或计费项拆分，分析费用构成。

   * 在右侧选择 **日 / 周 / 月** 时间粒度，切换统计周期。

   * 图表金额单位为人民币元，时间口径为北京时间（UTC+8）。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_60c3088114c6a151704b3d90aad6efcc.png)

6. 将鼠标放置在目标日期并单击，可在下方的**金额明细**模块查看该日期的费用明细。例如，查看 11 月 09 日的费用明细。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0d8466ac01d50d289192383a52f58048.png)

## 查看费用明细

在**金额明细**模块，您可以按计费项查看 AgentKit 云资源组件的费用构成，包括折后单价、已产生用量、预测用量、应付金额和金额占比，快速定位费用的主要来源；也可以直接导出明细，用于离线核对或存档。若需查看单个实例维度的账单，请参见 [查看 AgentKit 明细账单](https://docs.volcengine.com/docs/agentkit/view_bills)。

### 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航栏，选择“计费管理”。并选择需要查看的账期。

3. 在页面下方的**金额明细**模块查看费用构成：

   * **明细**：以表格展示各计费项的所属组件、折后单价、已产生用量、预测用量、应付金额和金额占比。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ef7e7d746e70b0144df879670188675d.png)

   * **统计**：以环形图展示应付金额合计及各计费项的金额占比，并可通过组件、计费项下拉框筛选查看范围。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6ec1078455f1ecfeac63725cce64a61d.png)

4. （可选）单击页面右上方的“导出明细”按钮，导出当前账期的费用明细文件，用于离线核对或存档。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_97070b31e55d6083eb3a46ff32a1ad3c.png)
