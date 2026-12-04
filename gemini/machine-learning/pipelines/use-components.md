---
title: "使用 Google Cloud 流水线组件"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/use-components?hl=zh-cn
---

使用 Google Cloud 流水线组件 (GCPC) 时，您可以使用以下 Gemini Enterprise Agent Platform 和 Google Cloud 功能来保护您的组件和制品。

## 为组件指定服务账号

使用组件时，您可以选择指定服务账号。
您的组件会启动并以此服务账号的权限执行。
例如，您可以使用以下代码指定 `ModelDeploy` 组件的服务账号：

```python
model_deploy_op = ModelDeployOp(model=training_job_run_op.outputs["model"],
    endpoint=endpoint_op.outputs["endpoint"],
    automatic_resources_min_replica_count=1,
    automatic_resources_max_replica_count=1,
    service_account="SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com")
```

请替换以下内容：

- `SERVICE_ACCOUNT_ID`：服务账号的 ID。
- `PROJECT_ID`：项目的 ID。

详细了解如何[使用自定义服务账号](../general/custom-service-account.md)和[配置服务账号](configure-project.md#service-account)，以与 Gemini Enterprise Agent Platform Pipelines 搭配使用。

## 使用 VPC Service Controls 防止数据渗漏

[VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview?hl=zh-cn) 可帮助您降低 Gemini Enterprise Agent Platform Pipelines 中发生数据渗漏的风险。在您使用 VPC Service Controls 创建服务边界后，系统会自动保护由 Gemini Enterprise Agent Platform Pipelines 和 Google Cloud 流水线组件创建的资源和数据。例如，当您使用 VPC Service Controls 保护您的流水线时，以下工件无法离开服务边界：

- 针对 AutoML 模型训练数据
- 您创建的模型
- 批量预测请求的结果

详细了解[将 VPC Service Controls 与 Gemini Enterprise Agent Platform 搭配使用](../general/vpc-service-controls.md)。

## 设置 VPC 网络对等互连

您可以通过提供额外的参数来配置 Google Cloud 流水线组件，以与虚拟私有云建立对等互连。例如，您可以使用以下代码为 `EndpointCreate` 组件指定 VPC 网络：

```python
endpoint_create_op = EndpointCreateOp(
    project="PROJECT_ID",
    location="REGION",
    display_name="endpoint-display-name",
    network="NETWORK")
```

请替换以下内容：

- `PROJECT_ID`：项目的 ID。
- `REGION`：您使用 Gemini Enterprise Agent Platform 的区域。
- `NETWORK`：VPC 网络，例如 `"projects/12345/global/networks/myVPC"`。

详细了解 [Gemini Enterprise Agent Platform 中的 VPC 网络对等互连](../general/vpc-peering.md)。

## 使用客户管理的加密密钥 (CMEK)

默认情况下， Google Cloud 会使用 Google 管理的加密密钥自动[加密静态数据](https://docs.cloud.google.com/docs/security/encryption/default-encryption?hl=zh-cn)。如果您对保护数据的密钥有特定的合规性或监管要求，则可以将客户管理的加密密钥 (CMEK) 用于资源。在开始使用客户管理的加密密钥之前，请先了解 [CMEK 在 Gemini Enterprise Agent Platform 上的优势](../general/cmek.md#benefits)以及[当前 CMEK 支持的资源](../general/cmek.md#resource-list)。

### 使用 CMEK 配置组件

在 [Cloud Key Management Service](../general/cmek.md#configure-cmek) 中创建密钥环和密钥并授予密钥的 Gemini Enterprise Agent Platform 加密者和解密者权限后，您可以将您的密钥指定为创建参数之一，以创建支持 CMEK 的新组件。例如，您可以使用以下代码为 `ModelBatchPredict` 组件指定密钥：

```python
model_batch_predict_op = ModelBatchPredictOp(project="PROJECT_ID",
    model=model_upload_op.outputs["model"],
    encryption_spec_key_name="projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME")
```

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION_ID`：有效的位置或区域标识符，例如 `us-central1`。
- `KEY_RING_NAME`：CMEK 的密钥环的名称。如需详细了解密钥环，请参阅 [Cloud KMS 资源](https://docs.cloud.google.com/kms/docs/resource-hierarchy?hl=zh-cn#key_rings)。
- `KEY_NAME`：CMEK 密钥名称。

**注意**：对于除 Gemini Enterprise Agent Platform 组件之外的其他 Google Cloud 组件，可能还需要其他权限。例如，BigQuery 组件可能需要[加密和解密权限](https://docs.cloud.google.com/bigquery/docs/customer-managed-encryption?hl=zh-cn#grant_permission)。此外，CMEK 密钥的位置必须与组件的位置相同。比方说，如果 BigQuery 组件从位于[多区域美国位置](https://docs.cloud.google.com/bigquery/docs/locations?hl=zh-cn#multi-regional_locations)的数据集加载数据，则 CMEK 密钥还必须位于多区域美国位置。

## 在组件中使用或生成工件

Google Cloud SDK 定义了一组用作组件输入和输出的[机器学习元数据制品类型](artifact-types.md)。部分 Google Cloud 流水线组件会将这些制品用作输入或将其作为输出生成。

本页面介绍了如何使用和生成这些工件。

### 使用机器学习制品

#### 在组件 YAML 中使用工件

制品的元数据可用作组件的输入。如需准备制品以作为输入使用，您必须提取制品并将其放入组件 YAML 文件中。

比方说，[`ModelUploadOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelUploadOp) 组件会生成可供 [`ModelDeployOp`](https://github.com/kubeflow/pipelines/blob/google-cloud-pipeline-components-0.1.9/components/google-cloud/google_cloud_pipeline_components/aiplatform/endpoint/deploy_model/component.yaml#L137) 组件使用的 `google.VertexModel` 制品。在组件 YAML 文件中使用以下代码，从输入（引用）中检索 Gemini Enterprise Agent Platform `Model` 资源：

```text only
"model": "',"{{$.inputs.artifacts['model'].metadata['resourceName']}}", '"'
```

如需查看制品元数据的完整架构，请参阅 Kubeflow GitHub 代码库中的 [`artifact_types.py` 文件](https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/google_cloud_pipeline_components/types/artifact_types.py)。

#### 在轻量级 Python 组件中使用工件

```python
from kfp.dsl import Artifact, Input

@dsl.component
def classification_model_eval_metrics(
    project: str,
    location: str,  # "us-central1",
    model: Input[Artifact],
) :
   # Consumes the `resourceName` metadata
   model_resource_path = model.metadata["resourceName"]
```

如需查看如何使用 Vertex ML Metadata 工件类型的示例，请参阅[使用表格数据和 Agent Platform AutoML 来训练分类模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/automl_tabular_classification_beans.ipynb)。

### 创建机器学习制品

以下代码示例介绍了如何创建可由 Vertex ML Metadata 制品接受作为输入的 GCPC 组件。

#### 使用导入程序节点

以下示例会创建一个导入程序节点，以向 Vertex ML Metadata 注册新的工件条目。导入程序节点将工件的 URI 和元数据作为原语接受，并将其打包到工件中。

```python
from google_cloud_pipeline_components import v1
from google_cloud_pipeline_components.types import artifact_types
from kfp.components import importer_node
from kfp import dsl

@dsl.pipeline(name=_PIPELINE_NAME)
def pipeline():
  # Using importer and UnmanagedContainerModel artifact for model upload
  # component.
  importer_spec = importer_node.importer(
      artifact_uri='gs://managed-pipeline-gcpc-e2e-test/automl-tabular/model',
      artifact_class=artifact_types.UnmanagedContainerModel,
      metadata={
          'containerSpec': {
              'imageUri':
                  'us-docker.pkg.dev/vertex-ai/automl-tabular/prediction-server:prod'
          }
      })

  # Consuming the UnmanagedContainerModel artifact for the previous step
  model_upload_with_artifact_op = v1.model.ModelUploadOp(
      project=_GCP_PROJECT_ID,
      location=_GCP_REGION,
      display_name=_MODEL_DISPLAY_NAME,
      unmanaged_container_model=importer_spec.outputs['artifact'])
```

#### 使用基于 Python 函数的组件

以下示例介绍了如何直接从 Python 组件输出 Vertex ML Metadata 制品。

```python
from google_cloud_pipeline_components import v1
from kfp.components import importer_node
from kfp import dsl

@dsl.component(
    base_image='python:3.9',
    packages_to_install=['google-cloud-aiplatform'],
)
# Note currently KFP SDK doesn't support outputting artifacts in `google` namespace.
# Use the base type dsl.Artifact instead.
def return_unmanaged_model(model: dsl.Output[dsl.Artifact]):
  model.metadata['containerSpec'] = {
      'imageUri':
          'us-docker.pkg.dev/vertex-ai/automl-tabular/prediction-server:prod'
  }
  model.uri = f'gs://automl-tabular-pipeline/automl-tabular/model'

@dsl.pipeline(name=_PIPELINE_NAME)
def pipeline():

  unmanaged_model_op = return_unmanaged_model()

  # Consuming the UnmanagedContainerModel artifact for the previous step
  model_upload_with_artifact_op = v1.model.ModelUploadOp(
      project=_GCP_PROJECT_ID,
      location=_GCP_REGION,
      display_name=_MODEL_DISPLAY_NAME,
      unmanaged_container_model=unmanaged_model_op.outputs['model'])
```

#### 使用您自己的基于容器的组件

以下示例介绍了如何使用 [`artifact_types.py`](https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/google_cloud_pipeline_components/types/artifact_types.py) 实用程序类从基于容器的组件生成 [`VertexBatchPredictionJob`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/artifact_types.html#google_cloud_pipeline_components.types.artifact_types.VertexBatchPredictionJob) 制品作为输出。

```scdoc
bp_job_artifact = VertexBatchPredictionJob(
    'batchpredictionjob', vertex_uri_prefix + get_job_response.name,
    get_job_response.name, get_job_response.output_info.bigquery_output_table,
    get_job_response.output_info.bigquery_output_dataset,
    get_job_response.output_info.gcs_output_directory)

    output_artifacts = executor_input_json.get('outputs', {}).get('artifacts', {})
    executor_output['artifacts'] = bp_job_artifact.to_executor_output_artifact(output_artifacts[bp_job_artifact.name])
```
