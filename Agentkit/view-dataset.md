通过查看数据集及其数据，可获取数据集基础信息、版本状态、字段结构与样本内容，可以用于核验数据、对比版本差异，为后续版本发布、数据增删改、评测实验配置提供依据。

## 注意事项

* **字段列会随 Schema 变化**

   数据集详情页中的字段列由数据集 [Schema](https://docs.volcengine.com/docs/agentkit/manage-schema?lang=zh) 决定，不同数据集展示的字段可能不同。

* **注意版本差异**

   数据集详情页支持查看不同版本的数据。不同版本的数据内容可能存在差异，请确认当前查看的是目标版本。

* **查看样本详情便于排查问题**

   如果样本内容异常或字段值不符合预期，可以进入数据详情面板查看完整字段内容，以便进行问题排查和变更追溯。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“评测 ** \>**  数据中心”。

3. 选择“数据集”页签，可查看当前所有数据集的名称、状态、数据项、数据回流、关联实验等。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c2277457bbd761855be776cc55fce6aa.png)

4. 单击目标集群名称或“详情”按钮，可查看如下信息：

   |分类 |参数/操作 |说明 |
   |---|---|---|
   |数据集详情 |版本信息 |展示当前数据集的版本信息。通过版本下拉框，可切换查看不同版本的数据内容。不同版本的数据结构和样本内容可能存在差异，请确认当前查看的是目标版本。<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8457f5a494a0bb11e377d2fc4ddeb85a.png) |
   ||查看 Schema |单击“查看 Schema”按钮，可查看当前数据集的字段定义，包括字段名称、字段类型、字段说明和是否必填等信息。详情请参见 [管理 Schema](https://docs.volcengine.com/docs/agentkit/manage-schema?lang=zh)。 |
   ||样本状态筛选 |展示样本状态筛选项，通过筛选，可快速定位目标状态的样本数据，支持：<br><br><br>* **全部状态**：当前数据集中的全部样本。<br><br>* **生效**：当前处于可用状态的样本。<br><br>* **冲突**：当前样本数据与预期的 Schema 定义不一致，通常是因为数据中缺少 Schema 中定义的必填字段，导致系统无法完成数据导入或校验。<br><br>   > **说明**<br>   <br><br>   > 出现冲突状态时，建议您检查缺失字段，并通过 [重新导入或手动新增数据](https://docs.volcengine.com/docs/agentkit/add-data?lang=zh) 补充缺失内容，使数据重新满足 Schema 要求。<br>    |
   ||搜索 |用于按 Item ID 或字段值搜索数据，便于快速定位目标数据。 |
   ||字段列展示 |展示当前数据集样本列表中的字段列，您可以按需 [自定义列表展示字段](https://docs.volcengine.com/docs/agentkit/configure-dataset-data-list-fields?lang=zh)。 |
   ||数据列表 |展示当前数据集中的所有样本数据，包括数据的 ID、状态和各字段内容，用于帮助用户整体查看数据集内容。<br><br>> ID：数据的唯一标识，单击目标 ID，可进入数据详情面板查看该样本的完整字段内容。您还可以单击“编辑”按钮，修改相关字段值，[了解更多](https://docs.volcengine.com/docs/agentkit/modify-dataset?lang=zh#AWppOGlo) |
   |数据详情 |字段内容 |单击目标 ID，展示目标字段的详细内容。对于文本字段，可直接查看完整文本，对于复杂结构字段，可按 JSON 形式查看内容。<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a10cb3be638d5d88fd40795fe44ad1f7.png) |
   ||复制 |单击“复制”按钮，可复制当前样本内容，便于后续排查、对比或复用。 |
   ||上一个 / 下一个 |单击“上一个”按钮或“下一个”按钮，可切换查看相邻样本的数据详情，便于连续浏览样本内容。 |
