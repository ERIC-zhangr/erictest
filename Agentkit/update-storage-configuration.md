沙箱模板的存储配置用于管理 TOS（Tinder Object Storage）挂载点。通过挂载 TOS 存储桶，沙箱实例可以持久化数据或共享文件。当需要新增挂载点以扩展存储，或删除不再需要的挂载点时，可执行此操作。本文介绍如何更新存储配置。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模板”。

3. 在沙箱模板列表中，单击目标模板名称，在右上角单击“编辑”按钮 **。**

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9592cd07849730df9ae94f525e67bd66.png)

4. 在“编辑沙箱模板”页签“存储资源（可选）”区域，单击启用/添加/删除 TOS 挂载点，参数说明详见 [创建沙箱模板](https://www.volcengine.com/docs/agentkit/creating-tools)，完成后单击“保存”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_99d1303bc2950f0a617b6912eb6e28ba.png)

5. 更新成功后，在“概览”页签右侧**存储**区域确认 TOS 挂载点列表已更新。存储配置更新后，新创建的实例将使用更新后的存储挂载配置，已有实例的存储挂载不会自动变更。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a8be77643a00594e3847f80dc269a03d.png)
