您可以根据实际查看需求，自主定义各列表页中的字段展示内容。通过字段展示配置，您可以控制表格中显示哪些字段，并调整字段的展示顺序，从而更高效地浏览、筛选和定位关键信息。

该功能适用于数据集字段较多、不同角色关注字段不同，或需要临时隐藏低频字段、突出核心字段的场景。

> **说明**

> 字段展示配置仅影响当前列表页的显示效果，不会修改数据本身、数据集 Schema 或已有评测结果。

## 操作说明

各列表页均包含固定字段，固定字段用于保证列表基础识别和操作能力，因此默认展示，不支持隐藏。不同列表的**固定字段**如下：

|**功能列表** |**固定展示字段** |
|---|---|
|数据集列表 |名称、操作 |
|数据列表 |Item ID |
|数据处理 |名称、操作 |
|评估实验 |实验名称、操作 |
|评估器中心 |评估器名称、操作 |

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 进入目标列表页。

   |功能列表 |进入路径 |
   |---|---|
   |评估实验 |在左侧导航树，选择“评测 ** ** \> 评估实验”，进入评估实验列表页。<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_594421834541cf515c5aafa013ac6add.png) |
   |数据集列表 |1. 在左侧导航树，选择“评测 ** ** \> 数据中心”。<br><br>2. 单击“数据集”页签，进入数据集列表页。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6729c1002fc886577dab1c9e6f5123c0.png) |
   |数据列表 |1. 在左侧导航树，选择“评测 ** ** \> 数据中心”。<br><br>2. 单击“数据集”页签。<br><br>3. 单击目标数据集名称，进入数据列表页。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f529d052b0f44d55cd0560f734266675.png) |
   |数据处理 |1. 在左侧导航树，选择“评测 ** ** \> 数据中心”。<br><br>2. 单击“数据处理”页签，进入数据处理列表页。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b78ec0f74e5bb4dfd3981c092d67845b.png) |
   |评估器中心 |在左侧导航树，选择“评测 ** ** \> 评估器中心”，进入评估器中心列表页。<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_907bef853d8066ec6fe1019c5781593f.png) |

3. 在目标列表页右上角，单击![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d6ec1922887a6cb539289784f665a0bd.png)图标，打开字段配置面板。

4. 按需调整展示在列表页的字段或字段位置。

   > **说明**

   > 数据列表中可配置的字段通常来源于数据集[**Schema**](https://docs.volcengine.com/docs/agentkit/manage-schema?lang=zh)。不同数据集的 Schema 不同，因此可选字段可能不同，请以控制台实际展示为准。

   * **展示字段**：勾选需要在列表中显示的字段，下图以数据集列表为例说明。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ad2f3bdd0a85d44d5730308b8e8bcdc8.png)

   * **隐藏字段**：取消勾选不需要显示的字段。

   * **调整字段顺序**：单击目标字段，并将其拖拽到合适位置后松开鼠标，即可调整字段在列表中的展示顺序。

      > **说明**

      > 数据处理列表字段不支持调整位置。

5. 配置完成后，单击“应用”按钮，系统会按照您的配置在当前列表页展示对应字段。
