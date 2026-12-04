沙箱实例的实例规格（vCPU 与内存）和磁盘容量决定了实例的计算能力。当业务负载发生变化（例如需要处理更大规模的代码编译或更高并发的任务）时，可通过更新实例规格来调整计算资源。本文为您介绍如何更新实例规格和磁盘容量。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模板”。

3. 在“沙箱模板”列表，单击目标模板名称，在“概览”页签右侧区域，单击“实例规格”或“磁盘容量”后的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1a5bf12c121e79c81297d621ca1c2dd4.png)图标 **。**

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_aaf11a8c9296df4089718fa19e1f1ab8.png)

4. 在系统弹出的对话框中更新目标资源配置，单击“确定”按钮，完成操作。

   * **磁盘容量现在**：仅支持 10～40 GB 的整数。

   * **规格配置要求**

      * vCPU：2～16 核。

      * 内存：4～128 GiB。

   * **vCPU 和 内存配比要求**：

      * vCPU 值为整数时，比值为 1:2、1:4、1:8。

      * vCPU 值为非整数时，比值为 1:2、1:4。

   > **说明**

   > 预置模板不同，实例规格的范围存在差异。

   * > ArkClaw Sandbox、Hermes Sandbox 的实例规格 vCPU 最小值为 4，最大值为 16，内存最小值为 8 GiB，最大值为 128 GiB。

   * > Code Sandbox、Skills Sandbox、AIO Sandbox 的实例规格 vCPU 最小值为 2，最大值为 16，内存最小值为 4 GiB，最大值为 128 GiB。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_71627080e30057cba0739f97467bd4b1.png)

5. 更新成功后，在“配置信息”页签**基本信息**区域，确认相关配置已更新。配置更新后对已有实例不生效，新创建的实例将使用更新后的配置。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1e961fa9eed8fe63bb394c6f28e98293.png)
