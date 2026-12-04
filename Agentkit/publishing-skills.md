技能完成更新后，需发布新版本，更新后的能力才能在关联的 **Agent** 中生效。本文介绍如何在 **AgentKit** 控制台中发布技能。

## 背景信息

技能支持版本管理，可将同一技能的不同版本发布至不同的技能空间，供对应的 **Agent** 调用，以满足多版本并行、灰度发布等使用场景。

## 前提条件

* 已 [更新技能](https://www.volcengine.com/docs/86681/2205064)。

* 技能已加入至少一个技能空间，详情参见 [加入技能空间](https://www.volcengine.com/docs/86681/2205065)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 选择“技能”页签。

4. 在技能列表页，单击目标技能名称，进入详情页。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_78638a453e4a18ea65a5204e7755df5d.png)

5. 单击页面右上角的“发布”按钮。

6. 在二次确认弹窗中，勾选需要发布生效的目标技能空间。确认所选空间无误后，单击“发布”按钮，即可完成技能新版本发布操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b6ca661f6e1f41cdd0cd16b22d553908.png)

   > **说明**

   > 若发布时提示“当前版本的质量检查结果包含 P0 阻断问题，请确认是否仍要发布”，表示当前技能版本存在阻断级缺陷，可能影响版本的可执行性或安全性。强烈建议进入**质量检查**页面，定位并修复全部 **P0 阻断** 问题后再进行技能发布，详情请参见 [查看并修复质量检查问题](https://docs.volcengine.com/docs/86681/2670598?lang=zh)。

   > ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_085df57c01f88fdbfc2a927f761f5a58.png)

## 后续步骤

技能新版本发布完成后，还需在对应的技能空间中将该技能版本**更新为新发布版本**，更新后的能力才能被 **Agent** 调用。请参见 [修改技能版本](https://docs.volcengine.com/docs/86681/2222934?lang=zh) 完成版本切换。
