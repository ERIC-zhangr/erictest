创建运行时仅支持配置一个 API Key。运行时创建后，您可通过多 API Key 管理能力为不同调用方分别配置独立凭证；需要轮转 Key 时，先新增凭证、再移除旧凭证，全程无需重新部署运行时，可避免服务中断。

本文介绍如何新增、删除运行时的 API Key，以及如何在 API Key 与 OAuth JWT 两种鉴权方式之间切换。

## 使用限制

* 同一个运行时最多同时配置 **5 个**有效 API Key。达到上限后，需先移除已有 Key 并保存，才能继续新增。

* 同一运行时下的 API Key 名称不可重复。

* 已有 Key 的名称不可修改。

* 预览版本与正式版本共用同一组 API Key。

* 为避免运行时无可用凭证，至少需保留一把有效 Key，最后一把有效 Key 不允许删除。

* 新增或删除 Key 后立即生效，无需重新部署运行时，不影响其他 Key 和在途请求。

## 前提条件

* 已创建运行时，并完成首次发布，详见 [创建运行时](https://docs.volcengine.com/docs/agentkit/creating-agent-runtimes-in-console)。

* 运行时当前鉴权方式为 API Key。

## 管理 API Key

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“智能体运行时”。

3. 在智能体运行时列表中，单击目标运行时名称，进入详情页。

4. 在**配置信息**页面下方的**权限与访问控制**区域，管理 API Key。

   **新增 API Key**

1. 单击“修改鉴权配置”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_399ec3b57f8b390a91b7987d1f73d7fb.png)

   2. 在 **API Key 配置**区域，单击“新增 API Key”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a40d571b34321e787143891bc63e7f01.png)

   3. 在新增行的输入框中，填写 API Key 名称。名称必填，且不能与已有 Key 重复。

      > **说明**

      * > 已有 Key 的名称不可修改。

      * > 新增 Key 时系统自动生成密钥，无需手动填写。

   4. 单击“保存”按钮。系统自动生成 Key 值，新 Key 在保存后立即生效。

   **删除 API Key**

> **说明**

   * > 删除 API Key 后，该 Key 立即失效且不可恢复，其他 Key 和 Runtime 运行状态不受影响。

   * > 为避免 Runtime 无可用凭证，至少需保留一把有效 Key。如需更换凭证，请先新增 Key 再删除旧 Key。

   1. 在 **API Key 列表**中，单击对应 Key 操作列的“删除”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_404ff3e578b9d1cda36d165322afcfff.png)

   2. 在弹出的对话框中，单击“确认删除”按钮 **。**

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b9a27672c9e4c5baf23ae45726386d09.png)

   **查看 API Key**

在**权限与访问控制**区域的**入站身份认证**下，以表格形式展示当前运行时的 API Key，包含 **Key 名称**和 **Key 内容**。

   > **说明**

   * > **快速调用**区域展示的 API Key 为 API Key 列表中的第一个 Key，仅用于快速获取调用参数。当运行时配置了多个 API Key 时，其余 Key 不会在该区域展示，您可在下方 API Key 列表中查看和复制。

   * > 当列表中的第一个 Key 被移除并保存后，**快速调用**区域会自动展示新的第一个 Key。

   * **查看明文**：Key 内容默认以掩码显示，单击眼睛图标可查看明文，再次单击可隐藏。

   * **复制 Key**：单击复制图标，可复制对应 Key 值。

   * **删除 Key**：在**操作**列单击“删除”按钮，可删除该 Key。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_480c1c96111e21ce80a2f41aadf7f70b.png)

## 切换鉴权方式为 OAuth JWT

如果需要从 API Key 切换为 OAuth JWT 鉴权，请参见以下操作完成操作。配置前，请确认已 [创建用户池](https://www.volcengine.com/docs/86681/1873447#zL1cxFcx) 和 [客户端](https://www.volcengine.com/docs/86681/1873447#zL1cxFcx)。

> **注意**

> 鉴权方式切换后，调用方的鉴权配置需同步更新，否则将鉴权失败：

* > 切换为 OAuth JWT 后，调用方需改用 JWT 鉴权；原有 API Key 将立即失效且不可恢复。

* > 切回 API Key 鉴权后，调用方需改用新生成的 API Key，原 Key 无法恢复。重新创建 Key，具体操作请参见 [新增 API Key](https://docs.volcengine.com/docs/86681/2607744#IAyhRR2z)。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“智能体运行时”。

3. 在智能体运行时列表中，单击目标运行时名称，进入详情页。

4. 在**配置信息**页面的**权限与访问控制**区域，单击“修改鉴权配置”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_399ec3b57f8b390a91b7987d1f73d7fb.png)

5. 在弹出的对话框中，将**入站身份认证**切换为 **OAuth JWT，** 然后选择**用户池**和**可访问客户端。**

   |参数 |是否必填 |说明 |
   |---|---|---|
   |**用户池** |必选 |在下拉列表中选择目标用户池。 |
   |**可访问客户端** |可选 |支持多选，最多选择 **5 ** 个客户端；未选择时，默认允许所选用户池内的所有客户端访问。 |

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_49206955aef7dce648eecd154673e03f.png)

6. 单击“保存”按钮，鉴权方式切换生效。
