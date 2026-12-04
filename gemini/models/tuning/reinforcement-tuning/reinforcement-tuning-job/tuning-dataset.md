---
title: "用于强化学习微调的调优数据集"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset?hl=zh-cn
---

> 此产品为非正式版产品，受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”、[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中的“智能体 AI 服务”条款以及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。我们对正式发布前产品和功能的支持可能比较有限，并且对正式发布前产品和功能的更改可能与其他正式发布前版本不兼容。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。
>
>
>
>
> 这些正式发布前的产品处于内部测试和审核的不同阶段。
>  因此，**请勿在这些产品中使用专有、敏感或其他机密数据**。这些产品仅供客户进行有限的测试和评估，不得用于商业或生产目的。

强化学习微调作业由训练数据集和可选验证数据集驱动。每个数据集都是存储在 Cloud Storage 中的 JSONL 文件，其中每行都是一个调优样本。

本页面介绍了数据集架构、如何使用 `references` 字段进行奖励计算，以及服务强制执行的每种模态的数据集限制。

## 数据集架构

JSONL 数据集文件的每一行都遵循以下架构：

```json
{
  "systemInstruction": {
    "role": string,
    "parts": [
      {
        "text": string
      }
    ]
  },
  "contents": [
    {
      "role": string,
      "parts": [
        {
          // Union field data: text or fileData.
          "text": string,
          "fileData": {
            "mimeType": string,
            "fileUri": string
          }
        }
      ]
    }
  ],
  "references": {
    string: string,
    ...
  }
}
```

`contents` 和 `systemInstruction` 字段使用与 Gemini Enterprise Agent Platform [`generateContent`](../../../../reference/rest/v1/projects.locations.endpoints/generateContent.md) API 相同的架构。`systemInstruction` 仅接受文本。`contents` 可以包含文本或文件数据（图片、音频或视频），但须遵守[数据集限制](../../../../index.md#dataset-limits)。

### `references` 字段

`references` 字段专用于强化学习微调。它会存储奖励函数为模型回答评分所需的任何元数据。它接受字符串到字符串字典。

例如，如果使用字符串匹配奖励来比较模型的回答与已知标准答案，则可以使用如下所示的数据集行：

```json
{
  "systemInstruction": {
    "role": "system",
    "parts": [{ "text": "You are a helpful math tutor." }]
  },
  "contents": [
    {
      "role": "user",
      "parts": [{ "text": "What is 17 * 23? Put your final answer in $\\text{your answer}$." }]
    }
  ],
  "references": {
    "ground_truth_answer": "391"
  }
}
```

奖励函数可以读取 `references["ground_truth_answer"]`，并将其与模型生成的值进行比较。如需详细了解每种奖励类型如何消耗 `references`，请参阅[奖励函数](reward-functions.md)页面。

## 数据集限制

以下限制适用于强化学习微调数据集：

| 规范 | 值 |
| --- | --- |
| 训练数据集中的样本数上限 | 5,000 |
| 验证数据集中的样本数上限 | 如果验证样本超过 1,000 个，则为训练样本数量的 30% |
| 数据集文件大小上限 | 1 GB |
| 每个样本的输入 token 数上限 | 32,768 |
| 每个样本的输出 token 数量上限（包括思考 token） | 32,768 |

### 多模态限制

如果数据集包含图片、音频或视频数据，则适用以下每种模态的限制：

### 音频

| 规范 | 值 |
| --- | --- |
| 每个提示的音频文件数量上限 | 15 |
| 每个选段的音频总时长上限（所有文件） | 10 分钟 |
| 音频文件大小上限 | 100 MB |

### 视频

| 规范 | 值 |
| --- | --- |
| 支持的模型 | 仅限 Gemini 3.5 Flash |
| 每个提示的视频文件数量上限 | 10 |
| 每个样本的视频总时长上限（所有文件） | 5 分钟 |
| 视频文件大小上限 | 20 MB |

### 映像

| 规范 | 值 |
| --- | --- |
| 每个提示的图片数量上限 | 15 |
| 图片文件大小上限 | 20 MB |

## 后续步骤

- 为调优作业[配置超参数](hyperparameters.md)。
- [定义奖励函数](reward-functions.md)。
- [监控作业状态和指标](job-status-metrics-monitoring.md)。
- 按照[Google Cloud 控制台快速入门](../quick-start-console.md)或 [API 快速入门](../quick-start.md)创建您的第一个强化学习微调作业。
