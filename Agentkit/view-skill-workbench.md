技能工作台用于集中展示**近期访问的技能**和**需要关注的技能待办事项**，是查看技能状态、进入常用操作和处理治理任务的快捷入口。通过该页面，可快速定位近期操作过的技能，并集中查看质量、安全和评测相关待办，减少在技能列表页逐条搜索和筛选的操作成本。

### 适用场景

* **快速访问近期技能**

   如需继续查看、编辑更新或删除近期操作过的技能，可在最近访问区域快速定位目标技能，省去反复搜索筛选的步骤。

* **日常技能资产治理**

   定期查看技能资产，统一核查技能状态、质量检查结果、安全风险与评测覆盖情况，完成资产常态化管理。

## 操作说明

**最近访问**区域最多展示最近访问的 **5** 个技能。如需查看更多技能，可前往“技能”列表进行搜索或筛选。[了解更多](https://docs.volcengine.com/docs/agentkit/Viewing_version_details_of_Skills?lang=zh)

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 单击“工作台”页签，可以查看您最近访问技能和需要您关注的事项。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c5595da37cd1c3d8f06f9640c8ee8934.png)

   * **最近访问**

      展示近期访问或操作过的技能，便于快速回到目标技能，并在目标技能所在行单击“详情”按钮 [查看技能详情](https://docs.volcengine.com/docs/agentkit/Viewing_version_details_of_Skills?lang=zh)；单击“更新”按钮 [更新技能](https://docs.volcengine.com/docs/agentkit/Updating_Skills?lang=zh)；或单击“删除”按钮删除技能。

   * **需要你关注**

      需要你关注区域集中展示当前需要处理的技能事项，帮助您快速识别并处理技能质量、安全和评测相关问题。待处理事项分为以下三类：

      > 需要你关注区域仅用于聚合当前待处理的技能事项。如果某类事项下不存在待处理的技能，页面将显示“暂无需要关注的技能”。

      > **注意**

      > 该区域展示的质量问题、安全风险和评测状态均仅针对每个技能的**最新版本**。

      * **质量检查**：展示最新版本中存在 P0 或 P1 级质量问题的技能。您可以单击“优化提高质量”按钮，进入目标技能的质量检查页面，[查看并修复质量检查问题](https://docs.volcengine.com/docs/agentkit/Viewqualityinspection?lang=zh)‌。

      * **安全扫描**：展示最新版本中存在阻塞性安全风险的技能。您可以单击“定位排查风险”按钮进入目标技能安全扫描页面，按照修复建议 [查看并修复安全扫描问题](https://docs.volcengine.com/docs/agentkit/Reviewandfixsecurityscanningissues?lang=zh)‌。

      * **技能评测**：展示最新版本中尚未发起过评测实验的技能。您可以单击“发起评测”按钮，进入目标技能的评测页面并 [发起技能评测实验](https://docs.volcengine.com/docs/agentkit/ManagementSkillsAssessment?lang=zh)‌，以验证技能在指定测试场景下的运行效果。
