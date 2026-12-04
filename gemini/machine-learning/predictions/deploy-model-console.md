---
title: "使用 Google Cloud 控制台部署模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console?hl=zh-cn
---

在 Google Cloud 控制台中，您可以创建[公共端点](choose-endpoint-type.md)并将模型部署到该端点。

您可以从“在线预测”页面或 Model Registry 页面部署模型。

## 从“在线预测”页面部署模型

在“在线预测”页面中，您可以创建端点，并向其部署一个或多个模型，具体操作如下：

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往
   **在线预测** 页面。

   [前往“在线预测”页面](https://console.cloud.google.com/agent-platform/online-prediction/endpoints?hl=zh-cn)
2. 点击 add **创建**。
3. 在**新建端点**窗格中：

  1. 输入**端点名称**。
  2. 选择**标准**作为访问权限类型。
  3. 如需创建专用（非共享）公共端点，请选中**启用专用 DNS** 复选框。
  4. 点击**继续**。

4. 在**模型设置**窗格中：

  1. 从下拉列表中选择您的模型。
  2. 从下拉列表中选择模型版本。
  3. 输入模型的**流量分配比例**百分比。
  4. 点击**完成**。
  5. 对于要部署的任何其他模型，请重复上述步骤。

## 从“Model Registry”页面部署模型

在“Model Registry”页面中，您可以按如下方式将模型部署到一个或多个新的或现有的端点：

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往
   **模型** 页面。

   [前往“模型”页面](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 点击要部署的模型的名称和版本 ID 以打开其详情页面。
3. 选择**部署和测试**标签页。

   如果模型已部署到任何端点，**部署模型** (Deploy your model) 部分中会列出这些端点。
4. 点击**部署到端点**。
5. 如需将模型部署到新端点，请执行以下操作：

   如需将模型部署到现有端点，请执行以下操作：

   您可以将多个模型部署到一个端点，也可以将同一模型部署到多个端点。

  1. 选择 radio_button_checked**创建新端点**。
  2. 为新端点提供名称。
  3. 如需创建专用（非共享）公共端点，请选中**启用专用 DNS** 复选框。
  4. 点击**继续**。

  1. 选择 radio_button_checked**添加到现有端点**。
  2. 从下拉列表中选择端点。
  3. 点击**继续**。

6. 如果您将模型部署到已部署有一个或多个模型的现有端点，则必须为要部署的模型和已部署模型更新**流量分配比例**，以使所有百分比的总和为 100%。
7. 如果您要将模型部署到新端点，请接受 100 的**流量分配比例**值。否则，请为端点上所有模型调整流量拆分值，使它们的总和为 100。
8. 输入要为模型提供的**计算节点数下限**。

   这是模型始终需要可用的节点数。

   无论节点是用于处理推理负载，还是作为备用（最少）节点，您都需要为其付费，即使没有推理流量也是如此。请参阅[价格页面](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn)。

   为处理推理流量，计算节点的数量可能会按需增加，但绝不会超出节点数上限。
9. 如需使用自动扩缩，请输入 Agent Platform 可扩容到的**计算节点数上限** 。
10. 选择**机器类型** 。

    较大的机器资源将提高推理性能和增加费用。[比较可用的机器 类型](configure-compute.md#machine-types)。
11. 选择**加速器类型** 和**加速器数量** 。

    如果您在
    [导入](../model-registry/import-model.md)或
    创建模型时启用了加速器使用，则会显示此选项。

    对于加速器数量，请参阅 [GPU 表](configure-compute.md#gpus)，查看
    每个 CPU 机器类型的有效 GPU 数量。加速器数量指的是每个节点的加速器数量，而不是部署中的加速器总数。
12. 如果要使用[自定义服务 账号](../general/custom-service-account.md)进行部署，请选择
    一个服务帐号，在**服务账号**下拉框中。
13. 了解如何[更改 推理日志记录的默认设置](online-prediction-logging.md#enabling-and-disabling)。
14. 为模型点击**完成** ，当所有**流量分配比例** 百分比均正确无误时，点击**继续** 。

    随即将显示在其中部署模型的区域。此区域必须是您在其中创建模型的区域。
15. 点击**部署** 以将模型部署到端点。

## 后续步骤

- 了解如何[获取在线 推理结果](get-online-predictions.md)。
- 了解如何[更改 推理日志记录的默认设置](online-prediction-logging.md#enabling-and-disabling)。
