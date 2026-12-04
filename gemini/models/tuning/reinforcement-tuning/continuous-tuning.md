---
title: "针对强化学习微调的持续调优"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/continuous-tuning?hl=zh-cn
---

> 此产品为非正式版产品，受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”、[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中的“智能体 AI 服务”条款以及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。我们对正式发布前产品和功能的支持可能比较有限，并且对正式发布前产品和功能的更改可能与其他正式发布前版本不兼容。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。
>
>
>
>
> 这些正式发布前的产品处于内部测试和审核的不同阶段。
>  因此，**请勿在这些产品中使用专有、敏感或其他机密数据**。这些产品仅供客户进行有限的测试和评估，不得用于商业或生产目的。

通过持续调优，您可以添加更多周期或训练示例，继续调优已调优的模型或模型检查点。使用已调优的模型或检查点作为基础模型，可以更高效地进行调优实验。

您可以出于以下目的使用持续调优：

- 如果现有调优模型出现欠拟合，则使用更多数据进行调优。
- 为了提升性能或使模型能够根据新数据及时更新。
- 进一步自定义现有的调优模型。

## 支持的持续调优模式

支持以下持续调优模式：

- 监督式微调 → 强化学习微调
- 强化学习微调 → 强化学习微调

## 配置持续调优

您可以在 Google Cloud 控制台中或使用 REST API 配置持续调优作业。

### 控制台

如需在 Google Cloud 控制台中配置持续调优作业，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**模型 > 调优**页面。

   [前往**调优**](https://console.cloud.google.com/agent-platform/tuning?hl=zh-cn)
2. 点击**创建经调整的模型**。
3. 在**调优方法**下，选择**强化学习微调**。
4. 在**基本模型**部分中，选择**对已预调优的模型进行调优**。
5. 点击**选择模型**，选择之前调优的模型，然后选择要继续调优的版本或检查点。
6. 继续执行其余步骤，配置奖励函数、训练数据集和超参数。如需了解详情，请参阅 [Google Cloud 控制台快速入门](quick-start-console.md)。

### REST

如需以编程方式配置持续调优作业，请在请求正文中添加一个 `preTunedModel` 代码块，该代码块指向之前调优的模型（以及可选的特定检查点）。请求的其余部分遵循与新的强化学习微调作业相同的架构。

```json
{
  "description": "DESCRIPTION",
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAY_NAME",
  "reinforcementTuningSpec": {
    "trainingDatasetUri": "TRAINING_DATASET",
    "validationDatasetUri": "VALIDATION_DATASET",
    "hyperParameters": HYPERPARAMETERS,
    "singleRewardConfig": REWARD_CONFIG
  },
  "preTunedModel": {
    "tunedModelName": "projects/PROJECT_ID/locations/LOCATION_ID/models/PRETUNED_MODEL_ID",
    "checkpointId": "CHECKPOINT_ID"
  }
}
```

替换以下内容：

- `DESCRIPTION`：调优作业的说明。可选。
- `TUNED_MODEL_DISPLAY_NAME`：调优模型的显示名称。
- `TRAINING_DATASET`：训练数据集 JSONL 文件的 Cloud Storage URI。
- `VALIDATION_DATASET`：验证数据集 JSONL 文件的 Cloud Storage URI。可选。
- `HYPERPARAMETERS`：持续调优作业的超参数配置。如需了解详情，请参阅[超参数](reinforcement-tuning-job/hyperparameters.md)页面。
- `REWARD_CONFIG`：奖励配置。如需了解详情，请参阅[奖励函数](reinforcement-tuning-job/reward-functions.md)页面。
- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION_ID`：位置 ID。
- `PRETUNED_MODEL_ID`：要继续调优的先前调优模型的模型 ID。
- `CHECKPOINT_ID`：之前调优的模型特定检查点的 ID。可选；如果省略，则使用预调优模型的最新检查点。

## 后续步骤

- 为持续调优作业[准备调优数据集](reinforcement-tuning-job/tuning-dataset.md)。
- 为持续调优作业[配置超参数](reinforcement-tuning-job/hyperparameters.md)和[奖励函数](reinforcement-tuning-job/reward-functions.md)。
- 在持续调优运行期间[监控作业状态和指标](reinforcement-tuning-job/job-status-metrics-monitoring.md)。
