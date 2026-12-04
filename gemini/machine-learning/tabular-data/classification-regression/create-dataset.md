---
title: "创建用于训练分类和回归模型的数据集"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset?hl=zh-cn
---

本页介绍如何根据表格数据创建 Gemini Enterprise Agent Platform 数据集，以便您可以开始训练分类和回归模型。您可以使用 Google Cloud 控制台或 Agent Platform API 创建数据集。

## 准备工作

在根据表格数据创建 Agent Platform 数据集之前，请先准备数据。有关详情，请参阅：

- [准备用于分类和回归模型的表格训练数据](prepare-data.md)
- [创建表格训练数据的最佳实践](../bp-tabular.md)。

## 创建空数据集并关联准备好的数据

如需创建用于分类或回归的机器学习模型，您必须先有一组用于训练的代表性数据。使用Google Cloud 控制台或 API 将准备好的数据关联到数据集中。关联数据后，您可以修改数据并开始模型训练。

### Google Cloud 控制台

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**数据集**页面。

   [转到“数据集”页面](https://console.cloud.google.com/agent-platform/datasets?hl=zh-cn)
2. 点击**创建**以打开创建数据集详情页面。
3. 修改**数据集名称**字段，以创建描述性数据集显示名。
4. 选择**表格**标签页。
5. 选择**回归/分类**目标。
6. 从**区域**下拉列表中选择一个区域。
7. 如果您要将 [CMEK（客户管理的加密密钥）](../../general/cmek.md)与数据集搭配使用，请打开**高级选项**并提供密钥。（[预览版](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)）
8. 点击**创建**以创建空数据集，然后转到**来源**标签页。
9. 根据数据源，选择以下选项之一。

   > Cloud Storage 或 BigQuery 中的表格训练数据不会导入 Agent Platform。（从本地文件导入时，系统会将其导入到 Cloud Storage 中。）当您使用表格数据创建数据集时，数据会与数据集关联。
   >       创建数据集后，您对 Cloud Storage 或 BigQuery 中的数据源所做的更改会纳入使用该数据集训练的模型中。在模型训练开始时，将截取数据集的快照。

   ### 计算机上的 CSV 文件

   1. 点击 radio_button_checked**从计算机上传 CSV 文件**。
   2. 点击**选择文件**，然后选择要上传到 Cloud Storage 存储桶的所有本地文件。
   3. 在**选择 Cloud Storage 路径**部分，输入 Cloud Storage 存储桶的路径，或点击**浏览**以选择存储桶位置。

   ### Cloud Storage 中的 CSV 文件

   1. 点击 radio_button_checked**选择 Cloud Storage 中的 CSV 文件**。
   2. 在**选择 Cloud Storage 中的 CSV 文件**部分，输入 Cloud Storage 存储桶的路径，或点击**浏览**以选择 CSV 文件的位置。

   ### BigQuery 中的表或视图

   1. 点击 radio_button_checked**从 BigQuery 中选择表或视图**。
   2. 输入输入文件的项目、数据集和表 ID。
10. 点击**继续**。

    您的数据源已与您的数据集关联。

### API

创建数据集时，您也会将其与数据源关联。创建数据集所需的代码取决于训练数据是位于 [Cloud Storage](../../../index.md#gcs) 还是 [BigQuery](../../../index.md#bq) 中。如果数据源位于其他项目中，请确保[设置所需权限](../../general/access-control.md#foreign-project)。

> Cloud Storage 或 BigQuery 中的表格训练数据不会导入 Agent Platform。（从本地文件导入时，系统会将其导入到 Cloud Storage 中。）当您使用表格数据创建数据集时，数据会与数据集关联。
>       创建数据集后，您对 Cloud Storage 或 BigQuery 中的数据源所做的更改会纳入使用该数据集训练的模型中。在模型训练开始时，将截取数据集的快照。

### 使用 Cloud Storage 中的数据创建数据集

### REST

您可以使用 [datasets.create](../../../reference/rest/v1/projects.locations.datasets/create.md) 方法创建数据集。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：存储数据集的区域。必须是[支持数据集资源的区域](../../general/locations.md#feature-availability)。例如 `us-central1`。
- `PROJECT`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `DATASET_NAME`：数据集的显示名。
- `METADATA_SCHEMA_URI`：目标的架构文件的 URI。`gs://google-cloud-aiplatform/schema/dataset/metadata/tabular_1.0.0.yaml`
- `URI`：包含训练数据的 Cloud Storage 存储桶的路径 (URI)。可以有多个路径。每个 URI 的格式如下：

  ```
  gs://GCSprojectId/bucketName/fileName
  ```
- `PROJECT_NUMBER`：自动生成的[项目编号](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets
```

请求 JSON 正文：

```
{
  "display_name": "DATASET_NAME",
  "metadata_schema_uri": "METADATA_SCHEMA_URI",
  "metadata": {
    "input_config": {
      "gcs_source": {
        "uri": [URI1, URI2, ...]
      }
    }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateDatasetOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-07-07T21:27:35.964882Z",
      "updateTime": "2020-07-07T21:27:35.964882Z"
    }
}
```

### Java

试用此示例之前，请按照[Agent Platform 快速入门：使用客户端库](../../start/client-libraries.md)中的 Java 设置说明进行操作。如需了解详情，请参阅 [Agent Platform Java API 参考文档](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1?hl=zh-cn)。

如需向代理平台进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```java
import com.google.api.gax.longrunning.OperationFuture;
import com.google.cloud.aiplatform.v1.CreateDatasetOperationMetadata;
import com.google.cloud.aiplatform.v1.Dataset;
import com.google.cloud.aiplatform.v1.DatasetServiceClient;
import com.google.cloud.aiplatform.v1.DatasetServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

public class CreateDatasetTabularGcsSample {

  public static void main(String[] args)
      throws InterruptedException, ExecutionException, TimeoutException, IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String datasetDisplayName = "YOUR_DATASET_DISPLAY_NAME";
    String gcsSourceUri = "gs://YOUR_GCS_SOURCE_BUCKET/path_to_your_gcs_table/file.csv";
    ;
    createDatasetTableGcs(project, datasetDisplayName, gcsSourceUri);
  }

  static void createDatasetTableGcs(String project, String datasetDisplayName, String gcsSourceUri)
      throws IOException, ExecutionException, InterruptedException, TimeoutException {
    DatasetServiceSettings settings =
        DatasetServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (DatasetServiceClient datasetServiceClient = DatasetServiceClient.create(settings)) {
      String location = "us-central1";
      String metadataSchemaUri =
          "gs://google-cloud-aiplatform/schema/dataset/metadata/tables_1.0.0.yaml";
      LocationName locationName = LocationName.of(project, location);

      String jsonString =
          "{\"input_config\": {\"gcs_source\": {\"uri\": [\"" + gcsSourceUri + "\"]}}}";
      Value.Builder metaData = Value.newBuilder();
      JsonFormat.parser().merge(jsonString, metaData);

      Dataset dataset =
          Dataset.newBuilder()
              .setDisplayName(datasetDisplayName)
              .setMetadataSchemaUri(metadataSchemaUri)
              .setMetadata(metaData)
              .build();

      OperationFuture<Dataset, CreateDatasetOperationMetadata> datasetFuture =
          datasetServiceClient.createDatasetAsync(locationName, dataset);
      System.out.format("Operation name: %s\n", datasetFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      Dataset datasetResponse = datasetFuture.get(300, TimeUnit.SECONDS);

      System.out.println("Create Dataset Table GCS sample");
      System.out.format("Name: %s\n", datasetResponse.getName());
      System.out.format("Display Name: %s\n", datasetResponse.getDisplayName());
      System.out.format("Metadata Schema Uri: %s\n", datasetResponse.getMetadataSchemaUri());
      System.out.format("Metadata: %s\n", datasetResponse.getMetadata());
    }
  }
}
```

### Node.js

试用此示例之前，请按照[Agent Platform 快速入门：使用客户端库](../../start/client-libraries.md)中的 Node.js 设置说明进行操作。如需了解详情，请参阅 [Agent Platform Node.js API 参考文档](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest?hl=zh-cn)。

如需向代理平台进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const datasetDisplayName = 'YOUR_DATASET_DISPLAY_NAME';
// const gcsSourceUri = 'YOUR_GCS_SOURCE_URI';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Dataset Service Client library
const {DatasetServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const datasetServiceClient = new DatasetServiceClient(clientOptions);

async function createDatasetTabularGcs() {
  // Configure the parent resource
  const parent = `projects/${project}/locations/${location}`;
  const metadata = {
    structValue: {
      fields: {
        inputConfig: {
          structValue: {
            fields: {
              gcsSource: {
                structValue: {
                  fields: {
                    uri: {
                      listValue: {
                        values: [{stringValue: gcsSourceUri}],
                      },
                    },
                  },
                },
              },
            },
          },
        },
      },
    },
  };
  // Configure the dataset resource
  const dataset = {
    displayName: datasetDisplayName,
    metadataSchemaUri:
      'gs://google-cloud-aiplatform/schema/dataset/metadata/tabular_1.0.0.yaml',
    metadata: metadata,
  };
  const request = {
    parent,
    dataset,
  };

  // Create dataset request
  const [response] = await datasetServiceClient.createDataset(request);
  console.log(`Long running operation : ${response.name}`);

  // Wait for operation to complete
  await response.promise();
  const result = response.result;

  console.log('Create dataset tabular gcs response');
  console.log(`\tName : ${result.name}`);
  console.log(`\tDisplay name : ${result.displayName}`);
  console.log(`\tMetadata schema uri : ${result.metadataSchemaUri}`);
  console.log(`\tMetadata : ${JSON.stringify(result.metadata)}`);
}
createDatasetTabularGcs();
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```transact-sql
def create_and_import_dataset_tabular_gcs_sample(
    display_name: str,
    project: str,
    location: str,
    gcs_source: Union[str, List[str]],
):

    aiplatform.init(project=project, location=location)

    dataset = aiplatform.TabularDataset.create(
        display_name=display_name,
        gcs_source=gcs_source,
    )

    dataset.wait()

    print(f'\tDataset: "{dataset.display_name}"')
    print(f'\tname: "{dataset.resource_name}"')
```

### 使用 BigQuery 中的数据创建数据集

### REST

您可以使用 [datasets.create](../../../reference/rest/v1/projects.locations.datasets/create.md) 方法创建数据集。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：存储数据集的区域。必须是[支持数据集资源的区域](../../general/locations.md#feature-availability)。例如 `us-central1`。
- `PROJECT`：。
- `DATASET_NAME`：数据集的显示名。
- `METADATA_SCHEMA_URI`：目标的架构文件的 URI。`gs://google-cloud-aiplatform/schema/dataset/metadata/tabular_1.0.0.yaml`
- `URI`：包含训练数据的 BigQuery 表的路径。在此表单中执行以下操作：

  ```
  bq://bqprojectId.bqDatasetId.bqTableId
  ```
- `PROJECT_NUMBER`：自动生成的[项目编号](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets
```

请求 JSON 正文：

```
{
  "display_name": "DATASET_NAME",
  "metadata_schema_uri": "METADATA_SCHEMA_URI",
  "metadata": {
    "input_config": {
      "bigquery_source" :{
        "uri": "URI
      }
    }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateDatasetOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-07-07T21:27:35.964882Z",
      "updateTime": "2020-07-07T21:27:35.964882Z"
    }
}
```

### Java

试用此示例之前，请按照[Agent Platform 快速入门：使用客户端库](../../start/client-libraries.md)中的 Java 设置说明进行操作。如需了解详情，请参阅 [Agent Platform Java API 参考文档](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1?hl=zh-cn)。

如需向代理平台进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```java
import com.google.api.gax.longrunning.OperationFuture;
import com.google.cloud.aiplatform.v1.CreateDatasetOperationMetadata;
import com.google.cloud.aiplatform.v1.Dataset;
import com.google.cloud.aiplatform.v1.DatasetServiceClient;
import com.google.cloud.aiplatform.v1.DatasetServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

public class CreateDatasetTabularBigquerySample {

  public static void main(String[] args)
      throws InterruptedException, ExecutionException, TimeoutException, IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String bigqueryDisplayName = "YOUR_DATASET_DISPLAY_NAME";
    String bigqueryUri =
        "bq://YOUR_GOOGLE_CLOUD_PROJECT_ID.BIGQUERY_DATASET_ID.BIGQUERY_TABLE_OR_VIEW_ID";
    createDatasetTableBigquery(project, bigqueryDisplayName, bigqueryUri);
  }

  static void createDatasetTableBigquery(
      String project, String bigqueryDisplayName, String bigqueryUri)
      throws IOException, ExecutionException, InterruptedException, TimeoutException {
    DatasetServiceSettings settings =
        DatasetServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (DatasetServiceClient datasetServiceClient = DatasetServiceClient.create(settings)) {
      String location = "us-central1";
      String metadataSchemaUri =
          "gs://google-cloud-aiplatform/schema/dataset/metadata/tables_1.0.0.yaml";
      LocationName locationName = LocationName.of(project, location);

      String jsonString =
          "{\"input_config\": {\"bigquery_source\": {\"uri\": \"" + bigqueryUri + "\"}}}";
      Value.Builder metaData = Value.newBuilder();
      JsonFormat.parser().merge(jsonString, metaData);

      Dataset dataset =
          Dataset.newBuilder()
              .setDisplayName(bigqueryDisplayName)
              .setMetadataSchemaUri(metadataSchemaUri)
              .setMetadata(metaData)
              .build();

      OperationFuture<Dataset, CreateDatasetOperationMetadata> datasetFuture =
          datasetServiceClient.createDatasetAsync(locationName, dataset);
      System.out.format("Operation name: %s\n", datasetFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      Dataset datasetResponse = datasetFuture.get(300, TimeUnit.SECONDS);

      System.out.println("Create Dataset Table Bigquery sample");
      System.out.format("Name: %s\n", datasetResponse.getName());
      System.out.format("Display Name: %s\n", datasetResponse.getDisplayName());
      System.out.format("Metadata Schema Uri: %s\n", datasetResponse.getMetadataSchemaUri());
      System.out.format("Metadata: %s\n", datasetResponse.getMetadata());
    }
  }
}
```

### Node.js

试用此示例之前，请按照[Agent Platform 快速入门：使用客户端库](../../start/client-libraries.md)中的 Node.js 设置说明进行操作。如需了解详情，请参阅 [Agent Platform Node.js API 参考文档](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest?hl=zh-cn)。

如需向代理平台进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const datasetDisplayName = 'YOUR_DATASET_DISPLAY_NAME';
// const bigquerySourceUri = 'YOUR_BIGQUERY_SOURCE_URI';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Dataset Service Client library
const {DatasetServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const datasetServiceClient = new DatasetServiceClient(clientOptions);

async function createDatasetTabularBigquery() {
  // Configure the parent resource
  const parent = `projects/${project}/locations/${location}`;
  const metadata = {
    structValue: {
      fields: {
        inputConfig: {
          structValue: {
            fields: {
              bigquerySource: {
                structValue: {
                  fields: {
                    uri: {
                      listValue: {
                        values: [{stringValue: bigquerySourceUri}],
                      },
                    },
                  },
                },
              },
            },
          },
        },
      },
    },
  };
  // Configure the dataset resource
  const dataset = {
    displayName: datasetDisplayName,
    metadataSchemaUri:
      'gs://google-cloud-aiplatform/schema/dataset/metadata/tabular_1.0.0.yaml',
    metadata: metadata,
  };
  const request = {
    parent,
    dataset,
  };

  // Create dataset request
  const [response] = await datasetServiceClient.createDataset(request);
  console.log(`Long running operation : ${response.name}`);

  // Wait for operation to complete
  await response.promise();
  const result = response.result;

  console.log('Create dataset tabular bigquery response');
  console.log(`\tName : ${result.name}`);
  console.log(`\tDisplay name : ${result.displayName}`);
  console.log(`\tMetadata schema uri : ${result.metadataSchemaUri}`);
  console.log(`\tMetadata : ${JSON.stringify(result.metadata)}`);
}
createDatasetTabularBigquery();
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```scdoc
def create_and_import_dataset_tabular_bigquery_sample(
    display_name: str,
    project: str,
    location: str,
    bq_source: str,
):

    aiplatform.init(project=project, location=location)

    dataset = aiplatform.TabularDataset.create(
        display_name=display_name,
        bq_source=bq_source,
    )

    dataset.wait()

    print(f'\tDataset: "{dataset.display_name}"')
    print(f'\tname: "{dataset.resource_name}"')
```

### 获取操作状态

某些请求会启动需要一些时间才能完成的长时间运行的操作。这些请求会返回操作名称，您可以使用该名称查看操作状态或取消操作。Agent Platform 提供辅助方法来调用长时间运行的操作。如需了解详情，请参阅[处理长时间运行的操作](../../general/long-running-operations.md)。

## 后续步骤

- [使用数据集训练分类或回归模型](train-model.md)。
