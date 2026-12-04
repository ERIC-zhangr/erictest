---
title: "创建训练流水线"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline?hl=zh-cn
---

借助训练流水线，您可以执行自定义机器学习 (ML) 训练，并根据训练输出自动创建 `Model` 资源。

如果您的任务仅涉及运行训练作业和自动创建模型资源，而无需编排完整的工作流，则使用本文档中所述的独立训练流水线可能就足够了。不过，如果您的目标是构建一个涉及多个步骤（例如数据处理、训练、评估、部署或监控）的强大、自动化且可重复的端到端机器学习生命周期，则建议使用 [Gemini Enterprise Agent Platform Pipelines](../pipelines/introduction.md)，因为它是专为工作流编排而设计的。

## 创建流水线之前

在 Agent Platform 上创建训练流水线之前，您需要创建一个 [Python 训练应用](create-python-pre-built-container.md)或[自定义容器](create-custom-container.md)，以定义要在 Agent Platform 上运行的训练代码和依赖项。如果您使用 PyTorch、TensorFlow、scikit-learn 或 XGBoost 创建 Python 训练应用，则可以使用我们的预构建容器来运行您的代码。如果您不确定选择哪个选项，请参阅[训练代码要求](code-requirements.md)了解详情。

## 训练流水线选项

训练流水线封装了训练作业和额外步骤。本指南介绍两种不同的训练流水线：

- 启动 `CustomJob` 并将生成的模型上传到 Agent Platform
- 启动超参数调优作业并将生成的模型上传到 Agent Platform

此外，您还可以在训练流水线中使用托管式数据集。[详细了解如何配置训练流水线配置以使用代管式数据集](../../index.md#managed-dataset)。

### `CustomJob` 包含的内容

创建*自定义作业*时，您需要指定 Agent Platform 运行训练代码所需的设置，包括：

- 用于单节点训练的一个工作器池 ([`WorkerPoolSpec`](../../reference/rest/v1/CustomJobSpec.md#workerpoolspec))，或用于分布式训练的多个工作器池
- 用于配置作业调度的可选设置 ([`Scheduling`](../../reference/rest/v1/CustomJobSpec.md#scheduling))、[为训练代码设置特定的环境变量](code-requirements.md#environment-variables)、[使用自定义服务账号](../general/custom-service-account.md)和[使用 VPC 网络对等互连](../general/vpc-peering.md)

在工作器池中，您可以指定以下设置：

- [机器类型和加速器](configure-compute.md)
- [工作器池运行的训练代码的配置](configure-container-settings.md)：Python 训练应用 ([`PythonPackageSpec`](../../reference/rest/v1/CustomJobSpec.md#pythonpackagespec)) 或自定义容器 ([`ContainerSpec`](../../reference/rest/v1/CustomJobSpec.md#containerspec))

如果您要在 Vertex AI Training 流水线之外创建独立的自定义作业，请参阅[自定义作业指南](create-custom-job.md)。

### 配置流水线以使用代管式数据集

在训练流水线中，您可以将无服务器训练作业或超参数调节作业配置为使用托管式数据集。通过代管式数据集，您可以使用训练应用和模型管理数据集。

如需在训练流水线中使用代管式数据集，请执行以下操作：

1. [创建数据集](../datasets/overview.md)。
2. 更新训练应用以使用代管式数据集。如需了解详情，请参阅[代理平台如何将数据集传递给训练应用](using-managed-datasets.md)。
3. 在创建训练流水线时指定代管式数据集。例如，如果您使用 REST API 创建训练流水线，请在 `inputDataConfig` 部分中指定数据集设置。

   您必须在创建数据集的区域中创建训练流水线。

如需了解详情，请参阅 [`TrainingPipeline`](../../reference/rest/v1/projects.locations.trainingPipelines.md) 的API 参考文档。

### 配置分布式训练

在训练流水线中，您可以通过指定多个工作器池来配置用于分布式训练的无服务器训练作业或超参数调节作业。

此页面上的所有示例均为使用一个工作器池的单副本训练作业。要修改它们以进行分布式训练，请执行以下操作：

- 使用第一个工作器池配置主副本，并将副本计数设置为 1。
- 添加更多工作器池来配置工作器副本、参数服务器副本或评估器副本（如果您的机器学习框架支持分布式训练的这些额外集群任务）。

详细了解如何[使用分布式训练](distributed-training.md)。

## 自定义作业和模型上传

此训练流水线封装了一个自定义作业以及额外的便捷步骤，可以更轻松地在训练后将模型部署到 Agent Platform。此训练流水线执行两个主要任务：

1. 训练流水线会创建一个 `CustomJob` 资源。自定义作业使用您指定的计算资源运行训练应用。
2. 自定义作业完成后，训练流水线会在您为 Cloud Storage 存储桶指定的输出目录中查找训练应用创建的模型工件。训练流水线使用这些工件来创建模型资源，帮助您为[模型部署](../predictions/deploy-model-api.md)做好准备。

您可以通过两种方式设置模型工件的位置：

- 如果您为训练作业设置了 [`baseOutputDirectory`](../../reference/rest/Shared.Types/CustomJobSpec.md#FIELDS.base_output_directory)，请确保训练代码使用 Agent Platform 设置的 [`$AIP_MODEL_DIR` 环境变量](code-requirements.md#environment-variables)将模型工件保存到该位置。训练作业完成后，Agent Platform 会在 `gs://BASE_OUTPUT_DIRECTORY/model` 中搜索生成的模型工件。

  > **注意**：如果您使用的是 Agent Platform SDK for Python，则可以省略 `base_output_dir` 属性。在这种情况下，Gemini Enterprise Agent Platform 会将模型工件输出到暂存目录中带有时间戳的目录。如需了解详情，请参阅：
  >
  >
  > - [`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob?hl=zh-cn)
  > - [`CustomContainerTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob?hl=zh-cn#google_cloud_aiplatform_CustomContainerTrainingJob_run)
  > - [`CustomPythonPackageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob?hl=zh-cn#google_cloud_aiplatform_CustomPythonPackageTrainingJob_run)
- 如果您设置了 [`modelToUpload.artifactUri` 字段](../../reference/rest/v1/projects.locations.models.md#Model.FIELDS.artifact_uri)，训练流水线会从该 URI 上传模型工件。如果您未设置 [`baseOutputDirectory`](../../reference/rest/Shared.Types/CustomJobSpec.md#FIELDS.base_output_directory)，则必须设置此字段。

如果您同时指定 `baseOutputDirectory` 和 `modelToUpload.artifactUri`，Agent Platform 会使用 `modelToUpload.artifactUri`。

要创建此类训练流水线，请执行以下操作：

### 控制台

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**训练流水线**页面。

   [转到“训练流水线”](https://console.cloud.google.com/agent-platform/training/training-pipelines?hl=zh-cn)
2. 点击 **add_box 创建**以打开**训练新模型**窗格。
3. 在**训练方法**步骤中，指定以下设置：

   点击**继续**。

  1. 如果您要[使用代管式数据集进行训练](../../index.md#managed-dataset)，请指定**数据集**和**注释集**。

     否则，在**数据集**下拉列表中，选择**无代管式数据集**。
  2. 选择**自定义训练（高级）**。

4. 在**模型详情**步骤中，选择**训练新模型**或**训练新版本**。如果您选择训练新模型，请为模型输入一个名称 `MODEL_NAME`。点击**继续**。
5. 在**训练容器**步骤中，指定以下设置：

   点击**继续**。

  1. 选择[要使用**预构建容器**还是**自定义容器**](custom-training-methods.md#pre-built-custom)进行训练。
  2. 根据您的选择，执行以下相应操作：

    - 如果要使用预构建容器进行训练，请向 Agent Platform 提供使用您上传到 Cloud Storage 的训练软件包所需的信息：

      1. 使用**模型框架**和**模型框架版本**下拉列表指定要使用的[预构建容器](pre-built-containers.md)。
      2. 在**软件包位置**字段中，指定[您创建并上传的 Python 训练应用](create-python-pre-built-container.md)的 Cloud Storage URI。此文件通常以 `.tar.gz` 结尾。
      3. 在 **Python 模块**字段中，输入[训练应用的入口点的模块名称](create-python-pre-built-container.md#python-modules)。

    - 如果要使用[自定义容器进行训练](create-custom-container.md)，请在**容器映像**字段中指定容器映像的 Artifact Registry 或 Docker Hub URI。

  3. 在 **Model output directory** 字段中，指定您有权访问的存储桶中的目录的 Cloud Storage URI。目录不需要已经存在。

     此值会在 [`baseOutputDirectory` API 字段](../../reference/rest/Shared.Types/CustomJobSpec.md#FIELDS.base_output_directory)中传递给 Agent Platform，该字段设置[训练应用在其运行时可以访问的几个环境变量](code-requirements.md#environment-variables)。

     训练结束时，Agent Platform 会在此 URI 的子目录中查找[模型工件](exporting-model-artifacts.md)，以便创建 `Model`。（此子目录可作为 `AIP_MODEL_DIR` 环境变量提供给训练代码。）

     如果您不使用超参数调节，Agent Platform 会在 `BASE_OUTPUT_DIRECTORY/model/` 中查找模型工件。
  4. **可选**：在**参数**字段中，您可以指定 Agent Platform 开始运行训练代码时使用的参数。所有参数的总长度上限为 10 万个字符。这些参数的行为因您使用的容器类型而异：

    - 如果您使用的是预构建容器，Agent Platform 会将参数作为命令行标志传递给 **Python 模块**。
    - 如果您使用的是自定义容器，则 Agent Platform 会[使用参数替换容器的 `CMD` 指令](configure-container-settings.md#configure)。

6. 在**超参数调节**步骤中，确保未选中**启用超参数调节**复选框。点击**继续**。
7. 在**计算和价格**步骤中，指定以下设置：

   点击**继续**。

  1. 在**区域**下拉列表中，选择一个[支持自定义训练的区域](../general/locations.md)。
  2. 在**工作器池 0** 部分中，指定用于训练的[计算资源](configure-compute.md)。

     如果指定加速器，请[确保所选加速器类型在所选区域可用](../general/locations.md#region_considerations)。

     如果您要执行[分布式训练](distributed-training.md)，则点击 **Add more worker pools**，并为您需要的每个额外工作器池指定一组额外的计算资源。

8. 在**预测容器**步骤中，指定以下设置：

  1. 选择[要使用**预构建容器**还是**自定义容器**](../model-registry/import-model.md#container-type)通过经过训练的模型进行预测。
  2. 根据您的选择，执行以下相应操作：

    - 如果您要使用预构建容器来进行预测，则使用**模型框架**、**模型框架版本**和**加速器类型**字段来选择要用来进行预测的[预构建预测容器](../predictions/pre-built-containers.md)。

      将**模型框架**和**模型框架版本**与用于训练的机器学习框架匹配。如果您希望稍后[使用 GPU 进行在线预测或批量预测](../predictions/configure-compute.md)，请仅指定**加速器类型**。
    - 如果您要使用自定义容器来执行预测，请执行以下操作：

      1. 在**容器映像**字段中，指定[容器映像的 Artifact Registry URI](../predictions/custom-container-requirements.md#publishing)。
      2. 或者，您可以指定**命令**来[替换容器的 `ENTRYPOINT` 指令](../predictions/use-custom-container.md#create-model)。

  3. **模型目录** (Model directory) 字段包含您之前在**训练容器**步骤的 **Model output directory** 字段中设置的值。更改这两个字段具有相同的效果。如需详细了解此字段，请参阅[之前的说明](../../index.md#model-output-directory-False)。
  4. 将**预测架构**部分中的字段留空。

9. 点击**开始训练**以启动无服务器训练流水线。

### REST

通过以下代码示例使用 [`trainingPipeline` 资源的 `create` 方法](../../reference/rest/v1/projects.locations.trainingPipelines/create.md)创建训练流水线。

**注意：**如果要设置此流水线以创建新模型版本，则可以选择在 `trainingPipeline` 字段中添加 `PARENT_MODEL`。

如需了解详情，请参阅[使用 Gemini Enterprise Agent Platform Model Registry 进行模型版本控制](../model-registry/versioning.md)。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：运行训练代码并存储 `Model` 的区域。
- `PROJECT_ID`：您的项目 ID。
- `TRAINING_PIPELINE_NAME`：必填。trainingPipeline 的显示名称。
- 如果训练应用使用 Agent Platform 数据集，请指定以下内容：

  - `DATASET_ID`：数据集的 ID。
  - `ANNOTATIONS_FILTER`：根据您指定的注释过滤数据集。
  - `ANNOTATION_SCHEMA_URI`：根据指定的注释架构 URI 过滤数据集。
  - 使用以下任一选项来指定数据项拆分为训练集、验证集和测试集的方式。

    - 如需根据定义每个集合大小的比例来拆分数据集，请指定以下内容：

      - `TRAINING_FRACTION`：用于训练模型的数据集比例。
      - `VALIDATION_FRACTION`：用于验证模型的数据集比例。
      - `TEST_FRACTION`：用于评估模型的数据集比例。

    - 如需根据过滤条件拆分数据集，请指定以下内容：

      - `TRAINING_FILTER`：将数据集过滤为用于训练模型的数据项。
      - `VALIDATION_FILTER`：将数据集过滤为用于验证模型的数据项。
      - `TEST_FILTER`：将数据集过滤为用于评估模型的数据项。

    - 如需使用预定义的拆分，请指定以下内容：

      - `PREDEFINED_SPLIT_KEY`：用于拆分数据集的列的名称。此列中可接受的值包括“training”“validation”和“test”。

    - 如需根据数据项的时间戳拆分数据集，请指定以下内容：

      - `TIMESTAMP_TRAINING_FRACTION`：用于训练模型的数据集比例。
      - `TIMESTAMP_VALIDATION_FRACTION`：用于验证模型的数据集比例。
      - `TIMESTAMP_TEST_FRACTION`：用于评估模型的数据集比例。
      - `TIMESTAMP_SPLIT_KEY`：用于拆分数据集的时间戳列的名称。

  - `OUTPUT_URI_PREFIX`：Agent Platform 在训练数据集被拆分为训练集、验证集和测试集后将其导出的目标 Cloud Storage 位置。

- 定义自定义训练作业：

  - `MACHINE_TYPE`：机器类型。请参阅[可用于训练的机器类型](configure-compute.md)。
  - `ACCELERATOR_TYPE`：（可选）要附加到每个试验的加速器类型。
  - `ACCELERATOR_COUNT`：（可选）要附加到每个试验的加速器数量。
  - `REPLICA_COUNT`：每次试验要使用的工作器副本数。
  - 如果训练应用在自定义容器中运行，请指定以下内容：

    - `CUSTOM_CONTAINER_IMAGE_URI`：要在每个工作器副本上运行的容器映像的 Artifact Registry 或 Docker Hub URI。
    - `CUSTOM_CONTAINER_COMMAND`：（可选）启动容器时要调用的命令。此命令会替换容器的默认入口点。
    - `CUSTOM_CONTAINER_ARGS`：（可选）启动容器时要传递的参数。 所有参数的总长度上限为 10 万个字符。

  - 如果训练应用是在预构建容器中运行的 Python 软件包，请指定以下内容：

    - `PYTHON_PACKAGE_EXECUTOR_IMAGE_URI`：运行提供的 Python 软件包的容器映像的 URI。请参阅[可用于训练的预构建容器](pre-built-containers.md)。
    - `PYTHON_PACKAGE_URIS`：Python 软件包文件的 Cloud Storage 位置，这些文件是训练程序及其从属软件包。软件包 URI 的数量上限为 100。
    - `PYTHON_MODULE`：安装软件包后要运行的 Python 模块名称。
    - `PYTHON_PACKAGE_ARGS`：（可选）要传递给 Python 模块的命令行参数。所有参数的总长度上限为 10 万个字符。

  - `TIMEOUT`：（可选）作业的最长运行时间。

- `MODEL_NAME`：TrainingPipeline 上传（创建）的模型的显示名称。
- `MODEL_DESCRIPTION`：模型的说明。
- `IMAGE_URI`：用于运行预测的容器映像的 URI。例如`us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-1:latest`。使用[预构建容器](../predictions/pre-built-containers.md)或[自定义容器](../predictions/use-custom-container.md)。
- `modelToUpload.labels`：用于组织模型的任何键值对。例如：

  - "env": "prod"
  - "tier": "backend"

- 指定要应用于此训练流水线的任何标签的 `LABEL_NAME` 和 `LABEL_VALUE`。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines
```

请求 JSON 正文：

```
{
  "displayName": "TRAINING_PIPELINE_NAME",
  "inputDataConfig": {
    "datasetId": DATASET_ID,
    "annotationsFilter": ANNOTATIONS_FILTER,
    "annotationSchemaUri": ANNOTATION_SCHEMA_URI,

    // Union field split can be only one of the following:
    "fractionSplit": {
      "trainingFraction": TRAINING_FRACTION,
      "validationFraction": VALIDATION_FRACTION,
      "testFraction": TEST_FRACTION
    },
    "filterSplit": {
      "trainingFilter": TRAINING_FILTER,
      "validationFilter": VALIDATION_FILTER,
      "testFilter": TEST_FILTER
    },
    "predefinedSplit": {
      "key": PREDEFINED_SPLIT_KEY
    },
    "timestampSplit": {
      "trainingFraction": TIMESTAMP_TRAINING_FRACTION,
      "validationFraction": TIMESTAMP_VALIDATION_FRACTION,
      "testFraction": TIMESTAMP_TEST_FRACTION,
      "key": TIMESTAMP_SPLIT_KEY
    }
    // End of list of possible types for union field split.
    "gcsDestination": {
      "outputUriPrefix": OUTPUT_URI_PREFIX
    }
  },
  "trainingTaskDefinition": "gs://google-cloud-aiplatform/schema/trainingjob/definition/custom_task_1.0.0.yaml",
  "trainingTaskInputs": {
    "workerPoolSpecs": [
        {
          "machineSpec": {
            "machineType": MACHINE_TYPE,
            "acceleratorType": ACCELERATOR_TYPE,
            "acceleratorCount": ACCELERATOR_COUNT
          },
          "replicaCount": REPLICA_COUNT,

          // Union field task can be only one of the following:
          "containerSpec": {
            "imageUri": CUSTOM_CONTAINER_IMAGE_URI,
            "command": [
              CUSTOM_CONTAINER_COMMAND
            ],
            "args": [
              CUSTOM_CONTAINER_ARGS
            ]
          },
          "pythonPackageSpec": {
            "executorImageUri": PYTHON_PACKAGE_EXECUTOR_IMAGE_URI,
            "packageUris": [
              PYTHON_PACKAGE_URIS
            ],
            "pythonModule": PYTHON_MODULE,
            "args": [
              PYTHON_PACKAGE_ARGS
            ]
          }
          // End of list of possible types for union field task.
        }
      ],
      "scheduling": {
        "TIMEOUT": TIMEOUT
      }
    }
  },
  "modelToUpload": {
    "displayName": "MODEL_NAME",
    "predictSchemata": {},
    "containerSpec": {
      "imageUri": "IMAGE_URI"
    }
  },
  "labels": {
    LABEL_NAME_1": LABEL_VALUE_1,
    LABEL_NAME_2": LABEL_VALUE_2
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines" | Select-Object -Expand Content
```

响应包含有关规范的信息以及 `TRAININGPIPELINE_ID`。

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines/TRAININGPIPELINE_ID",
  "displayName": "TRAINING_PIPELINE_NAME",
  "input_data_config" {
    "dataset_id": "1234567891011121314"
    "gcs_destination" {
      "output_uri_prefix": "gs://BUCKET_NAME/data/20200915191342"
    }
    "annotation_schema_uri": "gs://google-cloud-aiplatform/schema/dataset/annotation/image_classification_1.0.0.yaml"
  },
  "trainingTaskDefinition": "gs://google-cloud-aiplatform/schema/trainingjob/definition/custom_task_1.0.0.yaml",
  "trainingTaskInputs": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "n1-standard-4"
        },
        "replicaCount": "1",
        "pythonPackageSpec": {
          "executorImageUri": "us-docker.pkg.dev/vertex-ai/training/training-tf-cpu.2-1:latest",
          "packageUris": [
            "gs://BUCKET_NAME/training/hello-custom-training-1.0.tar.gz"
          ],
          "pythonModule": "trainer.task",
          "args": [
            "--model-dir=gs://BUCKET_NAME/output/"
          ]
        }
      }
    ]
  },
  "trainingTaskMetadata": {
    "backingCustomJob": "projects/PROJECT_ID/locations/LOCATION_ID/customJobs/CUSTOM_JOB_ID"
  },
  "modelToUpload": {
    "displayName": "MODEL_NAME",
    "predictSchemata": {},
    "containerSpec": {
      "imageUri": "us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-1:latest"
    }
  },
  "state": "PIPELINE_STATE_PENDING",
  "createTime": "2020-09-15T19:09:54.342080Z",
  "startTime": "2020-09-15T19:13:42.991045Z",
}
```

### Java

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../start/client-libraries.md)中的 Java 设置说明执行操作。

 如需了解详情，请参阅 [Agent Platform Java API 参考文档](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1?hl=zh-cn)。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```java
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.Model;
import com.google.cloud.aiplatform.v1.ModelContainerSpec;
import com.google.cloud.aiplatform.v1.PipelineServiceClient;
import com.google.cloud.aiplatform.v1.PipelineServiceSettings;
import com.google.cloud.aiplatform.v1.TrainingPipeline;
import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;

public class CreateTrainingPipelineCustomJobSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "PROJECT";
    String displayName = "DISPLAY_NAME";
    String modelDisplayName = "MODEL_DISPLAY_NAME";
    String containerImageUri = "CONTAINER_IMAGE_URI";
    String baseOutputDirectoryPrefix = "BASE_OUTPUT_DIRECTORY_PREFIX";
    createTrainingPipelineCustomJobSample(
        project, displayName, modelDisplayName, containerImageUri, baseOutputDirectoryPrefix);
  }

  static void createTrainingPipelineCustomJobSample(
      String project,
      String displayName,
      String modelDisplayName,
      String containerImageUri,
      String baseOutputDirectoryPrefix)
      throws IOException {
    PipelineServiceSettings settings =
        PipelineServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();
    String location = "us-central1";

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (PipelineServiceClient client = PipelineServiceClient.create(settings)) {
      JsonObject jsonMachineSpec = new JsonObject();
      jsonMachineSpec.addProperty("machineType", "n1-standard-4");

      // A working docker image can be found at
      // gs://cloud-samples-data/ai-platform/mnist_tfrecord/custom_job
      // This sample image accepts a set of arguments including model_dir.
      JsonObject jsonContainerSpec = new JsonObject();
      jsonContainerSpec.addProperty("imageUri", containerImageUri);
      JsonArray jsonArgs = new JsonArray();
      jsonArgs.add("--model_dir=$(AIP_MODEL_DIR)");
      jsonContainerSpec.add("args", jsonArgs);

      JsonObject jsonJsonWorkerPoolSpec0 = new JsonObject();
      jsonJsonWorkerPoolSpec0.addProperty("replicaCount", 1);
      jsonJsonWorkerPoolSpec0.add("machineSpec", jsonMachineSpec);
      jsonJsonWorkerPoolSpec0.add("containerSpec", jsonContainerSpec);

      JsonArray jsonWorkerPoolSpecs = new JsonArray();
      jsonWorkerPoolSpecs.add(jsonJsonWorkerPoolSpec0);

      JsonObject jsonBaseOutputDirectory = new JsonObject();
      // The GCS location for outputs must be accessible by the project's AI Platform
      // service account.
      jsonBaseOutputDirectory.addProperty("output_uri_prefix", baseOutputDirectoryPrefix);

      JsonObject jsonTrainingTaskInputs = new JsonObject();
      jsonTrainingTaskInputs.add("workerPoolSpecs", jsonWorkerPoolSpecs);
      jsonTrainingTaskInputs.add("baseOutputDirectory", jsonBaseOutputDirectory);

      Value.Builder trainingTaskInputsBuilder = Value.newBuilder();
      JsonFormat.parser().merge(jsonTrainingTaskInputs.toString(), trainingTaskInputsBuilder);
      Value trainingTaskInputs = trainingTaskInputsBuilder.build();
      String trainingTaskDefinition =
          "gs://google-cloud-aiplatform/schema/trainingjob/definition/custom_task_1.0.0.yaml";
      String imageUri = "gcr.io/cloud-aiplatform/prediction/tf-cpu.1-15:latest";
      ModelContainerSpec containerSpec =
          ModelContainerSpec.newBuilder().setImageUri(imageUri).build();
      Model modelToUpload =
          Model.newBuilder()
              .setDisplayName(modelDisplayName)
              .setContainerSpec(containerSpec)
              .build();
      TrainingPipeline trainingPipeline =
          TrainingPipeline.newBuilder()
              .setDisplayName(displayName)
              .setTrainingTaskDefinition(trainingTaskDefinition)
              .setTrainingTaskInputs(trainingTaskInputs)
              .setModelToUpload(modelToUpload)
              .build();
      LocationName parent = LocationName.of(project, location);
      TrainingPipeline response = client.createTrainingPipeline(parent, trainingPipeline);
      System.out.format("response: %s\n", response);
      System.out.format("Name: %s\n", response.getName());
    }
  }
}
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

以下示例展示了如何使用 [Python 版 Agent Platform SDK](../start/client-libraries.md) 创建无服务器训练流水线。选择要使用[自定义容器](create-custom-container.md)还是[预构建容器](pre-built-containers.md)进行训练：

### 预构建容器

使用 Python 版 Agent Platform SDK 创建在预构建容器中运行 Python 代码的训练流水线时，可以通过以下任一方式提供训练代码：

- 指定 [Cloud Storage 中 Python 源分发软件包的 URI](create-python-pre-built-container.md)。

  （如果不使用 Agent Platform SDK for Python 创建训练流水线时，此选项也可用。）
- 指定本地机器上 Python 脚本的路径。在创建训练流水线之前，Agent Platform SDK for Python 会将脚本打包为源分发并上传到您选择的 Cloud Storage 存储桶。

  （只有使用 Agent Platform SDK for Python 时此选项才可用。）

要查看每个选项的代码示例，请选择相应的标签页：

### 软件包

以下示例使用 [`CustomPythonPackageTrainingJob` 类](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob?hl=zh-cn)。

```python
def create_training_pipeline_custom_package_job_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    python_package_gcs_uri: str,
    python_module_name: str,
    container_uri: str,
    model_serving_container_image_uri: str,
    dataset_id: Optional[str] = None,
    model_display_name: Optional[str] = None,
    args: Optional[List[Union[str, float, int]]] = None,
    replica_count: int = 1,
    machine_type: str = "n1-standard-4",
    accelerator_type: str = "ACCELERATOR_TYPE_UNSPECIFIED",
    accelerator_count: int = 0,
    training_fraction_split: float = 0.8,
    validation_fraction_split: float = 0.1,
    test_fraction_split: float = 0.1,
    sync: bool = True,
    tensorboard_resource_name: Optional[str] = None,
    service_account: Optional[str] = None,
):
    aiplatform.init(project=project, location=location, staging_bucket=staging_bucket)

    job = aiplatform.CustomPythonPackageTrainingJob(
        display_name=display_name,
        python_package_gcs_uri=python_package_gcs_uri,
        python_module_name=python_module_name,
        container_uri=container_uri,
        model_serving_container_image_uri=model_serving_container_image_uri,
    )

    # This example uses an ImageDataset, but you can use another type
    dataset = aiplatform.ImageDataset(dataset_id) if dataset_id else None

    model = job.run(
        dataset=dataset,
        model_display_name=model_display_name,
        args=args,
        replica_count=replica_count,
        machine_type=machine_type,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        training_fraction_split=training_fraction_split,
        validation_fraction_split=validation_fraction_split,
        test_fraction_split=test_fraction_split,
        sync=sync,
        tensorboard=tensorboard_resource_name,
        service_account=service_account,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    print(model.uri)
    return model
```

### 脚本

以下示例使用 [`CustomTrainingJob` 类](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob?hl=zh-cn)。

```python
def create_training_pipeline_custom_job_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    script_path: str,
    container_uri: str,
    model_serving_container_image_uri: str,
    dataset_id: Optional[str] = None,
    model_display_name: Optional[str] = None,
    args: Optional[List[Union[str, float, int]]] = None,
    replica_count: int = 0,
    machine_type: str = "n1-standard-4",
    accelerator_type: str = "ACCELERATOR_TYPE_UNSPECIFIED",
    accelerator_count: int = 0,
    training_fraction_split: float = 0.8,
    validation_fraction_split: float = 0.1,
    test_fraction_split: float = 0.1,
    sync: bool = True,
    tensorboard_resource_name: Optional[str] = None,
    service_account: Optional[str] = None,
):
    aiplatform.init(project=project, location=location, staging_bucket=staging_bucket)

    job = aiplatform.CustomTrainingJob(
        display_name=display_name,
        script_path=script_path,
        container_uri=container_uri,
        model_serving_container_image_uri=model_serving_container_image_uri,
    )

    # This example uses an ImageDataset, but you can use another type
    dataset = aiplatform.ImageDataset(dataset_id) if dataset_id else None

    model = job.run(
        dataset=dataset,
        model_display_name=model_display_name,
        args=args,
        replica_count=replica_count,
        machine_type=machine_type,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        training_fraction_split=training_fraction_split,
        validation_fraction_split=validation_fraction_split,
        test_fraction_split=test_fraction_split,
        sync=sync,
        tensorboard=tensorboard_resource_name,
        service_account=service_account,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    print(model.uri)
    return model
```

### 自定义容器

以下示例使用 [`CustomContainerTrainingJob` 类](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob?hl=zh-cn)。

```python
def create_training_pipeline_custom_container_job_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    container_uri: str,
    model_serving_container_image_uri: str,
    dataset_id: Optional[str] = None,
    model_display_name: Optional[str] = None,
    args: Optional[List[Union[str, float, int]]] = None,
    replica_count: int = 1,
    machine_type: str = "n1-standard-4",
    accelerator_type: str = "ACCELERATOR_TYPE_UNSPECIFIED",
    accelerator_count: int = 0,
    training_fraction_split: float = 0.8,
    validation_fraction_split: float = 0.1,
    test_fraction_split: float = 0.1,
    sync: bool = True,
    tensorboard_resource_name: Optional[str] = None,
    service_account: Optional[str] = None,
):
    aiplatform.init(project=project, location=location, staging_bucket=staging_bucket)

    job = aiplatform.CustomContainerTrainingJob(
        display_name=display_name,
        container_uri=container_uri,
        model_serving_container_image_uri=model_serving_container_image_uri,
    )

    # This example uses an ImageDataset, but you can use another type
    dataset = aiplatform.ImageDataset(dataset_id) if dataset_id else None

    model = job.run(
        dataset=dataset,
        model_display_name=model_display_name,
        args=args,
        replica_count=replica_count,
        machine_type=machine_type,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        training_fraction_split=training_fraction_split,
        validation_fraction_split=validation_fraction_split,
        test_fraction_split=test_fraction_split,
        sync=sync,
        tensorboard=tensorboard_resource_name,
        service_account=service_account,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    print(model.uri)
    return model
```

## 超参数调节作业和模型上传

此训练流水线封装了一个超参数调节作业以及额外的便捷步骤，可以更轻松地在训练后将模型部署到 Agent Platform。此训练流水线执行两个主要任务：

1. 训练流水线会创建一个超参数调节作业资源。超参数调节作业会创建多个试验。每次试验时，自定义作业都会使用您指定的计算资源和超参数运行训练应用。
2. 超参数调节作业完成后，训练流水线会在您为 Cloud Storage 存储桶指定的输出目录 ([`baseOutputDirectory`](../../reference/rest/Shared.Types/CustomJobSpec.md#FIELDS.base_output_directory)) 中查找最佳试验中的模型工件。训练流水线使用这些工件来创建模型资源，帮助您为[模型部署](../predictions/deploy-model-api.md)做好准备。

对于此训练流水线，您必须指定一个 [`baseOutputDirectory`](../../reference/rest/Shared.Types/CustomJobSpec.md#FIELDS.base_output_directory)，Agent Platform 会在其中搜索最佳试验的模型工件。

[超参数调节作业](using-hyperparameter-tuning.md)需要配置额外的设置。详细了解 [`HyperparameterTuningJob`](../../reference/rest/v1/projects.locations.hyperparameterTuningJobs.md) 的设置。

### REST

通过以下代码示例使用 [`trainingPipeline` 资源的 `create` 方法](../../reference/rest/v1/projects.locations.trainingPipelines/create.md)创建训练流水线。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：您的项目的区域。
- `PROJECT_ID`：您的项目 ID。
- `TRAINING_PIPELINE_NAME`：必填。trainingPipeline 的显示名称。
- 如果训练应用使用 Agent Platform 数据集，请指定以下内容：

  - `DATASET_ID`：数据集的 ID。
  - `ANNOTATIONS_FILTER`：根据您指定的注释过滤数据集。
  - `ANNOTATION_SCHEMA_URI`：根据指定的注释架构 URI 过滤数据集。
  - 使用以下任一选项来指定数据项拆分为训练集、验证集和测试集的方式。

    - 如需根据定义每个集合大小的比例来拆分数据集，请指定以下内容：

      - `TRAINING_FRACTION`：用于训练模型的数据集比例。
      - `VALIDATION_FRACTION`：用于验证模型的数据集比例。
      - `TEST_FRACTION`：用于评估模型的数据集比例。

    - 如需根据过滤条件拆分数据集，请指定以下内容：

      - `TRAINING_FILTER`：将数据集过滤为用于训练模型的数据项。
      - `VALIDATION_FILTER`：将数据集过滤为用于验证模型的数据项。
      - `TEST_FILTER`：将数据集过滤为用于评估模型的数据项。

    - 如需使用预定义的拆分，请指定以下内容：

      - `PREDEFINED_SPLIT_KEY`：用于拆分数据集的列的名称。此列中可接受的值包括“training”“validation”和“test”。

    - 如需根据数据项的时间戳拆分数据集，请指定以下内容：

      - `TIMESTAMP_TRAINING_FRACTION`：用于训练模型的数据集比例。
      - `TIMESTAMP_VALIDATION_FRACTION`：用于验证模型的数据集比例。
      - `TIMESTAMP_TEST_FRACTION`：用于评估模型的数据集比例。
      - `TIMESTAMP_SPLIT_KEY`：用于拆分数据集的时间戳列的名称。

  - `OUTPUT_URI_PREFIX`：Agent Platform 在训练数据集被拆分为训练集、验证集和测试集后将其导出的目标 Cloud Storage 位置。

- 指定超参数调节作业：

  - 指定指标：

    - `METRIC_ID`：此指标的名称。
    - `METRIC_GOAL`：此指标的目标。可以是 `MAXIMIZE` 或 `MINIMIZE`。

  - 指定超参数：

    - `PARAMETER_ID`：此超参数的名称。
    - `PARAMETER_SCALE`：（可选）应如何扩缩参数。不对 CATEGORICAL 参数进行设置。可以是 `UNIT_LINEAR_SCALE`、`UNIT_LOG_SCALE`、`UNIT_REVERSE_LOG_SCALE` 或 `SCALE_TYPE_UNSPECIFIED`。
    - 如果此超参数的类型是 DOUBLE，请指定此超参数的最小值 (`DOUBLE_MIN_VALUE`) 和最大值 (`DOUBLE_MAX_VALUE`)。
    - 如果此超参数的类型是 INTEGER，请指定此超参数的最小值 (`INTEGER_MIN_VALUE`) 和最大值 (`INTEGER_MAX_VALUE`)。
    - 如果此超参数的类型是 CATEGORICAL，请以字符串数组的形式指定可接受的值 (`CATEGORICAL_VALUES`)。
    - 如果此超参数的类型是 DISCRETE，请以数字数组的形式指定可接受的值 (`DISCRETE_VALUES`)。

  - `ALGORITHM`：（可选）在此超参数调节作业中使用的搜索算法。可以是 `ALGORITHM_UNSPECIFIED`、`GRID_SEARCH` 或 `RANDOM_SEARCH`。
  - `MAX_TRIAL_COUNT`：此作业中运行的试验数上限。
  - `PARALLEL_TRIAL_COUNT`：可以并行运行的试验数上限。
  - `MAX_FAILED_TRIAL_COUNT`：超参数调节作业失败前允许失败的作业数量。
  - 定义试验自定义训练作业：

    - `MACHINE_TYPE`：机器类型。请参阅[可用于训练的机器类型](configure-compute.md)。
    - `ACCELERATOR_TYPE`：（可选）要附加到每个试验的加速器类型。
    - `ACCELERATOR_COUNT`：（可选）要附加到每个试验的加速器数量。
    - `REPLICA_COUNT`：每次试验要使用的工作器副本数。
    - 如果训练应用在自定义容器中运行，请指定以下内容：

      - `CUSTOM_CONTAINER_IMAGE_URI`：要在每个工作器副本上运行的容器映像的 Artifact Registry 或 Docker Hub URI。
      - `CUSTOM_CONTAINER_COMMAND`：（可选）启动容器时要调用的命令。此命令会替换容器的默认入口点。
      - `CUSTOM_CONTAINER_ARGS`：（可选）启动容器时要传递的参数。

    - 如果训练应用是在预构建容器中运行的 Python 软件包，请指定以下内容：

      - `PYTHON_PACKAGE_EXECUTOR_IMAGE_URI`：运行提供的 Python 软件包的容器映像的 URI。请参阅[可用于训练的预构建容器](pre-built-containers.md)。
      - `PYTHON_PACKAGE_URIS`：Python 软件包文件的 Cloud Storage 位置，这些文件是训练程序及其从属软件包。软件包 URI 的数量上限为 100。
      - `PYTHON_MODULE`：安装软件包后要运行的 Python 模块名称。
      - `PYTHON_PACKAGE_ARGS`：（可选）要传递给 Python 模块的命令行参数。

  - 了解[作业调度选项](../../reference/rest/v1/CustomJobSpec.md#Scheduling)。
  - `TIMEOUT`：（可选）每次试验的最长运行时间。
  - 指定要应用于此超参数调节作业的任何标签的 `LABEL_NAME` 和 `LABEL_VALUE`。

- `MODEL_NAME`：TrainingPipeline 上传（创建）的模型的显示名称。
- `MODEL_DESCRIPTION`：可选。模型说明。
- `PREDICTION_IMAGE_URI`：必填。指定以下两个选项之一：

  - [用于预测的预构建容器](../predictions/pre-built-containers.md)的映像 URI，例如“tf2-cpu.2-1:latest”。
  - 您自己的[用于预测的自定义容器](../predictions/use-custom-container.md)的映像 URI。

- `modelToUpload.labels`：可选。用于组织模型的任何键值对。例如：

  - "env": "prod"
  - "tier": "backend"

- 指定要应用于此训练流水线的任何标签的 `LABEL_NAME` 和 `LABEL_VALUE`。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines
```

请求 JSON 正文：

```
{
  "displayName": "TRAINING_PIPELINE_NAME",
  "inputDataConfig": {
    "datasetId": DATASET_ID,
    "annotationsFilter": ANNOTATIONS_FILTER,
    "annotationSchemaUri": ANNOTATION_SCHEMA_URI,

    // Union field split can be only one of the following:
    "fractionSplit": {
      "trainingFraction": TRAINING_FRACTION,
      "validationFraction": VALIDATION_FRACTION,
      "testFraction": TEST_FRACTION
    },
    "filterSplit": {
      "trainingFilter": TRAINING_FILTER,
      "validationFilter": VALIDATION_FILTER,
      "testFilter": TEST_FILTER
    },
    "predefinedSplit": {
      "key": PREDEFINED_SPLIT_KEY
    },
    "timestampSplit": {
      "trainingFraction": TIMESTAMP_TRAINING_FRACTION,
      "validationFraction": TIMESTAMP_VALIDATION_FRACTION,
      "testFraction": TIMESTAMP_TEST_FRACTION,
      "key": TIMESTAMP_SPLIT_KEY
    }
    // End of list of possible types for union field split.
    "gcsDestination": {
      "outputUriPrefix": OUTPUT_URI_PREFIX
    }
  },
  "trainingTaskDefinition": "gs://google-cloud-aiplatform/schema/trainingjob/definition/hyperparameter_tuning_task_1.0.0.yaml",
  "trainingTaskInputs": {
    "studySpec": {
    "metrics": [
      {
        "metricId": METRIC_ID,
        "goal": METRIC_GOAL
      }
    ],
    "parameters": [
      {
        "parameterId": PARAMETER_ID,
        "scaleType": PARAMETER_SCALE,

        // Union field parameter_value_spec can be only one of the following:
        "doubleValueSpec": {
            "minValue": DOUBLE_MIN_VALUE,
            "maxValue": DOUBLE_MAX_VALUE
        },
        "integerValueSpec": {
            "minValue": INTEGER_MIN_VALUE,
            "maxValue": INTEGER_MAX_VALUE
        },
        "categoricalValueSpec": {
            "values": [
              CATEGORICAL_VALUES
            ]
        },
        "discreteValueSpec": {
            "values": [
              DISCRETE_VALUES
            ]
        }
        // End of list of possible types for union field parameter_value_spec.
      }
    ],
    "ALGORITHM": ALGORITHM
  },
  "maxTrialCount": MAX_TRIAL_COUNT,
  "parallelTrialCount": PARALLEL_TRIAL_COUNT,
  "maxFailedTrialCount": MAX_FAILED_TRIAL_COUNT,
  "trialJobSpec": {
      "workerPoolSpecs": [
        {
          "machineSpec": {
            "machineType": MACHINE_TYPE,
            "acceleratorType": ACCELERATOR_TYPE,
            "acceleratorCount": ACCELERATOR_COUNT
          },
          "replicaCount": REPLICA_COUNT,

          // Union field task can be only one of the following:
          "containerSpec": {
            "imageUri": CUSTOM_CONTAINER_IMAGE_URI,
            "command": [
              CUSTOM_CONTAINER_COMMAND
            ],
            "args": [
              CUSTOM_CONTAINER_ARGS
            ]
          },
          "pythonPackageSpec": {
            "executorImageUri": PYTHON_PACKAGE_EXECUTOR_IMAGE_URI,
            "packageUris": [
              PYTHON_PACKAGE_URIS
            ],
            "pythonModule": PYTHON_MODULE,
            "args": [
              PYTHON_PACKAGE_ARGS
            ]
          }
          // End of list of possible types for union field task.
        }
      ],
      "scheduling": {
        "TIMEOUT": TIMEOUT
      }
    },
    "labels": {
      LABEL_NAME_1": LABEL_VALUE_1,
      LABEL_NAME_2": LABEL_VALUE_2
    }
  },
  "modelToUpload": {
    "displayName": "MODEL_NAME",
    "description": "MODEL_DESCRIPTION",
    "predictSchemata": {},
    "containerSpec": {
      "imageUri": "PREDICTION_IMAGE_URI"
    }
  },
  "labels": {
    LABEL_NAME_1": LABEL_VALUE_1,
    LABEL_NAME_2": LABEL_VALUE_2
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines" | Select-Object -Expand Content
```

响应包含有关规范的信息以及 `TRAININGPIPELINE_ID`。

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines/TRAININGPIPELINE_ID",
  "displayName": "TRAINING_PIPELINE_NAME",
  "input_data_config" {
    "dataset_id": "1234567891011121314"
    "gcs_destination" {
      "output_uri_prefix": "gs://BUCKET_NAME/data/20200915191342"
    }
    "annotation_schema_uri": "gs://google-cloud-aiplatform/schema/dataset/annotation/image_classification_1.0.0.yaml"
  },
  "trainingTaskDefinition": "gs://google-cloud-aiplatform/schema/trainingjob/definition/custom_task_1.0.0.yaml",
  "trainingTaskInputs": {
    "name": "projects/12345/locations/us-central1/hyperparameterTuningJobs/6789",
  "displayName": "myHyperparameterTuningJob",
  "studySpec": {
    "metrics": [
      {
        "metricId": "myMetric",
        "goal": "MINIMIZE"
      }
    ],
    "parameters": [
      {
        "parameterId": "myParameter1",
        "integerValueSpec": {
          "minValue": "1",
          "maxValue": "128"
        },
        "scaleType": "UNIT_LINEAR_SCALE"
      },
      {
        "parameterId": "myParameter2",
        "doubleValueSpec": {
          "minValue": 1e-07,
          "maxValue": 1
        },
        "scaleType": "UNIT_LINEAR_SCALE"
      }
    ],
    "ALGORITHM": "RANDOM_SEARCH"
  },
  "maxTrialCount": 20,
  "parallelTrialCount": 1,
  "trialJobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "n1-standard-4"
        },
        "replicaCount": "1",
        "pythonPackageSpec": {
          "executorImageUri": "us-docker.pkg.dev/vertex-ai/training/training-tf-cpu.2-1:latest",
          "packageUris": [
            "gs://my-bucket/my-training-application/trainer.tar.bz2"
          ],
          "pythonModule": "my-trainer.trainer"
        }
      }
    ]
  },
  "state": "PIPELINE_STATE_PENDING",
  "createTime": "2020-09-15T19:09:54.342080Z",
  "startTime": "2020-09-15T19:13:42.991045Z",
}
```

## 监控训练

如需查看训练日志，请执行以下操作：

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**训练**页面。

   [前往“训练”页面](https://console.cloud.google.com/agent-platform/training-pipelines?hl=zh-cn)
2. 点击作业名称以转到自定义作业页面。
3. 点击**查看日志**。

您还可以[使用交互式 shell](monitor-debug-interactive-shell.md) 在训练作业运行时检查训练容器。

## 查看经过训练的模型

无服务器训练流水线完成后，您可以在 Google Cloud 控制台的 Agent Platform 部分的**模型**页面上找到经过训练的模型。

[转到“模型”页面](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)

## 后续步骤

- 了解如何使用 [Cloud Profiler](tensorboard-profiler.md) 找出训练性能瓶颈，以更快、更低的费用训练模型。
- [将模型部署到端点](../predictions/deploy-model-api.md)。
- 创建[超参数调节作业](using-hyperparameter-tuning.md)。
- 了解如何[根据资源可用性安排无服务器训练作业](schedule-jobs-dws.md)。
