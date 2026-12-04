修改数据集用于维护数据集的基础信息和样本内容，帮助您根据业务变化、评测需求或数据质量反馈及时更新数据集。您可以修改数据集名称、标签和描述等基本信息，也可以对数据集中已添加的样本数据进行编辑或删除。

## 修改数据集基本信息

您可以在数据集详情页中修改数据集的名称、标签和描述等基础信息，便于后续检索、分类和管理。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“评测 ** \>**  数据中心”。

3. 选择“数据集”页签，并单击目标数据集名称或“详情”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e6a146fdfb2ce815055d144e6661f4f5.png)

4. 单击数据集名称右侧的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_81d79bb22d9dda57122f0c8446ddcf9a.png)图标，在弹出的编辑面板中，按需修改以下信息：

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_51ee318a546d62020394e9d01b356221.png)

   * **名称**：用于标识当前数据集；

   * **标签**：用于分类和检索，输入后可按 Enter 确认；

   * **描述**：用于补充说明数据集用途、来源或适用场景。

5. 确认信息无误后，单击“保存”按钮。

## 修改数据集中已添加数据

您可以对数据集中的单条样本数据进行编辑，更新其字段值，以修正错误内容或补充缺失信息。

> **注意**

* > 样本数据可编辑字段由当前数据集 [Schema](https://docs.volcengine.com/docs/agentkit/manage-schema?lang=zh) 决定，不同数据集展示的字段可能不同，请以控制台实际展示为准。

* > 修改样本数据后，可能会影响后续评测实验的输入内容、评估结果和历史版本对比结果。为避免影响实验复现和结果分析，建议在修改前确认该样本是否仍被相关 [评估实验](https://docs.volcengine.com/docs/agentkit/create-evaluation-experiment?lang=zh) 使用，并谨慎操作。

* > 仅支持修改 **Latest（可编辑）** 版本中的数据内容，历史版本仅支持查看，不支持直接编辑。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“评测 ** \>**  数据中心”。

3. 选择“数据集”页签，并单击目标数据集名称或“详情”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e6a146fdfb2ce815055d144e6661f4f5.png)

4. 在数据列表，单击目标数据 ID。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_56bf2f72acf5acf5248913b3b4a92569.png)

5. **定位待修改的样本数据**

   单击左侧字段列表中的目标字段名称，查看当前字段对应的样本数据。如需切换到同一字段的相邻样本，可单击右下角的“上一个”或“下一个”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_71fc818df3afd9941281cce9d30c9894.png)

6. 选择目标字段及对应样本数据后，单击右上角的“编辑”按钮，进入编辑模式。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_fc0310275275f3906ce166b0b2722485.png)

7. 根据当前 Schema 中定义的字段名称、字段类型和必填规则，修改对应字段内容。

   * 对于 String 类型字段，可直接编辑文本内容；

   * 对于 Object、Array 或 ATIF 类型字段，请填写合法的 JSON 内容。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a3b89dd3120aee4e7789b037ae65a7a8.png)

8. 修改完成后，单击“保存 Case”按钮，完成当前样本数据更新。

9. （可选）如需继续修改其他样本数据，重复步骤 5～7，进行其他样本数据更新。

10. 修改完成后，单击“关闭”按钮，退出当前面板。
