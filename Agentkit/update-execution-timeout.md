设置合理的执行超时时长，可帮助您在长耗时请求成功率与异常请求资源释放效率之间取得平衡。本文介绍如何调整 AgentKit 智能体运行时单次同步请求的最大执行时长。

## 典型场景

|**场景** |**典型信号** |**操作建议** |
|---|---|---|
|上调执行超时 |* 业务包含复杂工作流或多轮工具调用。<br><br>* 请求需要执行大规模知识库检索或长文本生成。<br><br>* 正常业务请求偶发因达到超时时长被中断。 |可适当上调执行超时，避免正常长耗时请求被提前终止。上调时建议同步关注实例资源占用情况，以及下游模型、工具或检索服务自身的超时限制。 |
|下调执行超时 |* 存在异常死循环或长时间阻塞的请求。<br><br>* 希望失败请求更快返回，并及时释放实例资源。<br><br>* 业务请求通常耗时较短，不需要保留较长等待时间。 |可适当下调执行超时，以及时终止异常请求并释放资源。下调前建议确认正常业务的 P99 执行耗时，避免误杀有效请求。 |

## 使用说明

* **版本要求**：预览模式下，仅 Latest 版本支持更新配置。请先将版本切换为 Latest，再进行操作。

* **生效条件**：修改执行超时后需重新发布才能使新配置生效，同时会生成一个新版本。发布后，新调用的智能体运行时将自动使用最新版本。

## 前提条件

[已创建智能体运行时](https://www.volcengine.com/docs/86681/1844831)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“智能体运行时”。

3. 在智能体运行时列表中，单击目标智能体运行时的名称。

4. 在**配置信息**页签的“基本信息”区域，找到**执行超时**，单击其下方的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1a5bf12c121e79c81297d621ca1c2dd4.png)图标 **。**

   > **注意**

   > 预览模式下，仅 Latest 版本支持更新配置。请先将版本切换为 Latest，再进行操作。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dc346352c224540a91bafcf90a126866.png)

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d88ac4afcec5772358f142bd688c7092.png)

5. 在系统弹出的对话框中，输入新的执行超时时长（取值范围 1 ～ 3600）。

   > 相关配置信息，请参见 [创建运行时（控制台）](https://www.volcengine.com/docs/86681/1844831)。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9e6f80516b7ac4007f8f1294fce53575.png)

6. 单击“确定”按钮，保存草稿配置。

7. 发布智能体运行时，使新配置生效。

   * 预览模式：单击“保存”按钮，保存配置。保存后，您可以基于 Latest 版本调试或 [发布正式版本](https://www.volcengine.com/docs/86681/2173218)。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c4c74e3d2545ee68aabb1b0010baf924.png)

   * 非预览模式：更新配置后，单击页面右上角的“发布”按钮，重新发布才能使新配置生效。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_af9b0717315056b25f4bf72a15ce6588.png)

## 后续操作

* 发布后，可在**版本管理\-发布记录**查看本次生成的新版本记录，并确认新调用是否使用最新版本。

* 如需回滚，可在**版本管理**中切换到历史版本。
