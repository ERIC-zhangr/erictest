当技能对应的后端服务已下线、被新版本替代、或确认不再被任何业务使用时，您可以将其删除以清理无效资源。

> **注意**

* > 删除技能后不可恢复。删除完成后，该技能会同步从所有关联的技能**空间** 中移除，原本已配置该技能的 Agent 也将无法继续调用，可能对相关业务运行造成影响。

* > 执行删除前，建议先确认目标技能已无需继续使用，您可以进入技能[详情](https://docs.volcengine.com/docs/86681/2222932?lang=zh) 页面查看该技能在相关技能**空间** 中的引用情况，评估删除操作是否会影响现有 Agent 的使用。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 选择“技能”页签。

4. 在目标技能“操作”列，单击“删除”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6bd2c65f47ae9b44e5ffa12f75b4dd1b.png)

5. 确认待删除信息无误后，单击“删除”按钮，完成操作。

   > **说明**

   > 若**待删除技能已加入技能空间**，建议您在删除前先核查该技能在相关技能空间中的引用情况及关联 Agent 的调用情况，确认删除操作不会对现有业务产生影响后，再执行删除。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_fb7c0600055c6a71e42f70d69337ecda.png)
