---
title: "为流水线任务配置重试"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-retries?hl=zh-cn
---

您可以通过为该任务配置重试次数来指定流水线任务在失败时是否必须重新运行。您可以设置在任务失败时重试的次数以及后续重试之间的延迟时间。

使用以下代码示例，通过 Kubeflow Pipelines SDK 中的 [`set_retry`](https://kubeflow-pipelines.readthedocs.io/page/source/dsl.html#kfp.dsl.PipelineTask.set_retry) 方法为名为 `train_op` 的流水线任务配置失败政策：

```python
from kfp import dsl

@dsl.pipeline(name='custom-container-pipeline')
def pipeline():
  generate = generate_op()
  train = (
    train_op(
      training_data=generate.outputs['training_data'],
      test_data=generate.outputs['test_data'],
      config_file=generate.outputs['config_file'])
    .set_retry(
      num_retries=NUMBER_OF_RETRIES,
      backoff_duration='BACKOFF_DURATION',
      backoff_factor=BACKOFF_FACTOR,
      backoff_max_duration='BACKOFF_MAX_DURATION'
    )
```

替换以下内容：

- `NUMBER_OF_RETRIES`：在任务失败时重试任务的次数。
- `BACKOFF_DURATION`：可选。任务失败后等待重试的时长。如果您未设置此参数，则默认设置为 `0s`。
- `BACKOFF_FACTOR`：可选。在每次后续重试中，退避时长乘以的系数。如果您未设置此参数，则默认设置为 `2.0`。
- `BACKOFF_MAX_DURATION`：可选。后续重试之间的最大退避时长。如果您未设置此参数，则默认设置为 `3600s`。

> **注意**：您无法将其他流水线任务的输出参数或流水线输入参数作为 set_retry 方法的参数值。在编译流水线时，这些值必须可用。
