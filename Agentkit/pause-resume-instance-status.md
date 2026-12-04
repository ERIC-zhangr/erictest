沙箱实例**暂停**用于在不删除实例的前提下，暂时停止实例运行并冻结其当前状态。与删除实例不同，暂停后实例本身仍然存在，实例配置与已产生的数据都会保留，仅不再承接新的执行任务。后续需要继续使用时，通过恢复操作即可将实例状态恢复为正常运行，无需重新创建实例或重复初始化环境。本文介绍如何暂停沙箱实例。

## 操作场景

当您在调试、配置变更验证期间或业务临时停用时，希望保留数据并在稍后继续使用同一实例，可以先暂停实例。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模板”，单击目标模板的名称，在“概览”页签下，单击目标实例“操作”列的“更多 \> 暂停”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7e1bf597209dfc73512ded99dfe03997.png)

3. 操作完成后，实例状态变为 **已暂停**。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dcf9e8640f2b665b156ac69d57683c25.png)

4. （可选）后续如需继续使用实例，可恢复实例状态。

   1. 单击目标实例“操作”列的“恢复”按钮，恢复实例状态。

   2. 在弹出的对话框中，设置实例的执行时长（1 分钟～24 小时），单击“恢复”按钮，完成恢复操作。

      > **说明**

      * > 执行时长是指从快照恢复出一个新实例开始计时，到该实例生命周期的时间上限。

      * > 执行时长的取值范围为 1 分钟（包含）～ 24 小时（包含）。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4abf0707f34bd806aaa4eb7ec3bb438d.png)

   3. 恢复后确认实例状态为 **运行中**，单击已恢复实例的实时查看链接，在 Terminal 中运行命令，检查关键文件、配置或依赖是否已回到快照保存时的状态。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e554ef1802b3d25f6bca87edaeb3eb5a.png)
