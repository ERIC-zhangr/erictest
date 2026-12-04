ArkClaw Sandbox 内置 ArkClaw 实例，此类型沙箱模板下的沙箱实例支持配置消息渠道（如飞书机器人），配置后可以直接在飞书中打开对应机器人，使用自然语言完成日常事务处理与轻量办公自动化。

## 前提条件

已创建 **ArkClaw Sandbox** 类型的沙箱模板，并且在沙箱模板中创建了实例，详细操作请参见 [创建沙箱模板](https://docs.volcengine.com/docs/agentkit/creating-tools)、[手动创建沙箱实例](https://docs.volcengine.com/docs/agentkit/creating-tool-instances)。

## 操作说明

* 为沙箱实例配置了消息渠道后，可以作为对外的用户触达入口，终端用户可以通过配置的消息渠道与实例背后的 Agent 对话。

* 如果沙箱模板开启了快照，为沙箱实例配置了消息渠道后，实例生命周期结束后使用快照恢复沙箱实例，恢复后实例已绑定的消息渠道也会同步恢复。

> **注意**

* > 一个沙箱实例仅可绑定一个机器人。**如果实例已绑定机器人，再次扫码绑定会替换原机器人**。

* > 建议在 ArkClaw Sandbox 等需要给真实用户使用的场景下启用，如果纯调试或演示可直接使用 WebChat 地址。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模板”。

3. 在列表中，单击类型为“ArkClaw Sandbox”的目标沙箱模板名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ed3a2218440ed6cc2251159678a20b00.png)

4. 在“概览”页面“实例列表”区域，单击目标沙箱实例消息渠道列的“连接到飞书”按钮，添加消息渠道。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8fa23206e6774311282ca9f83e15c0b0.png)

5. 单击“生成二维码”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_78d2a121942265db04ab2ddc2292d74c.png)

6. 使用飞书 APP 扫码二维码，根据提示配置飞书应用信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_24cc6617eafaccfbad7c2e673555bbf5.png)

7. 配置成功后，在飞书中打开对应机器人，发送消息即可触发 Agent。机器人会以聊天消息形式回复实例的处理结果，包括运行日志、状态信息等。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_70b94f878fb081ca76d8decdda3a575e.png)
