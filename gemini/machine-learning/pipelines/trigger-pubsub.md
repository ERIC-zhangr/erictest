---
title: "触发使用 Pub/Sub 的流水线运行"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/trigger-pubsub?hl=zh-cn
---

本页面展示了如何使用[事件驱动型 Cloud Functions 函数](https://docs.cloud.google.com/functions/docs/writing?hl=zh-cn#event-driven_functions)以及 [Cloud Pub/Sub 触发器](https://docs.cloud.google.com/functions/docs/calling/pubsub?hl=zh-cn)来编写、部署和触发流水线运行。请按照以下步骤操作：

1. 使用 Kubeflow Pipelines (KFP) SDK 定义机器学习流水线，并将其编译为 YAML 文件。
2. 将已编译的流水线定义上传到 Cloud Storage 存储桶。
3. 使用 Cloud Run functions 创建、配置和部署由新的或现有的 Pub/Sub 主题触发的函数。

### 定义并编译流水线

使用 Kubeflow Pipelines SDK 构建计划流水线并将其编译为 YAML 文件。

示例 `hello-world-scheduled-pipeline`：

```python
from kfp import compiler
from kfp import dsl

# A simple component that prints and returns a greeting string
@dsl.component
def hello_world(message: str) -> str:
    greeting_str = f'Hello, {message}'
    print(greeting_str)
    return greeting_str

# A simple pipeline that contains a single hello_world task
@dsl.pipeline(
    name='hello-world-scheduled-pipeline')
def hello_world_scheduled_pipeline(greet_name: str):
    hello_world_task = hello_world(greet_name)

# Compile the pipeline and generate a YAML file
compiler.Compiler().compile(pipeline_func=hello_world_scheduled_pipeline,
                            package_path='hello_world_scheduled_pipeline.yaml')
```

### 将已编译的流水线 YAML 上传到 Cloud Storage 存储桶

1. 在 Google Cloud 控制台中打开 Cloud Storage 浏览器。

   [Cloud Storage 浏览器](https://console.cloud.google.com/storage/browser/?hl=zh-cn)
2. 点击您在[配置项目](configure-project.md)时创建的 Cloud Storage 存储分区。
3. 使用现有文件夹或新文件夹，将已编译的流水线 YAML（在此示例中为 `hello_world_scheduled_pipeline.yaml`）上传到所选文件夹。
4. 点击上传的 YAML 文件以访问详细信息。复制 **gsutil URI** 以备后用。

### 创建具有 Pub/Sub 触发器的 Cloud Run 函数

1. 访问控制台中的 Cloud Run functions 页面：

   [前往 Cloud Run functions 页面](https://console.cloud.google.com/functions?hl=zh-cn)
2. 点击**创建函数**按钮。
3. 在**基础知识**部分中，为您的函数命名（例如 `my-scheduled-pipeline-function`）。
4. 在**触发器**部分中，选择 **Cloud Pub/Sub** 作为触发器类型。

   ![创建函数配置选择 pubsub 作为触发器类型映像](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/trigger-type-cloud-pubsub.png?hl=zh-cn)
5. 在**选择 Cloud Pub/Sub 主题**列表中，点击**创建主题**。
6. 在**创建主题**框中，为您的新主题命名（例如 `my-scheduled-pipeline-topic`），然后选择**创建主题**。
7. 将所有其他字段保留为默认值，然后点击**保存**以保存“触发器”部分配置。
8. 将其他所有字段保留为默认值，然后点击**下一步**以继续转到“代码”部分。
9. 在**运行时**下，选择 **Python 3.7**。
10. 在**入口点**中，输入“订阅”（示例代码入口点函数名称）。
11. 在**源代码**下，选择**内嵌编辑器**（如果尚未选择）。
12. 在 `main.py` 文件中，添加以下代码：

    ```python
      import base64
      import json
      from google.cloud import aiplatform

      PROJECT_ID = 'your-project-id'                     # <---CHANGE THIS
      REGION = 'your-region'                             # <---CHANGE THIS
      PIPELINE_ROOT = 'your-cloud-storage-pipeline-root' # <---CHANGE THIS

      def subscribe(event, context):
        """Triggered from a message on a Cloud Pub/Sub topic.
        Args:
              event (dict): Event payload.
              context (google.cloud.functions.Context): Metadata for the event.
        """
        # decode the event payload string
        payload_message = base64.b64decode(event['data']).decode('utf-8')
        # parse payload string into JSON object
        payload_json = json.loads(payload_message)
        # trigger pipeline run with payload
        trigger_pipeline_run(payload_json)

      def trigger_pipeline_run(payload_json):
        """Triggers a pipeline run
        Args:
              payload_json: expected in the following format:
                {
                  "pipeline_spec_uri": "<path-to-your-compiled-pipeline>",
                  "parameter_values": {
                    "greet_name": "<any-greet-string>"
                  }
                }
        """
        pipeline_spec_uri = payload_json['pipeline_spec_uri']
        parameter_values = payload_json['parameter_values']

        # Create a PipelineJob using the compiled pipeline from pipeline_spec_uri
        aiplatform.init(
            project=PROJECT_ID,
            location=REGION,
        )
        job = aiplatform.PipelineJob(
            display_name='hello-world-pipeline-cloud-function-invocation',
            template_path=pipeline_spec_uri,
            pipeline_root=PIPELINE_ROOT,
            enable_caching=False,
            parameter_values=parameter_values
        )

        # Submit the PipelineJob
        job.submit()
    ```

    替换以下内容：

  - `PROJECT_ID`：此流水线运行时所在的 Google Cloud 项目。
  - `REGION`：此流水线运行时所在的区域。
  - `PIPELINE_ROOT`：指定流水线服务账号可以访问的 Cloud Storage URI。流水线运行的工件存储在流水线根目录中。

13. 在 `requirements.txt` 文件中，将内容替换为以下软件包要求：

    ```
    google-api-python-client>=1.7.8,<2
    google-cloud-aiplatform
    ```
14. 点击**部署**以部署该函数。

## 后续步骤

- 详细了解 [Google Cloud Pub/Sub](https://docs.cloud.google.com/pubsub/docs?hl=zh-cn)。
- [直观呈现和分析流水线结果](visualize-pipeline.md)。
- 了解如何[根据 Pub/Sub 事件在 Cloud Run 中创建触发器](https://docs.cloud.google.com/functions/docs/calling/pubsub?hl=zh-cn)。
- 如需查看使用 Pub/Sub 的代码示例，请参阅[Google Cloud 示例浏览器](https://docs.cloud.google.com/docs/samples?p=pubsub&hl=zh-cn)。
