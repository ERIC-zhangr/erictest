生命周期时长决定了沙箱实例从创建到自动销毁的存活时间。当需要延长实例的运行时间（例如任务尚未完成）或缩短存活时间（例如提前释放资源）时，可修改生命周期时长。本文介绍如何修改沙箱实例的生命周期时长。

## 操作说明

实例生命周期修改成功后，实例**自动销毁**时间将重置为“**当前时刻**”加上“**新设置的生命周期时长**”。每次修改的实例的总生命周期时长不得超过 86400 秒（即 24 小时）。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“沙箱模板”，单击目标模版名称，在“实例管理”页签单击目标实例操作列的“修改生命周期”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8d313d16a147b4e857af08adf8a32253.png)

3. 在系统弹出的对话框中，修改生命周期时长，单击“确定”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_782d8fbb690e3ad366c3c229f718df8b.png)

4. 修改成功后，在**实例管理**页签，确认目标实例的“自动释放时间”已更新为新设置的时间。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2e8002549d4d5094033ce31e6e44c86b.png)
