---
title: "为 Gemini Enterprise Agent Platform 无服务器训练配置容器设置"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-container-settings?hl=zh-cn
---

执行 Gemini Enterprise Agent Platform 无服务器训练时，您必须指定希望 Gemini Enterprise Agent Platform 运行的机器学习 (ML) 代码。为此，请为[自定义容器](create-custom-container.md)或[在预构建容器上运行的 Python 训练应用](create-python-pre-built-container.md)配置训练容器设置。

如需确定要使用自定义容器还是预构建容器，请参阅[训练代码要求](code-requirements.md)。

本文档介绍上述两种情况中必须指定的 Agent Platform API 字段。

## 在何处指定容器设置

在 [`WorkerPoolSpec`](../../reference/rest/Shared.Types/CustomJobSpec.md#WorkerPoolSpec) 中指定配置详细信息。根据您执行无服务器训练的方式，请将此 `WorkerPoolSpec` 放入以下某个 API 字段中：

- **如果您要创建一个[`CustomJob`资源](../../reference/rest/v1/projects.locations.customJobs.md)**，在 `CustomJob.jobSpec.workerPoolSpecs` 中指定 `WorkerPoolSpec`。

  如果您使用的是 Google Cloud CLI，则可以在 [`gcloud ai custom-jobs create` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create?hl=zh-cn)上使用 `--worker-pool-spec` 标志或 `--config` 标志来指定工作器池选项。

  详细了解如何[创建 `CustomJob`](create-custom-job.md)。
- **如果您要创建一个[`HyperparameterTuningJob`资源](../../reference/rest/v1/projects.locations.hyperparameterTuningJobs.md)**，在 `HyperparameterTuningJob.trialJobSpec.workerPoolSpecs` 中指定 `WorkerPoolSpec`。

  如果您使用的是 gcloud CLI，则可以使用 [`gcloud ai hpt-tuning-jobs create` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/create?hl=zh-cn)上的 `--config` 标志来指定工作器池选项。

  详细了解如何[创建 `HyperparameterTuningJob`](using-hyperparameter-tuning.md)。
- **如果您要创建一个未进行超参数调节的[`TrainingPipeline`资源](../../reference/rest/v1/projects.locations.trainingPipelines.md)，**在 `TrainingPipeline.trainingTaskInputs.workerPoolSpecs` 中指定 `WorkerPoolSpec`。

  详细了解如何[创建自定义`TrainingPipeline`](create-training-pipeline.md)。
- **如果要使用超参数调节创建 `TrainingPipeline`**，请在 `TrainingPipeline.trainingTaskInputs.trialJobSpec.workerPoolSpecs` 中指定 `WorkerPoolSpec`。

如果您执行[分布式训练](code-requirements.md#distributed)，则可以对每个工作器池使用不同的设置。

## 配置容器设置

根据您使用的是预建容器还是自定义容器，您必须指定 `WorkerPoolSpec` 中的不同字段。请根据具体情况选择标签页：

### 预构建容器

1. 选择支持你计划用于训练的机器学习框架的[预构建容器](pre-built-containers.md)。在 [`pythonPackageSpec.executorImageUri` 字段](../../reference/rest/Shared.Types/CustomJobSpec.md#PythonPackageSpec.FIELDS.executor_image_uri)中指定容器映像的一个 URI。
2. 在 [`pythonPackageSpec.packageUris` 字段](../../reference/rest/Shared.Types/CustomJobSpec.md#PythonPackageSpec.FIELDS.package_uris)中指定 [Python 训练应用](create-python-pre-built-container.md)的 Cloud Storage URI。
3. 在 [`pythonPackageSpec.pythonModule` 字段](../../reference/rest/Shared.Types/CustomJobSpec.md#PythonPackageSpec.FIELDS.python_module)中指定训练应用的入口点模块。
4. （可选）在 [`pythonPackageSpec.args` 字段](../../reference/rest/Shared.Types/CustomJobSpec.md#PythonPackageSpec.FIELDS.args)中指定要传递给训练应用入口点模块的命令行参数列表。

以下示例突出显示了创建 `CustomJob` 时指定这些容器设置的位置：

### 控制台

在 Google Cloud 控制台中，您无法直接创建 `CustomJob`。但是，您可以[创建一个创建 `CustomJob` 的 `TrainingPipeline`](create-custom-job.md#create)。在 Google Cloud 控制台中创建 `TrainingPipeline` 时，您可以在**训练容器**步骤的某些字段中指定预构建容器设置：

- `pythonPackageSpec.executorImageUri`：使用**模型框架**和**模型框架版本**下拉列表。
- `pythonPackageSpec.packageUris`：使用**软件包位置**字段。
- `pythonPackageSpec.pythonModule`：使用 **Python 模块**字段。
- `pythonPackageSpec.args`：使用**参数**字段。

### gcloud

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --python-package-uris=PYTHON_PACKAGE_URIS \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=PYTHON_PACKAGE_EXECUTOR_IMAGE_URI,python-module=PYTHON_MODULE
```

如需了解详情，请参阅 [创建 `CustomJob` 指南](create-custom-job.md)。

### 自定义容器

1. 在 [`containerSpec.imageUri` 字段](../../reference/rest/Shared.Types/ContainerSpec.md#FIELDS.image_uri)中指定[自定义容器](create-custom-container.md)的 Artifact Registry 或 Docker Hub URI。
2. （可选）如果您要替换容器中的 [`ENTRYPOINT`](https://docs.docker.com/engine/reference/builder/#entrypoint) 或 [`CMD`](https://docs.docker.com/engine/reference/builder/#cmd) 说明，请指定 [`containerSpec.command` 或 `containerSpec.args` 字段](../../reference/rest/Shared.Types/ContainerSpec.md)。这些字段按以下规则影响容器的运行方式：

  - **未指定任何一个字段**：容器根据其 `ENTRYPOINT` 指令和 `CMD` 指令（如果存在）运行。请参阅关于 [`CMD` 和 `ENTRYPOINT` 如何交互](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)的 Docker 文档。
  - **仅指定 `containerSpec.command`**：`containerSpec.command` 的值替换容器的 `ENTRYPOINT` 指令，然后容器将据此运行。如果容器具有 `CMD` 指令，则会被忽略。
  - **仅指定 `containerSpec.args`**：`containerSpec.args` 的值替换容器的 `CMD` 指令，容器根据其 `ENTRYPOINT` 指令运行。
  - **同时指定两个字段**：`containerSpec.command` 替换容器 `ENTRYPOINT` 指令并且 `containerSpec.args` 替换 `CMD` 指令，然后容器据此运行。

以下示例突出显示了在创建 `CustomJob` 时指定其中某些容器设置的位置：

### 控制台

在 Google Cloud 控制台中，您无法直接创建 `CustomJob`。但是，您可以[创建一个创建 `CustomJob` 的 `TrainingPipeline`](create-custom-job.md#create)。在 Google Cloud 控制台中创建 `TrainingPipeline` 时，您可以在**训练容器**步骤的某些字段中指定自定义容器设置：

- `containerSpec.imageUri`：使用**容器映像**字段。
- `containerSpec.command`：此 API 字段无法在Google Cloud 控制台中配置。
- `containerSpec.args`：使用**参数**字段。

### gcloud

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI
```

### Java

试用此示例之前，请按照[Agent Platform 快速入门：使用客户端库](../start/client-libraries.md)中的 Java 设置说明进行操作。如需了解详情，请参阅 [Agent Platform Java API 参考文档](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1?hl=zh-cn)。

如需向代理平台进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```java
import com.google.cloud.aiplatform.v1.AcceleratorType;
import com.google.cloud.aiplatform.v1.ContainerSpec;
import com.google.cloud.aiplatform.v1.CustomJob;
import com.google.cloud.aiplatform.v1.CustomJobSpec;
import com.google.cloud.aiplatform.v1.JobServiceClient;
import com.google.cloud.aiplatform.v1.JobServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.MachineSpec;
import com.google.cloud.aiplatform.v1.WorkerPoolSpec;
import java.io.IOException;

// Create a custom job to run machine learning training code in Vertex AI
public class CreateCustomJobSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "PROJECT";
    String displayName = "DISPLAY_NAME";

    // Vertex AI runs your training application in a Docker container image. A Docker container
    // image is a self-contained software package that includes code and all dependencies. Learn
    // more about preparing your training application at
    // https://cloud.google.com/vertex-ai/docs/training/overview#prepare_your_training_application
    String containerImageUri = "CONTAINER_IMAGE_URI";
    createCustomJobSample(project, displayName, containerImageUri);
  }

  static void createCustomJobSample(String project, String displayName, String containerImageUri)
      throws IOException {
    JobServiceSettings settings =
        JobServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();
    String location = "us-central1";

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (JobServiceClient client = JobServiceClient.create(settings)) {
      MachineSpec machineSpec =
          MachineSpec.newBuilder()
              .setMachineType("n1-standard-4")
              .setAcceleratorType(AcceleratorType.NVIDIA_TESLA_T4)
              .setAcceleratorCount(1)
              .build();

      ContainerSpec containerSpec =
          ContainerSpec.newBuilder().setImageUri(containerImageUri).build();

      WorkerPoolSpec workerPoolSpec =
          WorkerPoolSpec.newBuilder()
              .setMachineSpec(machineSpec)
              .setReplicaCount(1)
              .setContainerSpec(containerSpec)
              .build();

      CustomJobSpec customJobSpecJobSpec =
          CustomJobSpec.newBuilder().addWorkerPoolSpecs(workerPoolSpec).build();

      CustomJob customJob =
          CustomJob.newBuilder()
              .setDisplayName(displayName)
              .setJobSpec(customJobSpecJobSpec)
              .build();
      LocationName parent = LocationName.of(project, location);
      CustomJob response = client.createCustomJob(parent, customJob);
      System.out.format("response: %s\n", response);
      System.out.format("Name: %s\n", response.getName());
    }
  }
}
```

### Node.js

试用此示例之前，请按照[Agent Platform 快速入门：使用客户端库](../start/client-libraries.md)中的 Node.js 设置说明进行操作。如需了解详情，请参阅 [Agent Platform Node.js API 参考文档](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest?hl=zh-cn)。

如需向代理平台进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const customJobDisplayName = 'YOUR_CUSTOM_JOB_DISPLAY_NAME';
// const containerImageUri = 'YOUR_CONTAINER_IMAGE_URI';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Job Service Client library
const {JobServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const jobServiceClient = new JobServiceClient(clientOptions);

async function createCustomJob() {
  // Configure the parent resource
  const parent = `projects/${project}/locations/${location}`;
  const customJob = {
    displayName: customJobDisplayName,
    jobSpec: {
      workerPoolSpecs: [
        {
          machineSpec: {
            machineType: 'n1-standard-4',
            acceleratorType: 'NVIDIA_TESLA_T4',
            acceleratorCount: 1,
          },
          replicaCount: 1,
          containerSpec: {
            imageUri: containerImageUri,
            command: [],
            args: [],
          },
        },
      ],
    },
  };
  const request = {parent, customJob};

  // Create custom job request
  const [response] = await jobServiceClient.createCustomJob(request);

  console.log('Create custom job response:\n', JSON.stringify(response));
}
createCustomJob();
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
from google.cloud import aiplatform

def create_custom_job_sample(
    project: str,
    display_name: str,
    container_image_uri: str,
    location: str = "us-central1",
    api_endpoint: str = "us-central1-aiplatform.googleapis.com",
):
    # The AI Platform services require regional API endpoints.
    client_options = {"api_endpoint": api_endpoint}
    # Initialize client that will be used to create and send requests.
    # This client only needs to be created once, and can be reused for multiple requests.
    client = aiplatform.gapic.JobServiceClient(client_options=client_options)
    custom_job = {
        "display_name": display_name,
        "job_spec": {
            "worker_pool_specs": [
                {
                    "machine_spec": {
                        "machine_type": "n1-standard-4",
                        "accelerator_type": aiplatform.gapic.AcceleratorType.NVIDIA_TESLA_K80,
                        "accelerator_count": 1,
                    },
                    "replica_count": 1,
                    "container_spec": {
                        "image_uri": container_image_uri,
                        "command": [],
                        "args": [],
                    },
                }
            ]
        },
    }
    parent = f"projects/{project}/locations/{location}"
    response = client.create_custom_job(parent=parent, custom_job=custom_job)
    print("response:", response)
```

如需了解详情，请参阅 [创建 `CustomJob` 指南](create-custom-job.md)。

## 后续步骤

- 了解如何通过[创建 `CustomJob`](create-custom-job.md) 执行无服务器训练。
