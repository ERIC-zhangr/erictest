---
title: "机器学习服务的位置"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations?hl=zh-cn
---

对 Gemini Enterprise Agent Platform 机器学习功能的支持因区域而异。
本页面列出了不同[区域](https://cloud.google.com/about/locations?hl=zh-cn)中特定功能的可用性。对于 Agent Platform 的所有功能，Google 仅在您指定的区域中存储和处理数据，但数据标签任务以及[实验性或预览版发布状态](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)的任何功能除外。

如需了解哪些区域支持 Google 及合作伙伴模型以及生成式 AI 功能，请参阅[部署和端点](../../resources/locations.md)。

如需查看代理支持的位置，请参阅[支持的位置](../../resources/agent-locations.md)。

## 选择您的位置

在[创建数据集](../datasets/overview.md)、[训练不使用代管式数据集的自定义训练模型](../training/overview.md)或[导入现有模型](../model-registry/import-model.md)时，您可以选择任何受支持的位置。一般来说，您应该使用与您的物理位置或目标用户的物理位置最接近的区域，但请检查您要使用的 Agent Platform 功能[在您的区域中是否受支持](../../index.md#feature-availability)。Agent Platform 不支持全球位置。

对于创建数据集或导入模型以外的其他操作，您必须使用正在操作的资源的位置。例如，在创建使用代管式数据集的训练流水线时，您必须使用数据集所在的区域。

### 使用 Google Cloud 控制台指定位置

使用 Google Cloud 控制台时，您可以通过位置下拉菜单指定位置：

![位置下拉菜单](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/general/images/location-dropdown.png?hl=zh-cn)

### 使用 Agent Platform API 指定位置

您可以使用适当的区域端点为 Agent Platform API 请求指定位置。

例如，如需在 `europe-west4` 区域发出请求，请使用以下端点：

```
https://europe-west4-aiplatform.googleapis.com
```

如需在 `us-central1` 区域发出请求，请使用以下端点：

```
https://us-central1-aiplatform.googleapis.com
```

指定资源时，请使用资源的区域名称作为位置。例如，应使用以下路径指定 `us-central1` 区域中的数据集：

`projects/PROJECT/locations/us-central1/datasets/DATASET_ID`

请参阅[支持的服务端点列表](../../reference/rest.md#service-endpoint)。

## 机器学习服务适用的位置

Agent Platform 机器学习服务在以下区域提供：

### 美国

- 俄亥俄州哥伦布 (`us-east5`)
- 德克萨斯州达拉斯 (`us-south1`)
- 爱荷华 (`us-central1`)
- 内华达州，拉斯维加斯 (`us-west4`)
- 加利福尼亚州洛杉矶 (`us-west2`)
- 南卡罗来纳州蒙克斯科纳 (`us-east1`)
- 北弗吉尼亚 (`us-east4`)
- 俄勒冈 (`us-west1`)
- 犹他州盐湖城 (`us-west3`)

### 加拿大

- 蒙特利尔 (`northamerica-northeast1`)
- 多伦多 (`northamerica-northeast2`)

### 南美洲

- 智利圣地亚哥 (`southamerica-west1`)
- 巴西圣保罗 (`southamerica-east1`)

### 非洲

- 南非约翰内斯堡 (`africa-south1`)

### 欧洲

- 比利时 (`europe-west1`)
- 芬兰 (`europe-north1`)
- 德国法兰克福 (`europe-west3`)
- 英国伦敦 (`europe-west2`)
- 西班牙马德里 (`europe-southwest1`)
- 意大利米兰 (`europe-west8`)
- 荷兰 (`europe-west4`)
- 法国巴黎 (`europe-west9`)
- 意大利都灵 (`europe-west12`)
- 波兰华沙 (`europe-central2`)
- 瑞士苏黎世 (`europe-west6`)

### 亚太地区

- 中国香港 (`asia-east2`)
- 印度尼西亚雅加达 (`asia-southeast2`)
- 澳大利亚墨尔本 (`australia-southeast2`)
- 印度孟买 (`asia-south1`)
- 印度德里 (`asia-south2`)
- 日本大阪 (`asia-northeast2`)
- 韩国首尔 (`asia-northeast3`)
- 新加坡 (`asia-southeast1`)
- 澳大利亚悉尼 (`australia-southeast1`)
- 台湾 (`asia-east1`)
- 日本东京 (`asia-northeast1`)

### 中东

- 沙特阿拉伯达曼 (`me-central2`)
- 卡塔尔多哈 (`me-central1`)
- 特拉维夫 (`me-west1`)

Google Cloud 还为 Agent Platform 以外的产品提供[其他区域](https://cloud.google.com/about/locations?hl=zh-cn)。

### 功能可用性

部分 Agent Platform 功能仅在部分区域提供。下表列出了每个区域中可用的功能。

> 部分 Agent Platform 组件的位置单独列出。请参阅以下内容：
>
>
>
>
> - [Colab Enterprise 所在位置](https://docs.cloud.google.com/colab/docs/locations?hl=zh-cn)
> - [Agent Platform Workbench 位置](../../index.md#workbench-locations)

借助以下可排序的表，您可以选择不同的选项来查看 Agent Platform 功能的可用位置。例如，如需查看欧洲可使用 Agent Platform Feature Store 的区域列表，您可以从**选择位置**下拉菜单中选择**欧洲**，以及从**选择特征**下拉菜单中选择 **Agent Platform Feature Store**。

非洲
亚太地区
欧洲
中东
北美洲
南美洲

适用于图片数据的 AutoML
适用于表格数据的 AutoML
AutoML 预测
自定义模型批量推理
自定义模型在线推理
自定义模型训练
为数据加标签
模型监控
Model Registry
Agent Platform Vertex AI Neural Architecture Search
Ray on Agent Platform
Vector Search
Agent Runtime
Gemini Enterprise Agent Platform 实验
Agent Platform Feature Store
Agent Platform 流水线
Vertex AI TensorBoard
Agent Platform Vizier
Vertex Explainable AI
Agent Platform 机器学习元数据

| 区域 | 位置 | 功能 |
| --- | --- | --- |
| `asia-east1` | 亚太地区台湾彰化 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 为数据加标签 - 模型监控 - Model Registry - 神经架构搜索 - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `africa-south1` | 非洲南非约翰内斯堡 | - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `asia-east2` | 亚太地区香港 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `asia-northeast1` | 亚太地区日本东京 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `asia-northeast2` | 亚太地区日本大阪 | - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Vector Search - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier |
| `asia-northeast3` | 亚太地区韩国首尔 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `asia-south1` | 亚太地区印度孟买 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `asia-southeast1` | 亚太地区新加坡裕廊西 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - 神经架构搜索 - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `asia-southeast2` | 亚太地区印度尼西亚雅加达 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `australia-southeast1` | 亚太地区澳大利亚悉尼 | - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `australia-southeast2` | 亚太地区澳大利亚墨尔本 | - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Vector Search - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier |
| `europe-central2` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲波兰华沙 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `europe-north1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲芬兰哈米纳 | - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Vector Search - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier |
| `europe-southwest1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲西班牙马德里 | - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Vector Search - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `europe-west1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲比利时圣吉斯兰 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - 神经架构搜索 - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `europe-west2` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲英国伦敦 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 为数据加标签 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `europe-west3` | 欧洲德国法兰克福 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 为数据加标签 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `europe-west4` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲荷兰埃姆斯哈文 | - 适用于图片数据的 AutoML - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 为数据加标签 - 模型监控 - Model Registry - 神经架构搜索 - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `europe-west6` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲瑞士苏黎世 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `europe-west8` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲意大利米兰 | - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Vector Search - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier |
| `europe-west9` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲法国巴黎 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `europe-west12` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲意大利都灵 | - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `me-central1` | 中东卡塔尔多哈 | - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Vector Search - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `me-central2` | 中东沙特阿拉伯达曼 | - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Vector Search - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `me-west1` | 特拉维夫、以色列、中东 | - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `northamerica-northeast1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 北美洲魁北克省蒙特利尔 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `northamerica-northeast2` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 北美洲安大略省多伦多 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `southamerica-east1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 南美洲巴西圣保罗省奥萨斯库 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `southamerica-west1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 南美洲智利圣地亚哥 | - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Vector Search - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier |
| `us-central1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 北美洲爱荷华州康瑟布拉夫斯 | - 适用于图片数据的 AutoML - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 为数据加标签 - 模型监控 - Model Registry - 神经架构搜索 - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `us-east1` | 北美洲南卡罗来纳州蒙克斯科纳 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - 神经架构搜索 - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `us-east4` | 北美洲弗吉尼亚阿什本 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - 神经架构搜索 - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `us-east5` | 北美洲俄亥俄州哥伦布 | - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `us-south1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 北美洲德克萨斯州达拉斯 | - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `us-west1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 北美洲俄勒冈州达尔斯 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - 神经架构搜索 - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `us-west2` | 北美洲加利福尼亚州洛杉矶 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `us-west3` | 北美洲犹他州盐湖城 | - 适用于表格数据的 AutoML - AutoML 预测 - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |
| `us-west4` | 北美洲内华达州拉斯维加斯 | - 适用于表格数据的 AutoML - 自定义模型批量推理 - 自定义模型在线推理 - 自定义模型训练 - 模型监控 - Model Registry - Vector Search - Gemini Enterprise Agent Platform 实验 - Agent Platform 流水线 - Vertex AI TensorBoard - Agent Platform Vizier - Vertex Explainable AI |

* 带有星号的单元表示在相应区域中，该服务可通过 Agent Platform API 使用，但在 Google Cloud 控制台中不可用。

### Agent Platform Workbench 位置

Agent Platform Workbench 实例可在以下可用区使用。

亚太地区
欧洲
中东
北美洲
南美洲

| 区域 | 位置 | 可用区 |
| --- | --- | --- |
| `asia-east1` [*](../../index.md#instances-footnote) | 亚太地区台湾彰化 | `asia-east1-a` `asia-east1-b` `asia-east1-c` |
| `asia-east2` | 亚太地区香港 | `asia-east2-a` `asia-east2-b` `asia-east2-c` |
| `asia-northeast1` | 亚太地区日本东京 | `asia-northeast1-a` `asia-northeast1-b` `asia-northeast1-c` |
| `asia-northeast3` | 亚太地区韩国首尔 | `asia-northeast3-a` `asia-northeast3-b` `asia-northeast3-c` |
| `asia-south1` | 亚太地区印度孟买 | `asia-south1-a` `asia-south1-b` `asia-south1-c` |
| `asia-south2` | 亚太地区印度德里 | `asia-south2-a` `asia-south2-b` `asia-south2-c` |
| `asia-southeast1` | 亚太地区新加坡裕廊西 | `asia-southeast1-a` `asia-southeast1-b` `asia-southeast1-c` |
| `asia-southeast2` [*](../../index.md#instances-footnote) | 亚太地区印度尼西亚雅加达 | `asia-southeast2-a` `asia-southeast2-b` `asia-southeast2-c` |
| `australia-southeast1` | 亚太地区澳大利亚悉尼 | `australia-southeast1-a` `australia-southeast1-b` `australia-southeast1-c` |
| `europe-central2` [*](../../index.md#instances-footnote) ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲波兰华沙 | `europe-central2-a` `europe-central2-b` `europe-central2-c` |
| `europe-west1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲比利时圣吉斯兰 | `europe-west1-b` `europe-west1-c` `europe-west1-d` |
| `europe-west2` [*](../../index.md#instances-footnote) ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲英国伦敦 | `europe-west2-a` `europe-west2-b` `europe-west2-c` |
| `europe-west3` [*](../../index.md#instances-footnote) | 欧洲德国法兰克福 | `europe-west3-a` `europe-west3-b` `europe-west3-c` |
| `europe-west4` [†](../../index.md#instances-second-footnote) ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲荷兰埃姆斯哈文 | `europe-west4-a` `europe-west4-b` `europe-west4-c` |
| `europe-west6` [*](../../index.md#instances-footnote) ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 欧洲瑞士苏黎世 | `europe-west6-a` `europe-west6-b` `europe-west6-c` |
| `europe-west12` [*](../../index.md#instances-footnote) | 欧洲意大利都灵 | `europe-west12-a` `europe-west12-b` `europe-west12-c` |
| `me-central1` [*](../../index.md#instances-footnote) | 中东卡塔尔多哈 | `me-central1-a` `me-central1-b` `me-central1-c` |
| `me-central2` [*](../../index.md#instances-footnote) | 中东沙特阿拉伯达曼 | `me-central2-a` `me-central2-b` `me-central2-c` |
| `me-west1` [*](../../index.md#instances-footnote) | 中东以色列特拉维夫 | `me-west1-a` `me-west1-b` `me-west1-c` |
| `northamerica-northeast1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 北美洲魁北克省蒙特利尔 | `northamerica-northeast1-a` `northamerica-northeast1-b` `northamerica-northeast1-c` |
| `northamerica-northeast2` [*](../../index.md#instances-footnote) ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 北美洲安大略省多伦多 | `northamerica-northeast2-a` `northamerica-northeast2-b` `northamerica-northeast2-c` |
| `southamerica-east1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 南美洲巴西圣保罗省奥萨斯库 | `southamerica-east1-a` `southamerica-east1-b` `southamerica-east1-c` |
| `us-central1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 北美洲爱荷华州康瑟布拉夫斯 | `us-central1-a` `us-central1-b` `us-central1-c` |
| `us-east1` [*](../../index.md#instances-footnote) | 北美洲南卡罗来纳州蒙克斯科纳 | `us-east1-b` `us-east1-c` `us-east1-d` |
| `us-east4` [*](../../index.md#instances-footnote) | 北美洲弗吉尼亚阿什本 | `us-east4-a` `us-east4-b` `us-east4-c` |
| `us-east5` [*](../../index.md#instances-footnote) | 北美洲俄亥俄州哥伦布 | `us-east5-a` `us-east5-b` `us-east5-c` |
| `us-south1` [*](../../index.md#instances-footnote) ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 北美洲德克萨斯州达拉斯 | `us-south1-a` `us-south1-b` `us-south1-c` |
| `us-west1` ![叶形图标](https://cloud.google.com/sustainability/region-carbon/gleaf.svg?hl=zh-cn) [二氧化碳排放量低](https://cloud.google.com/sustainability/region-carbon?hl=zh-cn#region-picker) | 北美洲俄勒冈州达尔斯 | `us-west1-a` `us-west1-b` `us-west1-c` |
| `us-west2` [*](../../index.md#instances-footnote) | 北美洲加利福尼亚州洛杉矶 | `us-west2-a` `us-west2-b` `us-west2-c` |
| `us-west3` [*](../../index.md#instances-footnote) | 北美洲犹他州盐湖城 | `us-west3-a` `us-west3-b` `us-west3-c` |
| `us-west4` | 北美洲内华达州拉斯维加斯 | `us-west4-a` `us-west4-b` `us-west4-c` |

* 标有星号的区域不支持[使用 Agent Platform Workbench 执行程序运行或安排笔记本](../../notebooks/workbench/instances/schedule-notebook-run-quickstart.md)。

† 标有剑号的区域不支持安排笔记本运行，但支持 Agent Platform Workbench 执行程序的所有其他功能。

## 区域注意事项

以下部分介绍了 Agent Platform 中加速器、机器类型和存储资源的区域要求和注意事项。

### 使用加速器

加速器按区域提供。下表列出了每个区域可用的加速器。

您可以按位置或 GPU 模型搜索，也可以同时使用两者。

作为最佳实践，请考虑仅使用在多个可用区中可用的 GPU 加速器类型。这样，如果发生可用区级服务中断，加速器的工作负载将尝试进行故障切换（如果容量允许）。

> **注意：**NVIDIA P100 GPU 将于 2026 年 9 月 15 日停止提供支持。如需了解详情，请参阅 [NVIDIA P100 停止提供支持](https://docs.cloud.google.com/compute/docs/eol/p100-eos?hl=zh-cn)。

亚太地区
欧洲
北美洲
南美洲

A100 40GB
A100 80GB
B200
GB200
RTX PRO 6000
H100
H100 Mega
H200
L4
P4
P100
T4
TPU v2
TPU v2 Pod
TPU v3
TPU v3 Pod
TPU v5e
TPU v6e
TPU7x
V100

| 区域 | 位置 | 加速器 |
| --- | --- | --- |
| `asia-east1` | 亚太地区台湾彰化 | L4†、P100、T4、TPU v2*、V100、H100 Mega* |
| `asia-east2` | 亚太地区香港 | T4 |
| `asia-northeast1` | 亚太地区日本东京 | A100 40GB†、H100、H100 Mega、B200*、L4†、T4、TPU v6e |
| `asia-northeast3` | 亚太地区韩国首尔 | A100 40GB、H100、L4、T4 |
| `asia-south1` | 亚太地区印度孟买 | H100、L4、T4、H200 |
| `asia-south2` | 亚太地区印度德里 | H200、RTX PRO 6000 |
| `asia-southeast1` | 亚太地区新加坡裕廊西 | A100 40GB、A100 80GB、B200、H100、H100 Mega、L4、P4、T4、RTX PRO 6000 |
| `asia-southeast2` | 亚太地区印度尼西亚雅加达 | T4 |
| `australia-southeast1` | 亚太地区澳大利亚悉尼 | H100 Mega、P4、T4 |
| `europe-central2` | 欧洲波兰华沙 | T4† |
| `europe-north1` | 欧洲芬兰哈米纳 | H100 Mega* |
| `europe-west1` | 欧洲比利时圣吉斯兰 | H100†、H100 Mega、H200、L4†、P100、T4 |
| `europe-west2` | 欧洲英国伦敦 | H100†、L4、T4 |
| `europe-west3` | 欧洲德国法兰克福 | H100、H100 Mega*、L4†、T4 |
| `europe-west4` | 欧洲荷兰埃姆斯哈文 | A100 40GB、A100 80GB、H100、H100 Mega、H200、B200*、L4、P4、T4、V100、P100*、RTX PRO 6000、TPU v2*、TPU v2 Pod*、TPU v3*、TPU v3 Pod*、TPU v5e†、TPU v6e |
| `europe-west6` | 欧洲瑞士苏黎世 | L4† |
| `me-central2` | 中东沙特阿拉伯达曼 | L4 |
| `me-west1` | 中东以色列特拉维夫 | A100 40GB、A100 80GB†、T4† |
| `northamerica-northeast1` | 北美洲魁北克省蒙特利尔 | P4、T4 |
| `northamerica-northeast2` | 北美洲安大略省多伦多 | H100、L4 |
| `southamerica-east1` | 南美洲巴西圣保罗省奥萨斯库 | T4 |
| `southamerica-west1` | 南美洲巴西圣保罗省奥萨斯库 | T4†、TPU v6e* |
| `us-central1` | 北美洲爱荷华州康瑟布拉夫斯 | A100 40GB、A100 80GB、B200、H100、H100 Mega、GB200、H200、L4、P4、P100、T4、RTX PRO 6000、TPU v2*、TPU v2 Pod*、TPU v3*、TPU v5e*、TPU v6e、TPU7x、V100 |
| `us-east1` | 北美洲南卡罗来纳州蒙克斯科纳 | A100 40GB*、B200*、L4、P100、T4、RTX PRO 6000、TPU v5e*、TPU v6e+、V100 |
| `us-east4` | 北美洲弗吉尼亚阿什本 | A100 80GB、H100、H100 Mega、H200、B200*、GB200*、L4、P4、T4、RTX PRO 6000 |
| `us-east5` | 北美洲俄亥俄州哥伦布 | A100 80GB、H100、H100 Mega、H200*、TPU v6e |
| `us-south1` | 北美洲德克萨斯州达拉斯 | TPU v5e†、TPU v6e*、B200*、H200 |
| `us-west1` | 北美洲俄勒冈州达尔斯 | H100 Mega、H200、L4、P100、T4、H100、TPU v5e、V100 |
| `us-west2` | 北美洲加利福尼亚州洛杉矶 | P4、T4、B200 |
| `us-west3` | 北美洲犹他州盐湖城 | A100 40GB、B200* |
| `us-west4` | 北美洲内华达州拉斯维加斯 | A100 40GB*、H100、H100 Mega、L4†、T4、TPU v5e |

* 指定的加速器不可用于[处理批量推理或在线推理](../predictions/configure-compute.md)。

+ 指定的加速器仅在许可清单的基础上可用于[处理批量推理或在线推理](../predictions/configure-compute.md)。

† 指定的加速器不可用于[训练](../training/configure-compute.md)。

如果作业使用多种类型的 GPU，它们必须在您所在区域中的同一个可用区可用。例如，您无法使用 NVIDIA Tesla P4 GPU、NVIDIA Tesla T4 GPU 和 NVIDIA Tesla P100 GPU 在 `australia-southeast1` 中运行作业。虽然 `australia-southeast1` 中提供所有这些 GPU 以用于作业，但该区域中没有一个可用区能提供全部三种类型的 GPU。如需详细了解 GPU 的可用可用区，请参阅 [GPU 位置](https://docs.cloud.google.com/compute/docs/regions-zones/gpu-regions-zones?hl=zh-cn)。

### 机器类型要求

在 `me-west1` 区域中，只有与 NVIDIA Tesla T4 GPU 加速器结合使用时，N1 系列机器类型才支持在线预测和自定义预测。不支持在 `me-west1` 中部署仅 CPU 的 N1 机器类型。

### BigQuery 位置要求

如果将 BigQuery 表用作托管式表格数据集或表格推理数据的来源，则此表必须符合以下位置要求：

### 美洲

- BigQuery 表可以是多区域（例如 `US`）或单区域（例如 `us-central1`）。
- BigQuery 视图必须为单区域（例如 `us-central1`）。
- 如果表或视图所在项目与运行 Agent Platform 作业的项目不同，请确保 Agent Platform 具有[正确的角色](access-control.md#bq-roles)。

### 欧洲

- BigQuery 表和视图必须为单区域（例如 `europe-west4`）。
- 位置：Agent Platform 作业运行所在的区域（例如 `europe-west4`）。
- 如果表或视图所在项目与运行 Agent Platform 作业的项目不同，请确保 Agent Platform 具有[正确的角色](access-control.md#bq-roles)。

### Cloud Storage 存储桶要求

某些 Agent Platform 任务（例如导入数据）使用 [Cloud Storage 存储桶](https://docs.cloud.google.com/storage/docs/creating-buckets?hl=zh-cn)。

- 为获得最佳性能，我们建议您在创建与智能体平台搭配使用的 Cloud Storage 存储桶时使用以下设置：

  对于 Agent Platform 训练作业，存储桶必须是区域性的。

  - 位置类型：[`Region`](https://docs.cloud.google.com/storage/docs/locations?hl=zh-cn)。
  - 位置：在其中使用 Agent Platform 的区域：例如 `us-central1`、`europe-west4` 或 `asia-east1`。
  - 存储类别：[`Standard`](https://docs.cloud.google.com/storage/docs/storage-classes?hl=zh-cn)。

- 如果存储桶所在项目与运行 Agent Platform 作业的项目不同，请确保 Agent Platform 具有[正确的角色](access-control.md#storage-roles)。

## 限制资源位置

组织政策管理员可通过[创建资源位置限制条件](https://docs.cloud.google.com/resource-manager/docs/organization-policy/defining-locations?hl=zh-cn)来限制可使用 Agent Platform 的区域。了解[资源位置限制条件如何应用于 Agent Platform](https://docs.cloud.google.com/resource-manager/docs/organization-policy/defining-locations-supported-services?hl=zh-cn#ai-platform-unified)

## 后续步骤

- 了解 [Google Cloud 区域](https://docs.cloud.google.com/docs/geography-and-regions?hl=zh-cn)。
- 了解 Google 及合作伙伴模型以及生成式 AI 功能的[部署和端点](../../resources/locations.md)。
- 了解[代理支持的位置](../../resources/agent-locations.md)。
