---
title: "使用 Model Garden 和受 Gemini Enterprise Agent Platform TPU 支持的端点部署 Gemma 并运行推理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-and-inference-tutorial-tpu?hl=zh-cn
---

在此教程中，您将使用 Model Garden 将 [Gemma 2 2B](../open-models/use-gemma.md) 开放模型部署到受 TPU 支持的 Gemini Enterprise Agent Platform 端点。您必须先[将模型部署到端点](../../machine-learning/general/deployment.md)，然后才能使用该模型执行在线预测。部署模型会将物理资源与模型相关联，以便以低延迟方式执行在线预测。

部署 Gemma 2 2B 模型后，您可以使用 [`PredictionServiceClient`](https://docs.cloud.google.com/python/docs/reference/aiplatform/1.18.2/google.cloud.aiplatform_v1beta1.services.prediction_service.PredictionServiceClient?hl=zh-cn) 获取[在线预测结果](../../machine-learning/predictions/get-online-predictions.md)，以通过经过训练的模型进行推理。在线预测是指向部署到端点的模型发出的同步请求。

## 目标

本教程介绍了如何执行以下任务：

- 使用 Model Garden 将 Gemma 2 2B 开放模型部署到受 TPU 支持的端点
- 使用 `PredictionServiceClient` 获取在线预测结果

## 费用

在本文档中，您将使用 Google Cloud的以下收费组件：

- [A `ct5lp-hightpu-1t` machine type](../../generative-ai/pricing.md#custom-trained_models) with one TPU_V5 accelerator
- [Gemini Enterprise Agent Platform prediction and explanation](../../generative-ai/pricing.md#prediction-prices)

如需根据您的预计使用量来估算费用，请使用[价格计算器](https://docs.cloud.google.com/products/calculator?hl=zh-cn)。

      新 Google Cloud 用户可能有资格申请[免费试用](https://docs.cloud.google.com/free?hl=zh-cn)。

完成本文档中描述的任务后，您可以通过删除所创建的资源来避免继续计费。如需了解详情，请参阅[清理](../../index.md#clean-up)。

## 准备工作

本教程要求您执行以下操作：

- 设置 Google Cloud 项目并启用 Agent Platform API
- 在您的本地机器上：

  - 安装、初始化 Google Cloud CLI 并向其进行身份验证
  - 安装相应编程语言的 SDK

### 设置 Google Cloud 项目

设置 Google Cloud 项目并启用 Agent Platform API。

### 设置 Google Cloud CLI

在您的本地机器上，设置 Google Cloud CLI。

1. [安装并初始化](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn) Google Cloud CLI。
2. 如果您之前安装了 gcloud CLI，请确保通过运行此命令更新您的 `gcloud` 组件。

   ```bash
   gcloud components update
   ```
3. 如要向 gcloud CLI 进行身份验证，请通过运行此命令生成本地应用默认凭证 (ADC) 文件。该命令启动的 Web 流程用于提供您的用户凭证。

   ```bash
   gcloud auth application-default login
   ```

   如需了解详情，请参阅 [gcloud CLI 身份验证配置和 ADC 配置](https://docs.cloud.google.com/docs/authentication/provide-credentials-adc?hl=zh-cn#gcloud-credentials)。

> **注意**：为免于向 Google Cloud CLI 提供项目 ID 和区域，您可以使用 [`gcloud config set`](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn) 命令设置默认项目和区域。

### 设置相应编程语言的 SDK

如需设置本教程中使用的环境，请安装相应编程语言的 Gemini Enterprise Agent Platform SDK 及协议缓冲区库。代码示例会使用协议缓冲区库中的函数将输入字典转换为 API 所需的 JSON 格式。

在您的本地机器上，点击以下标签页之一，安装相应编程语言的 SDK。

### Python

在您的本地机器上，点击以下标签页之一，安装相应编程语言的 SDK。

- 运行以下命令，安装并更新 Agent Platform SDK for Python。

  ```bash
  pip3 install --upgrade "google-cloud-aiplatform>=1.64"
  ```
- 运行以下命令，安装 Python 版协议缓冲区库。

  ```bash
  pip3 install --upgrade "protobuf>=5.28"
  ```

### Node.js

运行以下命令，安装或更新 Node.js 版 `aiplatform` SDK。

```bash
npm install @google-cloud/aiplatform
```

### Java

如需将 `google-cloud-aiplatform` 添加为依赖项，请为您的环境添加相应的代码。

### 带有 BOM 的 Maven

将以下 HTML 添加到 [`pom.xml`](https://github.com/GoogleCloudPlatform/java-docs-samples/blob/main/aiplatform/pom.xml) 中：

```xml
<dependencyManagement>
<dependencies>
  <dependency>
    <artifactId>libraries-bom</artifactId>
    <groupId>com.google.cloud</groupId>
    <scope>import</scope>
    <type>pom</type>
    <version>26.34.0</version>
  </dependency>
</dependencies>
</dependencyManagement>
<dependencies>
<dependency>
  <groupId>com.google.cloud</groupId>
  <artifactId>google-cloud-aiplatform</artifactId>
</dependency>
<dependency>
  <groupId>com.google.protobuf</groupId>
  <artifactId>protobuf-java-util</artifactId>
</dependency>
<dependency>
  <groupId>com.google.code.gson</groupId>
  <artifactId>gson</artifactId>
</dependency>
</dependencies>
```

### 不带 BOM 的 Maven

将以下内容添加到 [`pom.xml`](https://github.com/GoogleCloudPlatform/java-docs-samples/blob/main/aiplatform/pom.xml) 中：

```xml
<dependency>
  <groupId>com.google.cloud</groupId>
  <artifactId>google-cloud-aiplatform</artifactId>
  <version>1.1.0</version>
</dependency>
<dependency>
  <groupId>com.google.protobuf</groupId>
  <artifactId>protobuf-java-util</artifactId>
  <version>5.28</version>
</dependency>
<dependency>
  <groupId>com.google.code.gson</groupId>
  <artifactId>gson</artifactId>
  <version>2.11.0</version>
</dependency>
```

### 不带 BOM 的 Gradle

将以下内容添加到 `build.gradle` 中：

```xml
implementation 'com.google.cloud:google-cloud-aiplatform:1.1.0'
```

### Go

运行以下命令，安装下面的 Go 软件包。

- [`aiplatform` Go 客户端库](https://pkg.go.dev/cloud.google.com/go/aiplatform)
- [Go 对协议缓冲区 的支持](https://pkg.go.dev/google.golang.org/protobuf#section-readme)
- [Go 版 Google API 扩展程序 (gax-go)](https://github.com/googleapis/gax-go)

```bash
go get cloud.google.com/go/aiplatform
go get google.golang.org/protobuf
go get github.com/googleapis/gax-go/v2
```

## 使用 Model Garden 部署 Gemma

将 Gemma 2 2B 模型部署到针对中小规模训练优化的 [`ct5lp-hightpu-1t`](../../machine-learning/training/configure-compute.md#tpu_v5e) Compute Engine 机器类型。该类型的机器有一个 [TPU v5e](https://docs.cloud.google.com/tpu/docs/v5e?hl=zh-cn) 加速器。如需详细了解如何使用 TPU 训练模型，请参阅 [Cloud TPU v5e 训练](https://docs.cloud.google.com/tpu/docs/v5e-training?hl=zh-cn)。

在本教程中，您将使用 Model Garden 中的模型卡片部署指令调优的 Gemma 2 2B 开放模型。具体模型版本为 `gemma2-2b-it` - `-it` 表示[指令调优](../open-models/use-gemma.md#gem-model-sizes)。

Gemma 2 2B 模型的参数规模较小，这意味着对资源的要求较低，同时能够提供较高的部署灵活性。

1. 在 Google Cloud 控制台中，前往 **Model Garden** 页面。

   [转到 Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)
2. 点击 **Gemma 2** 模型卡片。

   [前往 Gemma 2](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma2?hl=zh-cn)
3. 点击**部署**以打开**部署模型**窗格。
4. 在**部署模型**窗格中，指定以下详细信息。

  1. 在**部署环境**部分，点击 **Agent Platform**。
  2. 在**部署模型**部分：

    1. 在**资源 ID** 部分，选择 `gemma-2b-it`。
    2. 对于**模型名称**和**端点名称**，接受默认值即可。例如：

       记下端点名称。您需要用该名称来查找代码示例中使用的端点 ID。

      - 模型名称：`gemma2-2b-it-1234567891234`
      - 端点名称：`gemma2-2b-it-mg-one-click-deploy`

  3. 在**部署设置**部分：

    1. 对于**基本**设置，接受默认选项即可。
    2. 在**区域**部分，接受默认值或从列表中选择一个区域。记下相应区域。代码示例需要用到该区域。
    3. 在**机器规格**部分，选择受 TPU 支持的实例：`ct5lp-hightpu-1t (1 TPU_V5_LITEPOD; ct5lp-hightpu-1t)`。

5. 点击**部署**。部署完成后，您会收到一封邮件，其中包含有关新端点的详细信息。您也可以通过依次点击**在线预测 > 端点**并选择相应区域，来查看端点详细信息。

   [转至 Endpoints](https://console.cloud.google.com/agent-platform/online-prediction/endpoints?hl=zh-cn)

## 使用 PredictionServiceClient 推断 Gemma 2 2B

部署 Gemma 2 2B 后，您可以使用 `PredictionServiceClient` 获取以下提示的在线[预测结果](../../machine-learning/predictions.md)：“为什么天空是蓝色的？”。

### 代码参数

`PredictionServiceClient` 代码示例需要您更新以下内容。

- `PROJECT_ID`：如需[查找项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)，请按以下步骤操作。

  1. 前往 Google Cloud 控制台中的**欢迎**页面。

     [前往“欢迎”页面](https://console.cloud.google.com/“欢迎”?hl=zh-cn)
  2. 从页面顶部的项目选择器中，选择您的项目。

     项目名称、项目编号和项目 ID 会显示在**欢迎**标头后面。

- `ENDPOINT_REGION`：这是您在其中[部署端点](../../index.md#deploy-gemma)的区域。
- `ENDPOINT_ID`：如要查找端点 ID，您可以在控制台中查看，或者运行 `gcloud ai endpoints list` 命令。您需要记下[**部署模型**](../../index.md#deploy-gemma)窗格中的端点名称和区域。

  ### 控制台

  您可以通过依次点击**在线预测 > 端点**并选择相应区域，来查看端点详细信息。请注意 `ID` 列中显示的数字。

  [转至 Endpoints](https://console.cloud.google.com/agent-platform/online-prediction/endpoints?hl=zh-cn)

  ### gcloud

  您可以运行 [`gcloud ai endpoints list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list?hl=zh-cn) 命令来查看端点详细信息。

  ```bash
  gcloud ai endpoints list \
    --region=ENDPOINT_REGION \
    --filter=display_name=ENDPOINT_NAME
  ```

  输出类似于以下内容。

  ```
  Using endpoint [https://us-central1-aiplatform.googleapis.com/]
  ENDPOINT_ID: 1234567891234567891
  DISPLAY_NAME: gemma2-2b-it-mg-one-click-deploy
  ```

### 示例代码

在相应编程语言的示例代码中，更新 `PROJECT_ID`、`ENDPOINT_REGION` 和 `ENDPOINT_ID`。然后运行代码。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```python
"""
Sample to run inference on a Gemma2 model deployed to a Vertex AI endpoint with TPU accellerators.
"""

from google.cloud import aiplatform
from google.protobuf import json_format
from google.protobuf.struct_pb2 import Value

# TODO(developer): Update & uncomment lines below
# PROJECT_ID = "your-project-id"
# ENDPOINT_REGION = "your-vertex-endpoint-region"
# ENDPOINT_ID = "your-vertex-endpoint-id"

# Default configuration
config = {"max_tokens": 1024, "temperature": 0.9, "top_p": 1.0, "top_k": 1}

# Prompt used in the prediction
prompt = "Why is the sky blue?"

# Encapsulate the prompt in a correct format for TPUs
# Example format: [{'prompt': 'Why is the sky blue?', 'temperature': 0.9}]
input = {"prompt": prompt}
input.update(config)

# Convert input message to a list of GAPIC instances for model input
instances = [json_format.ParseDict(input, Value())]

# Create a client
api_endpoint = f"{ENDPOINT_REGION}-aiplatform.googleapis.com"
client = aiplatform.gapic.PredictionServiceClient(
    client_options={"api_endpoint": api_endpoint}
)

# Call the Gemma2 endpoint
gemma2_end_point = (
    f"projects/{PROJECT_ID}/locations/{ENDPOINT_REGION}/endpoints/{ENDPOINT_ID}"
)
response = client.predict(
    endpoint=gemma2_end_point,
    instances=instances,
)
text_responses = response.predictions
print(text_responses[0])
```

### Node.js

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Node.js 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```javascript
// Imports the Google Cloud Prediction Service Client library
const {
  // TODO(developer): Uncomment PredictionServiceClient before running the sample.
  // PredictionServiceClient,
  helpers,
} = require('@google-cloud/aiplatform');
/**
 * TODO(developer): Update these variables before running the sample.
 */
const projectId = 'your-project-id';
const endpointRegion = 'your-vertex-endpoint-region';
const endpointId = 'your-vertex-endpoint-id';

// Prompt used in the prediction
const prompt = 'Why is the sky blue?';

// Encapsulate the prompt in a correct format for TPUs
// Example format: [{prompt: 'Why is the sky blue?', temperature: 0.9}]
const input = {
  prompt,
  // Parameters for default configuration
  maxOutputTokens: 1024,
  temperature: 0.9,
  topP: 1.0,
  topK: 1,
};

// Convert input message to a list of GAPIC instances for model input
const instances = [helpers.toValue(input)];

// TODO(developer): Uncomment apiEndpoint and predictionServiceClient before running the sample.
// const apiEndpoint = `${endpointRegion}-aiplatform.googleapis.com`;

// Create a client
// predictionServiceClient = new PredictionServiceClient({apiEndpoint});

// Call the Gemma2 endpoint
const gemma2Endpoint = `projects/${projectId}/locations/${endpointRegion}/endpoints/${endpointId}`;

const [response] = await predictionServiceClient.predict({
  endpoint: gemma2Endpoint,
  instances,
});

const predictions = response.predictions;
const text = predictions[0].stringValue;

console.log('Predictions:', text);
```

### Java

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Java 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```java
import com.google.cloud.aiplatform.v1.EndpointName;
import com.google.cloud.aiplatform.v1.PredictResponse;
import com.google.cloud.aiplatform.v1.PredictionServiceClient;
import com.google.cloud.aiplatform.v1.PredictionServiceSettings;
import com.google.gson.Gson;
import com.google.protobuf.InvalidProtocolBufferException;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Gemma2PredictTpu {
  private final PredictionServiceClient predictionServiceClient;

  // Constructor to inject the PredictionServiceClient
  public Gemma2PredictTpu(PredictionServiceClient predictionServiceClient) {
    this.predictionServiceClient = predictionServiceClient;
  }

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String projectId = "YOUR_PROJECT_ID";
    String endpointRegion = "us-west1";
    String endpointId = "YOUR_ENDPOINT_ID";

    PredictionServiceSettings predictionServiceSettings =
        PredictionServiceSettings.newBuilder()
            .setEndpoint(String.format("%s-aiplatform.googleapis.com:443", endpointRegion))
            .build();
    PredictionServiceClient predictionServiceClient =
        PredictionServiceClient.create(predictionServiceSettings);
    Gemma2PredictTpu creator = new Gemma2PredictTpu(predictionServiceClient);

    creator.gemma2PredictTpu(projectId, endpointRegion, endpointId);
  }

  // Demonstrates how to run inference on a Gemma2 model
  // deployed to a Vertex AI endpoint with TPU accelerators.
  public String gemma2PredictTpu(String projectId, String region,
           String endpointId) throws IOException {
    Map<String, Object> paramsMap = new HashMap<>();
    paramsMap.put("temperature", 0.9);
    paramsMap.put("maxOutputTokens", 1024);
    paramsMap.put("topP", 1.0);
    paramsMap.put("topK", 1);
    Value parameters = mapToValue(paramsMap);
    // Prompt used in the prediction
    String instance = "{ \"prompt\": \"Why is the sky blue?\"}";
    Value.Builder instanceValue = Value.newBuilder();
    JsonFormat.parser().merge(instance, instanceValue);
    // Encapsulate the prompt in a correct format for TPUs
    // Example format: [{'prompt': 'Why is the sky blue?', 'temperature': 0.9}]
    List<Value> instances = new ArrayList<>();
    instances.add(instanceValue.build());

    EndpointName endpointName = EndpointName.of(projectId, region, endpointId);

    PredictResponse predictResponse = this.predictionServiceClient
        .predict(endpointName, instances, parameters);
    String textResponse = predictResponse.getPredictions(0).getStringValue();
    System.out.println(textResponse);
    return textResponse;
  }

  private static Value mapToValue(Map<String, Object> map) throws InvalidProtocolBufferException {
    Gson gson = new Gson();
    String json = gson.toJson(map);
    Value.Builder builder = Value.newBuilder();
    JsonFormat.parser().merge(json, builder);
    return builder.build();
  }
}
```

### Go

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Go 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```go
import (
	"context"
	"fmt"
	"io"

	"cloud.google.com/go/aiplatform/apiv1/aiplatformpb"

	"google.golang.org/protobuf/types/known/structpb"
)

// predictTPU demonstrates how to run interference on a Gemma2 model deployed to a Vertex AI endpoint with TPU accelerators.
func predictTPU(w io.Writer, client PredictionsClient, projectID, location, endpointID string) error {
	ctx := context.Background()

	// Note: client can be initialized in the following way:
	// apiEndpoint := fmt.Sprintf("%s-aiplatform.googleapis.com:443", location)
	// client, err := aiplatform.NewPredictionClient(ctx, option.WithEndpoint(apiEndpoint))
	// if err != nil {
	// 	return fmt.Errorf("unable to create prediction client: %v", err)
	// }
	// defer client.Close()

	gemma2Endpoint := fmt.Sprintf("projects/%s/locations/%s/endpoints/%s", projectID, location, endpointID)
	prompt := "Why is the sky blue?"
	parameters := map[string]interface{}{
		"temperature":     0.9,
		"maxOutputTokens": 1024,
		"topP":            1.0,
		"topK":            1,
	}

	// Encapsulate the prompt in a correct format for TPUs.
	// Example format: [{'prompt': 'Why is the sky blue?', 'temperature': 0.9}]
	promptValue, err := structpb.NewValue(map[string]interface{}{
		"prompt":     prompt,
		"parameters": parameters,
	})
	if err != nil {
		fmt.Fprintf(w, "unable to convert prompt to Value: %v", err)
		return err
	}

	req := &aiplatformpb.PredictRequest{
		Endpoint:  gemma2Endpoint,
		Instances: []*structpb.Value{promptValue},
	}

	resp, err := client.Predict(ctx, req)
	if err != nil {
		return err
	}

	prediction := resp.GetPredictions()
	value := prediction[0].GetStringValue()
	fmt.Fprintf(w, "%v", value)

	return nil
}
```

## 清理

为避免因本教程中使用的资源导致您的 Google Cloud 账号产生费用，请删除包含这些资源的项目，或者保留项目但删除各个资源。

### 删除项目

1. 在 Google Cloud 控制台中，前往**管理资源**页面。

   [转到“管理资源”](https://console.cloud.google.com/iam-admin/projects?hl=zh-cn)
2. 在项目列表中，选择要删除的项目，然后点击**删除**。
3. 在对话框中输入项目 ID，然后点击**关闭**以删除项目。

### 删除各个资源

如果您想保留项目，则删除本教程中使用的资源即可：

- 取消部署模型并删除端点
- 从 Model Registry 中删除模型

#### 取消部署模型并删除端点

请使用以下方法之一取消部署模型并删除端点。

> **注意**：您只能在从端点取消部署所有模型后删除端点。

### 控制台

1. 在 Google Cloud 控制台中，依次点击**在线预测**和**端点**。

   [转到“端点”页面](https://console.cloud.google.com/agent-platform/endpoints?hl=zh-cn)
2. 在**区域**下拉列表中，选择您在其中部署了端点的区域。
3. 点击端点名称以打开详情页面。例如：`gemma2-2b-it-mg-one-click-deploy`。
4. 在 `Gemma 2 (Version 1)` 模型所对应的行中，点击 more_vert **操作**，然后点击**从端点取消部署模型**。
5. 在**从端点取消部署模型**对话框中，点击**取消部署**。
6. 点击**返回**按钮，返回到**端点**页面。

   [转到“端点”页面](https://console.cloud.google.com/agent-platform/online-prediction/endpoints?hl=zh-cn)
7. 在 `gemma2-2b-it-mg-one-click-deploy` 行末尾，点击 more_vert **操作**，然后选择**删除端点**。
8. 在确认提示中，点击**确认**。

### gcloud

如需使用 Google Cloud CLI 取消部署模型并删除端点，请按以下步骤操作。

在这些命令中，替换以下内容：

- 将 `PROJECT_ID` 替换为您的项目名称
- 将 `LOCATION_ID` 替换为您在其中部署了模型和端点的区域
- 将 `ENDPOINT_ID` 替换为端点 ID
- 将 `DEPLOYED_MODEL_NAME` 替换为模型的显示名称
- 将 `DEPLOYED_MODEL_ID` 替换为模型 ID

1. 运行 [`gcloud ai endpoints list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list?hl=zh-cn) 命令获取端点 ID。此命令会列出项目中所有端点的 ID。记下本教程中使用的端点的 ID。

   ```bash
   gcloud ai endpoints list \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   输出类似于以下内容。在输出中，该 ID 称为 `ENDPOINT_ID`。

   ```
   Using endpoint [https://us-central1-aiplatform.googleapis.com/]
   ENDPOINT_ID: 1234567891234567891
   DISPLAY_NAME: gemma2-2b-it-mg-one-click-deploy
   ```
2. 运行 [`gcloud ai models describe`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/describe?hl=zh-cn) 命令获取模型 ID。记下本教程中部署的模型的 ID。

   ```bash
   gcloud ai models describe DEPLOYED_MODEL_NAME \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   简略版输出如下所示。在输出中，该 ID 称为 `deployedModelId`。

   ```
   Using endpoint [https://us-central1-aiplatform.googleapis.com/]
   artifactUri: [URI removed]
   baseModelSource:
     modelGardenSource:
       publicModelName: publishers/google/models/gemma2
   ...
   deployedModels:
   - deployedModelId: '1234567891234567891'
     endpoint: projects/12345678912/locations/us-central1/endpoints/12345678912345
   displayName: gemma2-2b-it-12345678912345
   etag: [ETag removed]
   modelSourceInfo:
     sourceType: MODEL_GARDEN
   name: projects/123456789123/locations/us-central1/models/gemma2-2b-it-12345678912345
   ...
   ```
3. 从端点取消部署模型。您需要用到通过运行上述命令获得的端点 ID 和模型 ID。

   ```bash
   gcloud ai endpoints undeploy-model ENDPOINT_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID \
       --deployed-model-id=DEPLOYED_MODEL_ID
   ```

   此命令没有任何输出。
4. 运行 [`gcloud ai endpoints delete`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/delete?hl=zh-cn) 命令以删除端点。

   ```bash
   gcloud ai endpoints delete ENDPOINT_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   出现提示时，输入 `y` 以确认。此命令没有任何输出。

#### 删除模型

### 控制台

1. 在 Google Cloud 控制台中，从 Agent Platform 部分进入 **Model Registry** 页面。

   [进入 Model Registry 页面](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 在**区域**下拉列表中，选择您在其中部署了模型的区域。
3. 在 `gemma2-2b-it-1234567891234` 行末尾，点击 more_vert **操作**。
4. 选择**删除模型**。

   删除模型时，所有关联的模型版本和评估都会从 Google Cloud 项目中一并删除。
5. 在确认提示中，点击**删除**。

### gcloud

如需使用 Google Cloud CLI 删除模型，请向 [`gcloud ai models delete`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/delete?hl=zh-cn) 命令提供模型的显示名称和区域。

```bash
gcloud ai models delete DEPLOYED_MODEL_NAME \
    --project=PROJECT_ID \
    --region=LOCATION_ID
```

将 `DEPLOYED_MODEL_NAME` 替换为模型的显示名称。将 `PROJECT_ID` 替换为您的项目名称。将 `LOCATION_ID` 替换为您在其中部署了模型的区域。

## 后续步骤

- 详细了解 [Gemma 开放模型](https://gemma.ai/)。
- 阅读 [Gemma 使用条款](https://gemma.ai/resources/terms/)。
- 详细了解[开放模型](../maas/use-open-models.md)。
- 了解如何[部署调优后的模型](../deploy/overview.md#deploy-a-tuned-model)。
- 详细了解您偏好的编程语言（[Python](https://docs.cloud.google.com/python/docs/reference/aiplatform/1.18.2/google.cloud.aiplatform_v1beta1.services.prediction_service.PredictionServiceClient?hl=zh-cn)、[Node.js](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/3.13.0/aiplatform/v1.predictionserviceclient?hl=zh-cn)、[Java](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1.PredictionServiceClient?hl=zh-cn) 或 [Go](https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/aiplatform/1.0.0/apiv1?hl=zh-cn#cloud_google_com_go_aiplatform_apiv1_PredictionClient_Predict)）版的 `PredictionServiceClient`。
