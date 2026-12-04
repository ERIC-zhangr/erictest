---
title: "比较和分析运行作业"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs?hl=zh-cn
---

您可以使用 Agent Platform SDK for Python 查看 Vertex AI Experiments 运行数据并比较运行作业。

- [获取运行作业数据](compare-analyze-runs.md#api-analyze-runs)
- [比较运行](compare-analyze-runs.md#api-compare-runs)

Google Cloud 控制台可以直观呈现与这些运行作业相关的数据。

- [查看实验运行作业数据](compare-analyze-runs.md#view-experiment-run-data)
- [实验运行作业比较](compare-analyze-runs.md#compare-experiment-runs)

## 获取实验运行作业数据

这些示例涉及获取特定实验运行作业的运行作业指标、运行作业参数、运行时系列指标、工件和分类指标。

### 摘要指标

### Python

```python
from typing import Dict, Union

from google.cloud import aiplatform

def get_experiment_run_metrics_sample(
    run_name: str,
    experiment: Union[str, aiplatform.Experiment],
    project: str,
    location: str,
) -> Dict[str, Union[float, int]]:
    experiment_run = aiplatform.ExperimentRun(
        run_name=run_name, experiment=experiment, project=project, location=location
    )

    return experiment_run.get_metrics()
```

- `run_name`：为此会话指定适当的运行名称。
- `experiment`：此实验的名称或实例。如要找到实验列表，您可以在 Google Cloud 控制台的侧边导航栏中选择**实验**。
- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面找到这些信息。
- `location`：请参阅[可用位置列表](../general/locations.md)。

### 参数

### Python

```python
from typing import Dict, Union

from google.cloud import aiplatform

def get_experiment_run_params_sample(
    run_name: str,
    experiment: Union[str, aiplatform.Experiment],
    project: str,
    location: str,
) -> Dict[str, Union[float, int, str]]:
    experiment_run = aiplatform.ExperimentRun(
        run_name=run_name, experiment=experiment, project=project, location=location
    )

    return experiment_run.get_params()
```

- `run_name`：为此会话指定适当的运行名称。
- `experiment`：此实验的名称或实例。如要找到实验列表，您可以在 Google Cloud 控制台的侧边导航栏中选择**实验**。
- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面找到这些信息。
- `location`：请参阅[可用位置列表](../general/locations.md)。

### 时序指标

### Python

```python
from typing import Union

from google.cloud import aiplatform

def get_experiment_run_time_series_metric_data_frame_sample(
    run_name: str,
    experiment: Union[str, aiplatform.Experiment],
    project: str,
    location: str,
) -> "pd.DataFrame":  # noqa: F821
    experiment_run = aiplatform.ExperimentRun(
        run_name=run_name, experiment=experiment, project=project, location=location
    )

    return experiment_run.get_time_series_data_frame()
```

- `run_name`：为此会话指定适当的运行名称。
- `experiment`：此实验的名称或实例。如要找到实验列表，您可以在 Google Cloud 控制台的侧边导航栏中选择**实验**。
- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面找到这些信息。
- `location`：请参阅[可用位置列表](../general/locations.md)。

### 制品

### Python

```python
from typing import List, Union

from google.cloud import aiplatform
from google.cloud.aiplatform.metadata import artifact

def get_experiment_run_artifacts_sample(
    run_name: str,
    experiment: Union[str, aiplatform.Experiment],
    project: str,
    location: str,
) -> List[artifact.Artifact]:
    experiment_run = aiplatform.ExperimentRun(
        run_name=run_name,
        experiment=experiment,
        project=project,
        location=location,
    )

    return experiment_run.get_artifacts()
```

- `run_name`：为此会话指定适当的运行名称。
- `experiment`：此实验的名称或实例。如要找到实验列表，您可以在 Google Cloud 控制台的侧边导航栏中选择**实验**。
- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面找到这些信息。
- `location`：请参阅[可用位置列表](../general/locations.md)。

### 分类指标

### Python

```python
from typing import Dict, List, Union

from google.cloud import aiplatform

def get_experiment_run_classification_metrics_sample(
    run_name: str,
    experiment: Union[str, aiplatform.Experiment],
    project: str,
    location: str,
) -> List[Dict[str, Union[str, List]]]:
    experiment_run = aiplatform.ExperimentRun(
        run_name=run_name, experiment=experiment, project=project, location=location
    )

    return experiment_run.get_classification_metrics()
```

- `run_name`：为此会话指定适当的运行名称。
- `experiment`：此实验的名称或实例。如要找到实验列表，您可以在 Google Cloud 控制台的侧边导航栏中选择**实验**。
- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面找到这些信息。
- `location`：请参阅[可用位置列表](../general/locations.md)。

## 比较运行

使用 Agent Platform SDK for Python，您可以检索与实验关联的数据。实验运行作业的数据会在 DataFrame 中返回。

### 比较运行作业

实验运行作业的数据会在 DataFrame 中返回。

### Python

```python
from google.cloud import aiplatform

def get_experiments_data_frame_sample(
    experiment: str,
    project: str,
    location: str,
):
    aiplatform.init(experiment=experiment, project=project, location=location)

    experiments_df = aiplatform.get_experiment_df()

    return experiments_df
```

- `experiment_name`：提供实验的名称。
            如要找到实验列表，您可以在 Google Cloud 控制台的侧边导航栏中选择**实验**。
- `project`：您可以在 Google Cloud 控制台的[欢迎](https://console.cloud.google.com/welcome?hl=zh-cn)页面中找到这些 ID。
- `location`：请参阅[可用位置列表](../general/locations.md)。

## Google Cloud 控制台

使用 Google Cloud 控制台查看实验运行作业的详细信息，并比较实验运行作业。

### 查看实验运行作业数据

1. 在 Google Cloud 控制台中，前往**实验**页面。

   [前往“实验”页面](https://console.cloud.google.com/agent-platform/experiments?hl=zh-cn)。

           与项目关联的实验列表随即显示。
2. 选择包含要查看的运行作业的实验。

         运行作业、时间序列数据图表以及指标和参数数据表的列表随即显示。请注意，在本例中，选择了三个运行作业，但时间序列数据图表中仅显示两行。
         没有第三行，因为第三次实验运行没有可显示的任何时序数据。

   ![Agent Platform 运行作业列表、时间序列数据以及指标和参数表](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/runs-timeseries-charts-metrics-params.png?hl=zh-cn)
3. 点击运行作业名称以导航到其详情页面。

   ![Agent Platform 实验运行作业导航](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-specific-run-details.png?hl=zh-cn)

   导航栏和时间序列数据图表随即显示。

   ![具有时间序列数据图表的 Agent Platform 导航栏](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-single-run-details.png?hl=zh-cn)
4. 如需查看所选运行作业的指标、参数、工件和详细信息，
   请点击导航栏中的相应按钮。

  - 指标

    ![Agent Platform 实验运行作业指标](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-single-metrics.png?hl=zh-cn)
  - 参数

    ![Agent Platform 实验运行作业参数](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-single-parameters.png?hl=zh-cn)
  - 制品

    ![Agent Platform 实验运行作业工件](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-single-artifacts.png?hl=zh-cn)

              如需查看工件沿袭，请点击**在元数据存储区中打开工件** 链接。与运行相关的沿袭图表随即显示。

    ![Agent Platform 制品沿袭图](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/artifact-lineage-graph.png?hl=zh-cn)
  - 详情

    ![Agent Platform 实验运行作业详情](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-single-details.png?hl=zh-cn)

如需与他人共享数据，请使用与视图关联的网址。例如，共享
与实验关联的实验运行作业列表：

![Agent Platform 共享运行作业列表](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/share-list-of-runs.png?hl=zh-cn)

### 实验运行作业比较

您可以选择运行来在实验内和实验间进行比较。

1. 在 Google Cloud 控制台中，前往**实验**页面。

   [前往“实验”页面](https://console.cloud.google.com/agent-platform/experiments?hl=zh-cn)。

           实验列表随即显示。
2. 选择包含要比较的运行作业的实验。运行作业列表随即显示。

   ![Agent Platform 运行列表](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/list-of-runs.png?hl=zh-cn)
3. 选择要比较的实验运行作业。点击**比较**。

   ![Agent Platform 选择运行](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/select-runs.png?hl=zh-cn)

   默认情况下，系统会显示图表，比较所选实验运行作业的时间序列指标。

   ![Agent Platform 运行图表](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/run-charts.png?hl=zh-cn)
4. 如需从项目中的任何实验添加额外的运行作业，请点击**添加运行作业** 。

   ![Agent Platform 添加运行](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/add-runs.png?hl=zh-cn)

如需与他人共享数据，请使用与视图关联的网址。例如，共享
时间序列指标数据的比较视图：

![Agent Platform 共享数据](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-share-data.png?hl=zh-cn)

请参阅[创建和管理实验运行作业](create-manage-exp-run.md)
，了解如何更新运行作业的状态。

## 后续步骤

- [跟踪执行和工件](track-executions-artifacts.md)
