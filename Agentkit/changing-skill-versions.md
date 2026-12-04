技能支持持续迭代并发布多个版本，以适配业务需求和功能变化。在技能空间中，可将已添加的技能切换至指定版本，供关联的智能体调用。

> **说明**

> 修改版本前，建议确认目标版本的功能、配置及兼容性，避免影响现有业务。

## 推荐场景

* **版本升级**：将当前技能切换至已发布的新版本，以使用新增功能或修复内容。

* **版本回退**：新版本无法满足业务需求或出现兼容性问题时，可切换至此前发布的稳定版本。

* **灰度验证**：在指定技能空间中切换版本，用于验证不同版本的实际调用效果。

## 前提条件

* 目标技能至少存在两个已发布版本。

* 已创建技能空间，且目标技能已添加至该空间，具体操作请参见 [创建技能空间](https://www.volcengine.com/docs/86681/2137203)。

## 操作步骤

1. 登录[AgentKit控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 选择“技能空间”页签后，单击目标技能空间名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f2a2892c4645a0e666a8c4b7bde1d189.png)

4. 单击“技能管理”页签。

5. 在目标技能“操作”列，单击“修改版本”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_10f356e6e43f4943fcb26e0847ef5aae.png)

6. 在下拉列表选择目标版本，单击“确定”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_908ddf92d3f0e6c4fcf0c5716dc88c9e.png)
