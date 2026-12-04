通过**导出轨迹到评测集**，可将洞察发现的问题轨迹转化为评测样本，用于后续技能评测和回归验证。

## 适用场景

* **问题回归验证**：问题修复后，将对应运行轨迹沉淀为回归样本，用于后续版本验证，避免同类问题再次出现。

* **补充评测样本**：基于真实运行轨迹丰富评测集，提升评测样本的真实性和针对性，使评测结果更贴近实际使用场景。

* **版本迭代验证**：将线上暴露的问题纳入后续评测，在版本迭代或发布前重复验证，确保问题得到有效解决且未再次引入。

## 前提条件

已存在可用的洞察任务，且任务已执行完成。仅当洞察任务完成后，系统才能生成可供导出的关联问题轨迹。具体操作，请参见 [发起单次洞察](https://docs.volcengine.com/docs/agentkit/initiate-word-insight-tuning?lang=zh)‌ 或 [开启定时洞察](https://docs.volcengine.com/docs/agentkit/schedule-insight-tuning?lang=zh#yWtCdcwP)‌。

## 操作说明

导出的是问题对应的运行轨迹，用于补充评测集样本，不会直接修改原有技能内容。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 选择“技能”页签后，单击目标技能名称，进入详情页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1517143fa6bd85963183f9e2f1479bbe.png)

4. 在技能详情页面，选择“洞察调优  **\>**  洞察问题”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_15bfda82617f01ca860b7f50e991d1be.png)

5. 在问题列表中找到需要沉淀为回归样本的问题，单击目标轨迹查看执行详情，确认该记录能够反映问题的触发场景，作为后续导出的样本依据。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_da2d07b64cf0a68a4ee077da59f1d4a3.png)

6. 单击页面上方的“导出轨迹到评测集”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_14cfd5e551a4a0871d8e01a041aa1dab.png)

7. 在弹出的导出轨迹到评测集对话框中，完成以下配置：

   1. **关联问题轨迹**：选择需要导出的轨迹。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_793c7150bb0d540cf71a50230d291afa.png)

   * **目标评测集**：选择要写入的评测集。[了解更多](https://docs.volcengine.com/docs/agentkit/create-dataset?lang=zh)

   * **字段映射**：将轨迹信息映射到评测集字段。目标评测集中的字段映射需与轨迹信息完成正确映射，否则可能影响后续评测使用。配置时，请重点核对以下内容：

      |核对项 |**说明** |
      |---|---|
      |字段含义 |将轨迹信息映射到含义一致的数据集字段。例如，将“任务输入”映射到 input，避免误填到输出或参考答案字段。 |
      |数据类型 |确认轨迹内容符合目标字段的数据类型。例如，String 字段接收文本，Object、Array 等字段需符合相应结构要求。 |
      |必填字段 |确保目标评测集中的必填字段均有有效内容。若轨迹中缺少所需信息，请补充样本或调整映射，避免后续评测因数据缺失而无法正常执行。 |
      |样本对应关系 |同一条样本中的输入、输出及参考信息应对应同一个任务。历史实际输出不应直接当作正确的参考答案，需结合业务标准核实。 |
      |脱敏设置 |涉及个人信息或敏感业务数据时，按需开启**是否脱敏**，并确认脱敏后的内容仍保留评估所需信息。 |

8. 确认无误后，单击“导出”按钮。

9. 当页面提示“轨迹导出任务已创建”后，可单击“查看导出进度”按钮，查看任务执行情况。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_04209f27a699afab37516c8646b0e290.png)

## 后续步骤

1. **检查导出样本**：导出完成后，建议先前往目标评测集查看新增样本，确认字段映射、样本内容及数据格式符合预期。详情请参见 [查看数据集及其数据](https://docs.volcengine.com/docs/agentkit/view-dataset?lang=zh)。

2. **发起技能评测**：确认样本无误后，使用该评测集发起技能评测，验证技能优化效果。详情请参见 [发起技能评测实验](https://docs.volcengine.com/docs/agentkit/management-skills-assessment?lang=zh)。
