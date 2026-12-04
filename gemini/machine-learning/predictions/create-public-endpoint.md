---
title: "创建公共端点"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/create-public-endpoint?hl=zh-cn
---

如需使用 gcloud CLI 或 Gemini Enterprise API 部署模型，您首先需要创建[公开端点](choose-endpoint-type.md)。

如果您已有公共端点，可以跳过此步骤，直接前往[使用 gcloud CLI 或 Gemini Enterprise API 部署模型](deploy-model-api.md)。

本文档介绍了创建新公共端点的流程。

## 创建专用公共端点（推荐）

专用公共端点的默认请求超时时间为 10 分钟。在 Gemini Enterprise API 和 Agent Platform SDK for Python 中，您可以根据需要添加包含新 [`inferenceTimeout`](../../reference/rest/v1/projects.locations.endpoints.md#ClientConnectionConfig) 值的 `clientConnectionConfig` 对象来指定其他请求超时时间，如以下示例所示。最长超时时间值为 3600 秒（1 小时）。

### Google Cloud 控制台

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**在线预测**页面。
   [前往“在线预测”页面](https://console.cloud.google.com/agent-platform/online-prediction/endpoints?hl=zh-cn)
2. 点击 add **创建**。
3. 在**新建端点**窗格中：
4. 点击**完成**。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：您的区域。
- `PROJECT_ID`：
  您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `ENDPOINT_NAME`：端点的显示名称。
- `INFERENCE_TIMEOUT_SECS`：（可选）可选 `inferenceTimeout` 字段中的秒数。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints
```

请求 JSON 正文：

```
{
  "display_name": "ENDPOINT_NAME",
  "dedicatedEndpointEnabled": true,
  "clientConnectionConfig": {
    "inferenceTimeout": "INFERENCE_TIMEOUT_SECSs"
  }
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateEndpointOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-11-05T17:45:42.812656Z",
      "updateTime": "2020-11-05T17:45:42.812656Z"
    }
  }
}
```

 您可以轮询操作状态，直到响应包含 `"done": true`。

### Python

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../start/client-libraries.md)中的 Python 设置说明进行操作。

 如需了解详情，请参阅 [Agent Platform Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

如需向代理平台进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

替换以下内容：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION_ID`：您使用 Agent Platform 的区域。
- `ENDPOINT_NAME`：端点的显示名称。
- `INFERENCE_TIMEOUT_SECS`：（可选）可选 [`inference_timeout`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint?hl=zh-cn#google_cloud_aiplatform_Endpoint_create) 值中的秒数。

```python
from google.cloud import aiplatform

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION_ID"
ENDPOINT_NAME = "ENDPOINT_NAME"
INFERENCE_TIMEOUT_SECS = "INFERENCE_TIMEOUT_SECS"

aiplatform.init(
    project=PROJECT_ID,
    location=LOCATION,
    api_endpoint=ENDPOINT_NAME,
)

dedicated_endpoint = aiplatform.Endpoint.create(
    display_name=DISPLAY_NAME,
    dedicated_endpoint_enabled=True,
    sync=True,
    inference_timeout=INFERENCE_TIMEOUT_SECS,
)
```

### 推理超时配置

推理请求的默认超时时长为 600 秒（10 分钟）。
如果在创建端点期间未明确指定推理超时时间，系统将应用此超时时间。允许的最长超时时间值为 1 小时。

如需在创建端点期间配置推理超时，请使用 `inference_timeout` 参数，如以下代码段所示：

```python
timeout_endpoint = aiplatform.Endpoint.create(
    display_name="dedicated-endpoint-with-timeout",
    dedicated_endpoint_enabled=True,
    inference_timeout=1800,  # Unit: Seconds
)
```

端点创建后，可以使用 `EndpointService.UpdateEndpointLongRunning` 方法修改推理超时设置。`EndpointService.UpdateEndpoint` 方法不支持此修改。

### 请求-响应日志记录

请求-响应日志记录功能可捕获 API 互动。不过，为了遵守 BigQuery 的限制，大小超过 10MB 的载荷将从日志中排除。

如需在创建端点期间启用和配置请求-响应日志记录，请使用以下参数，如后续代码段所示：

```python
logging_endpoint = aiplatform.Endpoint.create(
    display_name="dedicated-endpoint-with-logging",
    dedicated_endpoint_enabled=True,
    enable_request_response_logging=True,
    request_response_logging_sampling_rate=1.0,  # Default: 0.0
    request_response_logging_bq_destination_table="bq://test_logging",
    # If not set, a new BigQuery table will be created with the name:
    # bq://{project_id}.logging_{endpoint_display_name}_{endpoint_id}.request_response_logging
)
```

端点创建后，可以使用 `EndpointService.UpdateEndpointLongRunning` 方法修改请求-响应日志记录设置。`EndpointService.UpdateEndpoint` 方法不支持此修改。

## 创建共享公共端点

### Google Cloud 控制台

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**在线预测**页面。
   [前往“在线预测”页面](https://console.cloud.google.com/agent-platform/online-prediction/endpoints?hl=zh-cn)
2. 点击 add **创建**。
3. 在**新建端点**窗格中：
4. 点击**完成**。

### gcloud

以下示例使用 [`gcloud ai endpoints create` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/create?hl=zh-cn)：

```bash
gcloud ai endpoints create \
    --region=LOCATION_ID \
    --display-name=ENDPOINT_NAME
```

替换以下内容：

- `LOCATION_ID`：您使用 Agent Platform 的区域。
- `ENDPOINT_NAME`：端点的显示名称。

Google Cloud CLI 工具可能需要几秒钟才能创建端点。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION_ID`：您的区域。
- `PROJECT_ID`：
  您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `ENDPOINT_NAME`：端点的显示名称。

HTTP 方法和网址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints
```

请求 JSON 正文：

```
{
  "display_name": "ENDPOINT_NAME"
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateEndpointOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-11-05T17:45:42.812656Z",
      "updateTime": "2020-11-05T17:45:42.812656Z"
    }
  }
}
```

您可以轮询操作状态，直到响应包含 `"done": true`。

### Terraform

以下示例使用 [`google_vertex_ai_endpoint`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_endpoint) Terraform 资源创建端点。

如需了解如何应用或移除 Terraform 配置，请参阅[基本 Terraform 命令](https://docs.cloud.google.com/docs/terraform/basic-commands?hl=zh-cn)。

```hcl
# Endpoint name must be unique for the project
resource "random_id" "endpoint_id" {
  byte_length = 4
}

resource "google_vertex_ai_endpoint" "default" {
  name         = substr(random_id.endpoint_id.dec, 0, 10)
  display_name = "sample-endpoint"
  description  = "A sample Vertex AI endpoint"
  location     = "us-central1"
  labels = {
    label-one = "value-one"
  }
}
```

### Java

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../start/client-libraries.md)中的 Java 设置说明进行操作。

 如需了解详情，请参阅 [Agent Platform Java API 参考文档](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1?hl=zh-cn)。

如需向代理平台进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```java
import com.google.api.gax.longrunning.OperationFuture;
import com.google.cloud.aiplatform.v1.CreateEndpointOperationMetadata;
import com.google.cloud.aiplatform.v1.Endpoint;
import com.google.cloud.aiplatform.v1.EndpointServiceClient;
import com.google.cloud.aiplatform.v1.EndpointServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import java.io.IOException;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

public class CreateEndpointSample {

  public static void main(String[] args)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String endpointDisplayName = "YOUR_ENDPOINT_DISPLAY_NAME";
    createEndpointSample(project, endpointDisplayName);
  }

  static void createEndpointSample(String project, String endpointDisplayName)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {
    EndpointServiceSettings endpointServiceSettings =
        EndpointServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (EndpointServiceClient endpointServiceClient =
        EndpointServiceClient.create(endpointServiceSettings)) {
      String location = "us-central1";
      LocationName locationName = LocationName.of(project, location);
      Endpoint endpoint = Endpoint.newBuilder().setDisplayName(endpointDisplayName).build();

      OperationFuture<Endpoint, CreateEndpointOperationMetadata> endpointFuture =
          endpointServiceClient.createEndpointAsync(locationName, endpoint);
      System.out.format("Operation name: %s\n", endpointFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      Endpoint endpointResponse = endpointFuture.get(300, TimeUnit.SECONDS);

      System.out.println("Create Endpoint Response");
      System.out.format("Name: %s\n", endpointResponse.getName());
      System.out.format("Display Name: %s\n", endpointResponse.getDisplayName());
      System.out.format("Description: %s\n", endpointResponse.getDescription());
      System.out.format("Labels: %s\n", endpointResponse.getLabelsMap());
      System.out.format("Create Time: %s\n", endpointResponse.getCreateTime());
      System.out.format("Update Time: %s\n", endpointResponse.getUpdateTime());
    }
  }
}
```

### Node.js

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../start/client-libraries.md)中的 Node.js 设置说明进行操作。

 如需了解详情，请参阅 [Agent Platform Node.js API 参考文档](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest?hl=zh-cn)。

如需向代理平台进行身份验证，请设置应用默认凭据。
 如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const endpointDisplayName = 'YOUR_ENDPOINT_DISPLAY_NAME';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Endpoint Service Client library
const {EndpointServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const endpointServiceClient = new EndpointServiceClient(clientOptions);

async function createEndpoint() {
  // Configure the parent resource
  const parent = `projects/${project}/locations/${location}`;
  const endpoint = {
    displayName: endpointDisplayName,
  };
  const request = {
    parent,
    endpoint,
  };

  // Get and print out a list of all the endpoints for this resource
  const [response] = await endpointServiceClient.createEndpoint(request);
  console.log(`Long running operation : ${response.name}`);

  // Wait for operation to complete
  await response.promise();
  const result = response.result;

  console.log('Create endpoint response');
  console.log(`\tName : ${result.name}`);
  console.log(`\tDisplay name : ${result.displayName}`);
  console.log(`\tDescription : ${result.description}`);
  console.log(`\tLabels : ${JSON.stringify(result.labels)}`);
  console.log(`\tCreate time : ${JSON.stringify(result.createTime)}`);
  console.log(`\tUpdate time : ${JSON.stringify(result.updateTime)}`);
}
createEndpoint();
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```scdoc
def create_endpoint_sample(
    project: str,
    display_name: str,
    location: str,
):
    aiplatform.init(project=project, location=location)

    endpoint = aiplatform.Endpoint.create(
        display_name=display_name,
        project=project,
        location=location,
    )

    print(endpoint.display_name)
    print(endpoint.resource_name)
    return endpoint
```

## 后续步骤

- [使用 gcloud CLI 或 Gemini Enterprise API 部署模型](deploy-model-api.md)。
- 了解如何[获取在线推理结果](get-online-predictions.md)。
