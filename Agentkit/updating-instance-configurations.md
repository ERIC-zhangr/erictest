通过合理设置请求并发数，您可以在实例吞吐量与后端资源压力之间取得平衡。本文介绍如何调整 AgentKit 单个智能体运行时实例的请求并发数。

## 典型场景

|**场景** |**典型信号** |**操作建议** |
|---|---|---|
|上调并发数 |* 高峰期会话被限流拒绝。<br><br>* 实例 CPU、内存资源仍有富余。<br><br>* 智能体任务以等待大模型 / 知识库 / 工具调用等 I/O 为主。 |可上调并发数，提升单实例吞吐量，承载更多并行会话。 |
|下调并发数 |* 实例内存高负载。<br><br>* 偶发进程崩溃。<br><br>* 下游依赖服务存在并发上限。<br><br>* 长耗时、计算复杂的智能体会话较多。 |下调并发数，降低单实例压力，保护后端资源，提升链路稳定性。若整体流量不足，建议改用[新增实例](https://docs.volcengine.com/docs/86681/2667389)**做水平扩容**，而非继续上调单实例并发数。 |

## 使用说明

* **版本要求**：预览模式下，仅 Latest 版本支持更新配置。请先将版本切换为 Latest，再进行操作。

* **生效条件**：修改单实例请求并发数后需**重新发布**才能使新配置生效，同时会生成一个新版本。发布后，新调用的智能体运行时将自动使用最新版本。

* **取值范围**：单实例请求并发数取值范围为 10～1000。

## 前提条件

已[通过控制台创建智能体运行时](https://www.volcengine.com/docs/86681/1844831)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“智能体运行时”。

3. 在智能体运行时列表中，单击目标智能体运行时的名称。

4. 在**配置信息**页签的“基本信息”区域，找到**单实例请求并发数**，单击其下方的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1a5bf12c121e79c81297d621ca1c2dd4.png)图标 **。**

   > **注意**

   > 预览模式下，仅 Latest 版本支持更新配置。请先将版本切换为 Latest，再进行操作。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dc346352c224540a91bafcf90a126866.png)

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ee9e8bd43efdca52262b65de9fcf4d8e.png)

5. 在系统弹出的对话框中，输入新的并发数（取值范围 10～1000）。

   > 相关配置信息，请参见[创建运行时（控制台）](https://www.volcengine.com/docs/86681/1844831)。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6a90170179b844ef9a5fec2b86fb43a8.png)

6. 单击“确定”按钮，保存草稿配置。

7. 发布智能体运行时，使新配置生效。

   * 预览模式：单击“保存”按钮，保存配置。保存后，您可以基于 Latest 版本调试或[发布正式版本](https://www.volcengine.com/docs/86681/2173218)。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c910b8ac4100263209f8e458467ae0de.png)

   * 非预览模式：更新配置后，单击页面右上角的“发布”按钮，重新发布才能使新配置生效。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_af9b0717315056b25f4bf72a15ce6588.png)

## 后续操作

* 发布后，可在**版本管理\-发布记录**查看本次生成的新版本记录，并确认新调用是否使用最新版本。

* 如需回滚，可在**版本管理**中切换到历史版本。
