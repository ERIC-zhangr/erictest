---
title: "将模型导入 Gemini Enterprise Agent Platform"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model?hl=zh-cn
---

本指南介绍如何将模型导入 Gemini Enterprise Agent Platform Model Registry。导入模型后，它会显示在 Model Registry 中。在 Model Registry 中，您可以将导入的模型部署到端点并运行推理。

## 所需的角色

如需获得导入模型所需的权限，请让您的管理员为您授予项目的 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。

 如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 预构建或自定义容器

导入模型时，您可以将其与一个容器相关联，以便 Agent Platform 运行推理请求。您可以使用 Agent Platform 提供的[预构建容器](../predictions/pre-built-containers.md)，也可以使用您自己构建并推送到 Artifact Registry 的[自定义容器](../predictions/use-custom-container.md)。

如果您的模型符合以下要求，则可以使用预构建容器：

- 在 Python 3.7 或更高版本中训练
- 使用 TensorFlow、PyTorch、scikit-learn 或 XGBoost 训练
- 导出时满足[某个预构建推理容器的框架特定要求](../training/exporting-model-artifacts.md#framework-requirements)

如果要导入您之前[导出](../export/export-model-tabular.md)的表格 AutoML 模型，则必须使用 Agent Platform 提供的特定自定义容器。

否则，请创建新的[自定义容器](../predictions/use-custom-container.md)，或使用 Artifact Registry 中的现有自定义容器。

## 将模型工件上传到 Cloud Storage

您必须将模型制品存储在 Cloud Storage 存储桶中，该存储桶所在区域需要与您使用的区域级端点一致。

如果您的 Cloud Storage 存储桶位于其他 Google Cloud项目中，则需要[授予 Agent Platform 访问权限](../general/access-control.md#different-project)以读取模型制品。

如果您使用的是预构建容器，请确保模型工件的文件名与以下示例完全匹配：

- TensorFlow SavedModel：`saved_model.pb`
- PyTorch：`model.mar`
- scikit-learn：`model.joblib`
- XGBoost：`model.bst` 或 `model.joblib`

详细了解如何[导出模型制品以进行推理](../training/exporting-model-artifacts.md)。

> **警告**： 为避免延迟时间增加，请确保制品存储桶与您使用的端点位于同一区域。

## 使用 Google Cloud 控制台导入模型

如需使用 Google Cloud 控制台导入模型，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Agent Platform **模型**页面。

   [转到“模型”页面](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 点击**导入**。
3. 选择**作为新模型导入**，以导入新模型。
4. 选择**作为新版本导入**，以将模型作为现有模型的一个版本导入。如需详细了解模型版本控制，请参阅[模型版本控制](versioning.md)。
5. **名称和区域**：输入模型的名称。选择同时匹配您的存储桶所在区域和您使用的 Agent Platform 区域级端点的区域。点击**继续**。
6. 如果您展开**高级选项**，则可以选择添加[客户管理的加密密钥](../general/cmek.md)。

根据您使用的容器类型，在下面选择相应的标签。

### 预构建容器

1. 选择**将模型工件导入到新的预构建容器中**。
2. 选择您用于训练模型的**模型框架**和**模型框架版本**。
3. 如果要使用 GPU 执行推理，请将**加速器类型**设置为 **GPU**。

   稍后，您将在[将模型部署到端点](../predictions/deploy-model-console.md)时选择 GPU 类型。
4. 指定包含模型工件的目录的 Cloud Storage 路径。

   例如：`gs://BUCKET_NAME/models/`。
5. 将**预测架构**留空。
6. 若要导入没有 Vertex Explainable AI 设置的模型，请点击**导入**。

   导入完成后，您的模型将显示在**模型**页面上。

   否则，请在**可解释性**标签页中输入可解释性设置，以继续配置模型。详细了解[可解释性设置](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations?hl=zh-cn#import-model-example)。

### 自定义容器

1. 选择**导入现有的自定义容器**。
2. 设置容器映像 URI。
3. 如果[除了容器映像之外，您还提供模型工件](../predictions/custom-container-requirements.md#artifacts)，请指定包含模型工件的目录的 Cloud Storage 路径。

   例如 `gs://BUCKET_NAME/models/`。
4. 为任何其他字段指定值。

   详细了解这些[可选字段](../predictions/use-custom-container.md#create-model)。
5. 若要导入没有 Vertex Explainable AI 设置的模型，请点击**导入**。

   导入完成后，您的模型将显示在**模型**页面上。

   否则，请在**可解释性**标签页中输入可解释性设置，以继续配置模型。详细了解[可解释性设置](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations?hl=zh-cn#import-model-example)。

### AutoML 表格容器

1. 选择**导入现有的自定义容器**。
2. 在**容器映像**字段中，输入 `MULTI_REGION-docker.pkg.dev/vertex-ai/automl-tabular/prediction-server-v1:latest`。

   将 `MULTI_REGION` 替换为 `us`、`europe` 或 `asia`，然后选择要从哪个 Docker 代码库拉取 Docker 映像。每个代码库都提供相同的 Docker 映像，但选择最靠近运行 Docker 的机器的 [Artifact Registry 多区域](https://docs.cloud.google.com/artifact-registry/docs/repo-locations?hl=zh-cn#location-mr)可能会缩短延迟时间。
3. 在**软件包位置**字段中，指定包含模型制品的目录的 Cloud Storage 路径。

   路径类似于以下示例：

   `gs://BUCKET_NAME/models-MODEL_ID/tf-saved-model/TIMESTAMP/`
4. 将其他所有字段留空。
5. 点击**导入**。

   导入完成后，您的模型将显示在**模型**页面上。您可以像使用其他 AutoML 表格模型那样使用此模型，但导入的 AutoML 表格模型不支持 Vertex Explainable AI。

## 以编程方式导入模型

以下示例展示了如何使用各种工具导入模型：

> **警告**：调用 [UploadModel](../../reference/rest/v1/projects.locations.models/upload.md) 或 [DeployModel](../../reference/rest/v1/projects.locations.endpoints/deployModel.md) 的频率不得高于每 2 秒一次。

### gcloud

以下示例使用 [`gcloud ai models upload` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload?hl=zh-cn)：

```bash
gcloud ai models upload \
  --region=LOCATION \
  --display-name=MODEL_NAME \
  --container-image-uri=IMAGE_URI \
  --artifact-uri=PATH_TO_MODEL_ARTIFACT_DIRECTORY
```

替换以下内容：

- `LOCATION_ID`：您在其中使用 Agent Platform 的区域。
- `MODEL_NAME`：`Model` 的显示名称。
- `IMAGE_URI`：用于执行推理的容器映像的 URI。例如 `us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-1:latest`。使用[预构建容器](../predictions/pre-built-containers.md)或[自定义容器](../predictions/use-custom-container.md)。
- `PATH_TO_MODEL_ARTIFACT_DIRECTORY`：Cloud Storage 中包含[模型工件](../training/exporting-model-artifacts.md)的目录的 Cloud Storage URI（以 `gs://` 开头）。

上述示例展示了导入大多数模型需要的所有标志。如果您不使用预构建容器进行推理，则可能需要指定一些额外的[可选标志](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload?hl=zh-cn#OPTIONAL-FLAGS)，以便 Agent Platform 能够使用您自己的容器映像。这些标志以 `--container-` 开头，对应于 `Model` 的 [`containerSpec`](../../reference/rest/v1/projects.locations.models.md#modelcontainerspec) 的字段。

### REST

使用以下代码示例，通过 [`model` 资源的 `upload` 方法](../../reference/rest/v1/projects.locations.models/upload.md)上传模型。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：您在其中使用 Agent Platform 的区域。
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `MODEL_NAME`：`Model` 的显示名称。
- `MODEL_DESCRIPTION`：可选。模型说明。
- `IMAGE_URI`：用于执行推理的容器映像的 URI。例如 `us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-1:latest`。使用[预构建容器](../predictions/pre-built-containers.md)或[自定义容器](../predictions/use-custom-container.md)。
- `PATH_TO_MODEL_ARTIFACT_DIRECTORY`：Cloud Storage 中包含[模型工件](../training/exporting-model-artifacts.md)的目录的 Cloud Storage URI（以 `gs://` 开头）。如果您使用的是自定义容器，此变量和 `artifactUri` 字段为可选字段。
- `labels`：可选。用于组织模型的任何键值对。例如：

  - "env": "prod"
  - "tier": "backend"

- 指定要应用于此训练流水线的任何标签的 `LABEL_NAME` 和 `LABEL_VALUE`。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/models:upload
```

请求 JSON 正文：

```
{
  "model": {
    "displayName": "MODEL_NAME",
    "predictSchemata": {},
    "containerSpec": {
      "imageUri": "IMAGE_URI"
    },
    "artifactUri": "PATH_TO_MODEL_ARTIFACT_DIRECTORY",
    "labels": {
      "LABEL_NAME_1": "LABEL_VALUE_1",
      "LABEL_NAME_2": "LABEL_VALUE_2"
    }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/models:upload"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/models:upload" | Select-Object -Expand Content
```

#### 响应

```
{
"name": "projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UploadModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-11-10T23:44:21.777760Z",
      "updateTime": "2020-11-10T23:44:21.777760Z"
    }
  }
}
```

### Java

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../start/client-libraries.md)中的 Java 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```java
import com.google.api.gax.longrunning.OperationFuture;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.Model;
import com.google.cloud.aiplatform.v1.ModelContainerSpec;
import com.google.cloud.aiplatform.v1.ModelServiceClient;
import com.google.cloud.aiplatform.v1.ModelServiceSettings;
import com.google.cloud.aiplatform.v1.UploadModelOperationMetadata;
import com.google.cloud.aiplatform.v1.UploadModelResponse;
import java.io.IOException;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

public class UploadModelSample {
  public static void main(String[] args)
      throws InterruptedException, ExecutionException, TimeoutException, IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String modelDisplayName = "YOUR_MODEL_DISPLAY_NAME";
    String metadataSchemaUri =
        "gs://google-cloud-aiplatform/schema/trainingjob/definition/custom_task_1.0.0.yaml";
    String imageUri = "YOUR_IMAGE_URI";
    String artifactUri = "gs://your-gcs-bucket/artifact_path";
    uploadModel(project, modelDisplayName, metadataSchemaUri, imageUri, artifactUri);
  }

  static void uploadModel(
      String project,
      String modelDisplayName,
      String metadataSchemaUri,
      String imageUri,
      String artifactUri)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {
    ModelServiceSettings modelServiceSettings =
        ModelServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (ModelServiceClient modelServiceClient = ModelServiceClient.create(modelServiceSettings)) {
      String location = "us-central1";
      LocationName locationName = LocationName.of(project, location);

      ModelContainerSpec modelContainerSpec =
          ModelContainerSpec.newBuilder().setImageUri(imageUri).build();

      Model model =
          Model.newBuilder()
              .setDisplayName(modelDisplayName)
              .setMetadataSchemaUri(metadataSchemaUri)
              .setArtifactUri(artifactUri)
              .setContainerSpec(modelContainerSpec)
              .build();

      OperationFuture<UploadModelResponse, UploadModelOperationMetadata> uploadModelResponseFuture =
          modelServiceClient.uploadModelAsync(locationName, model);
      System.out.format(
          "Operation name: %s\n", uploadModelResponseFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      UploadModelResponse uploadModelResponse = uploadModelResponseFuture.get(5, TimeUnit.MINUTES);

      System.out.println("Upload Model Response");
      System.out.format("Model: %s\n", uploadModelResponse.getModel());
    }
  }
}
```

### Node.js

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../start/client-libraries.md)中的 Node.js 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 */

// const modelDisplayName = 'YOUR_MODEL_DISPLAY_NAME';
// const metadataSchemaUri = 'YOUR_METADATA_SCHEMA_URI';
// const imageUri = 'YOUR_IMAGE_URI';
// const artifactUri = 'YOUR_ARTIFACT_URI';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Model Service Client library
const {ModelServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const modelServiceClient = new ModelServiceClient(clientOptions);

async function uploadModel() {
  // Configure the parent resources
  const parent = `projects/${project}/locations/${location}`;
  // Configure the model resources
  const model = {
    displayName: modelDisplayName,
    metadataSchemaUri: '',
    artifactUri: artifactUri,
    containerSpec: {
      imageUri: imageUri,
      command: [],
      args: [],
      env: [],
      ports: [],
      predictRoute: '',
      healthRoute: '',
    },
  };
  const request = {
    parent,
    model,
  };

  console.log('PARENT AND MODEL');
  console.log(parent, model);
  // Upload Model request
  const [response] = await modelServiceClient.uploadModel(request);
  console.log(`Long running operation : ${response.name}`);

  // Wait for operation to complete
  await response.promise();
  const result = response.result;

  console.log('Upload model response ');
  console.log(`\tModel : ${result.model}`);
}
uploadModel();
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
from typing import Dict, Optional, Sequence

from google.cloud import aiplatform
from google.cloud.aiplatform import explain

def upload_model_sample(
    project: str,
    location: str,
    display_name: str,
    serving_container_image_uri: str,
    artifact_uri: Optional[str] = None,
    serving_container_predict_route: Optional[str] = None,
    serving_container_health_route: Optional[str] = None,
    description: Optional[str] = None,
    serving_container_command: Optional[Sequence[str]] = None,
    serving_container_args: Optional[Sequence[str]] = None,
    serving_container_environment_variables: Optional[Dict[str, str]] = None,
    serving_container_ports: Optional[Sequence[int]] = None,
    instance_schema_uri: Optional[str] = None,
    parameters_schema_uri: Optional[str] = None,
    prediction_schema_uri: Optional[str] = None,
    explanation_metadata: Optional[explain.ExplanationMetadata] = None,
    explanation_parameters: Optional[explain.ExplanationParameters] = None,
    sync: bool = True,
):

    aiplatform.init(project=project, location=location)

    model = aiplatform.Model.upload(
        display_name=display_name,
        artifact_uri=artifact_uri,
        serving_container_image_uri=serving_container_image_uri,
        serving_container_predict_route=serving_container_predict_route,
        serving_container_health_route=serving_container_health_route,
        instance_schema_uri=instance_schema_uri,
        parameters_schema_uri=parameters_schema_uri,
        prediction_schema_uri=prediction_schema_uri,
        description=description,
        serving_container_command=serving_container_command,
        serving_container_args=serving_container_args,
        serving_container_environment_variables=serving_container_environment_variables,
        serving_container_ports=serving_container_ports,
        explanation_metadata=explanation_metadata,
        explanation_parameters=explanation_parameters,
        sync=sync,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    return model
```

如需导入启用了 Vertex Explainable AI 设置的模型，请参阅 [Vertex Explainable AI 模型导入示例](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations?hl=zh-cn#import-model-example)。

### 获取操作状态

某些请求会启动需要一些时间才能完成的长时间运行的操作。这些请求会返回操作名称，您可以使用该名称查看操作状态或取消操作。Agent Platform 提供了辅助方法，可针对长时间运行的操作进行调用。如需了解详情，请参阅[使用长时间运行的操作](../general/long-running-operations.md)。

## 限制

- Model Registry 支持的模型大小上限为 1 TB。

## 后续步骤

- [以程序化方式](../predictions/deploy-model-api.md)或[使用 Google Cloud 控制台](../predictions/deploy-model-console.md)将模型部署到端点。
