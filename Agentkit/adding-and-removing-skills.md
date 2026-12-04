技能需加入**技能空间**后，方可被智能体检索和调用。本文介绍如何将已有或新建的技能添加至技能空间，以及如何从空间中移除不再使用的技能。

## 前提条件

* 已创建技能，详情参见 [创建技能](https://www.volcengine.com/docs/86681/2137204)。

* 已创建技能空间，详情参见 [创建技能空间](https://www.volcengine.com/docs/86681/2137203)。

## 在技能空间中添加技能

支持将已有的技能添加至技能空间，也可在添加过程中创建新的技能。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 选择“技能空间”页签后，单击目标技能空间名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c1b6edda4bf75a7e420ff45e2690370d.png)

4. 选择“技能管理”页签后，单击“添加技能”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_133b013955803ea6a5d546b96626c595.png)

5. 按需选择以下方式进行添加 **。**

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8861d3d1b8f7621cafab22a173af1cd9.png)

   * **添加已有技能**：选择目标技能及其版本，并将其添加至当前技能空间。

   * **新建技能后再添加**

      1. 单击“创建新技能”按钮，进入技能创建页面并完成相关配置，具体操作参见 [创建技能](https://www.volcengine.com/docs/86681/2137204)。

      2. 创建完成后，返回当前页面并在“选择已有”中查找并选择新建的技能将其添加至**当前技能空间**。

6. 确认所选技能及版本信息无误后，单击“确定”按钮，完成操作。

## 在技能空间中移除技能

> **注意**

> 技能从技能空间移除后，智能体调用该空间时将无法继续检索或使用该技能，请谨慎操作。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 选择“技能空间”页签后，单击目标技能空间名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7aeb78417e6f6305cc7aac9d20d09e7e.png)

4. 单击“技能管理”页签。

5. 在目标技能“操作”列，单击“移除”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_26c94cd6213428bb0ef4bbe4f743121f.png)

6. 确认待异常信息无误后，单击“移除”按钮，完成操作。

   > **说明**

   > 移除完成后，该技能将不再属于当前技能空间，但不会删除技能本身。如需再次使用，可重新将其添加至对应空间。
