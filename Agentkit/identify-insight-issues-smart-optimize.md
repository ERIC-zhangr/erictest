洞察任务完成后，您可以结合问题描述、修改建议、文件定位及关联运行轨迹，分析问题原因，并通过智能调优或手动修改优化技能。

* **智能调优**：借助系统根据洞察问题及修改建议辅助调整技能，适用于希望减少手动修改工作、快速开展优化的场景。

* **手动修改**：根据修改建议和文件定位，自行调整技能说明、代码或关联资源，适用于需要结合业务规则判断，或精确控制修改范围的场景。

## 前提条件

已存在可用的洞察任务，且任务已执行完成。仅当洞察任务完成后，系统才能生成可供导出的关联问题轨迹。具体操作，请参见 [发起单次洞察](https://docs.volcengine.com/docs/agentkit/initiate-word-insight-tuning?lang=zh)‌ 或 [开启定时洞察](https://docs.volcengine.com/docs/agentkit/schedule-insight-tuning?lang=zh#yWtCdcwP)‌。

## 操作说明

* 建议结合问题优先级、出现次数及业务影响确定处理顺序，优先处理影响任务执行或结果准确性的问题。

* 洞察建议供修改参考，请结合实际业务规则和关联轨迹确认，避免未经核实直接调整技能内容。

## 操作步骤

### 步骤一：进入目标技能详情页

进入待优化技能的详情页面，查看其洞察结果，确保后续分析和修改针对正确的技能。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 选择“技能”页签后，单击目标技能名称，进入详情页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1517143fa6bd85963183f9e2f1479bbe.png)

### 步骤二：查看并定位洞察问题

结合问题描述、修改建议、文件定位及关联运行轨迹，确认问题的触发场景、原因和影响范围，为后续调优明确方向。

1. 在技能详情页面，选择“洞察调优 \> 洞察问题”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_15bfda82617f01ca860b7f50e991d1be.png)

2. （可选）洞察问题默认展示**当前最新版本**的分析结果。如需查看其他版本，可在版本下拉列表中切换，页面将展示所选版本对应的洞察问题。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_86fe0bd29815dbf071ec059f9b9998f6.png)

3. 查看页面中的概览及问题列表，了解洞察执行情况和具体问题。

   |**类别** |**说明** |
   |---|---|
   |定时洞察概览 |展示定时洞察的开启状态、下次运行时间、累计运行次数、已分析轨迹数、总 Token 消耗及新增发现问题数，便于了解定时任务的执行情况和资源消耗。 |
   |问题列表 |展示所选版本的洞察问题，包括优先级、技能版本、问题标题、问题描述、修改建议、文件定位、出现次数和关联问题轨迹，为问题定位和修改提供依据。 |

4. 查看目标问题的**问题描述**和**修改建议**，结合**文件定位**确认涉及的文件及行号。例如，SKILL.md:8\-14 表示问题涉及 SKILL.md 文件的第 8～14 行。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_89f1e1cd9dd34971a6c5996ead422c92.png)

5. 单击**关联问题轨迹**中的轨迹链接，打开执行轨迹查看抽屉，核对问题的触发场景、调用链路及相关事件的输入输出。轨迹详情说明请参见 [步骤五：查看 Agent 执行轨迹（可选）](https://docs.volcengine.com/docs/agentkit/online-test-1?lang=zh#5dRIhuLk)‌。

### 步骤三：技能调优

根据已确认的问题原因和修改范围，选择智能调优或手动修改，调整技能内容，使其符合业务要求。

**方式一：智能调优**

借助系统根据洞察问题及修改建议辅助调整技能，减少手动修改工作。调优后，需核对修改内容是否符合业务预期。

1. 单击“智能调优”按钮，按页面提示完成相关操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f468adf7ed3df67e9b44bd85ca7a3cd1.png)

2. 检查调优后的内容，确认修改符合业务要求，且未影响其他技能能力，详情请参见 [验证优化效果](https://docs.volcengine.com/docs/86681/2856361#XrZNLSIY)。

**方式二：手动修改**

需要结合业务规则判断或精确控制修改范围时，可依据修改建议和文件定位，自行调整技能说明、代码或关联资源。

1. 在问题列表，查看目标问题的命中规则、等级、问题描述及修复建议，确认问题原因和处理方向。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1102a1c7a4adad04e4f51f75a3b38f36.png)

2. 单击**文件定位**信息中对应的文件名称或行号，跳转至问题所在的目标文件。例如，页面显示 **SKILL.md:10** 时，表示本次质量检查检出的质量问题出现在 **SKILL.md** 文件的第 ** 10 ** 行。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_875527109ae06563fcf642235ea0af39.png)

3. 进入技能详情页，修改对应内容。

## 步骤四：验证优化效果

完成技能修改后，使用原问题场景重新测试，并结合评测结果和新的洞察结果，确认问题是否解决，同时检查修改是否影响其他能力。

> **注意**

> 历史洞察记录仅用于问题追溯，不会因问题修复而自动消失。请以修改后的在线测试、评测及新洞察结果作为修复效果的判断依据。

1. **在线测试**

   使用原问题对应的输入和运行条件重新发起在线测试，检查输出结果及执行轨迹是否符合预期。具体操作请参见 [在线测试技能](https://docs.volcengine.com/docs/agentkit/online-test-1?lang=zh)。

2. **技能评测**

   如需批量验证或对比修改前后的效果，可使用相同评测集和评估标准重新发起评测。具体操作请参见 [发起技能评测实验](https://docs.volcengine.com/docs/agentkit/management-skills-assessment?lang=zh)。

3. **再次洞察**

   基于修改后产生的新运行轨迹发起洞察，检查原问题是否仍然存在，以及是否引入新的问题。若问题尚未解决或出现新问题，可参考 [步骤三](https://docs.volcengine.com/docs/86681/2856361#NDS6tzCv) 继续调整并验证。

4. 验证通过后发布新版本，使修改在正式调用中生效，具体操作请参见 [发布技能](https://www.volcengine.com/docs/agentkit/publishing-skills?lang=zh)‌‌。

## 相关操作

|**操作** |**说明** |
|---|---|
|复制调优建议 |单击“复制调优建议”按钮，即可复制页面生成的完整调优建议。<br><br>复制的内容可直接作为后续调优输入，提供给 Agent（如本地 Codex 等工具），辅助自动完成技能修改与优化。也可用于团队评审、问题讨论及优化记录留存。<br><br>> **说明**<br><br><br><br>* > 若将调优建议直接提供给 Agent，建议同时补充问题背景、目标文件及业务要求，便于 Agent 更准确地理解修改范围并执行调优。<br><br><br>* > 复制后，请结合问题描述、文件定位及业务要求核对修改范围，确认后再落地，避免建议与实际业务规则不符。<br><br><br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_21b694565d5101d3f63c229c0bc77b0a.png) |
|导出轨迹到评测集 |将关联问题轨迹沉淀为回归样本，用于后续版本重复验证，详情请参见 [导出轨迹到评测集](https://docs.volcengine.com/docs/agentkit/export-track-to-evaluation-set?lang=zh)。 |
