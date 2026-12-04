---
title: "第 6 步：清理项目"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/clean-up?hl=zh-cn
---

为避免因本教程中使用的资源导致您的 Google Cloud 账号产生费用，请[删除包含这些资源的项目](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#shutting_down_projects)，或者保留该项目但删除各个资源。

本部分介绍如何删除 Google Cloud 资源和 Git 代码库。

## 删除 Cloud Run 服务

1. 在 Google Cloud 控制台中，前往 Cloud Run。

   [转到 Cloud Run](https://console.cloud.google.com/run?hl=zh-cn)
2. 选中 `gemini-streamlit-cloudrun` 旁边的复选框。
3. 点击 delete **删除**。
4. 如需确认删除，请点击**删除**。 这也将删除服务的所有修订版本。

## 删除负载均衡器

1. 在 Google Cloud 控制台中，前往**负载均衡**页面。

   [转到“负载均衡”](https://console.cloud.google.com/networking/loadbalancing?hl=zh-cn)
2. 选中 `gemini-streamlit-app-lb` 旁边的复选框。
3. 点击 delete **删除**。
4. 选中其他所有资源（包括后端服务和 SSL 证书）旁边的复选框。
5. 点击**删除负载均衡器和所选的资源**。

## 删除 Cloud Build 触发器

1. 在 Google Cloud 控制台中，前往**触发器**页面。

   [转到“触发器”页面](https://console.cloud.google.com/cloud-build/triggers?hl=zh-cn)
2. 点击位于触发器右端的菜单（垂直省略号），然后点击**删除**。
3. 如需确认删除，请点击**删除**。

## 删除网络端点组

1. 在 Google Cloud 控制台中，前往**网络端点群组**页面。

   [前往“网络端点组”页面](https://console.cloud.google.com/compute/networkendpointgroups/list?hl=zh-cn)
2. 选中 `streamlit-app-neg` 旁边的复选框。
3. 点击 delete **删除**。
4. 如需确认删除，请点击**删除**。

## 删除预留的 IP 地址和 DNS 记录

1. 在 Google Cloud 控制台中，前往**外部 IP 地址**页面。

   [转到“外部 IP 地址”](https://console.cloud.google.com/networking/addresses?hl=zh-cn)
2. 选择 `genai-app-ip`。
3. 点击**释放静态地址**。
4. 移除为预留 IP 地址创建的 DNS 记录。您可能需要联系网域管理员才能完成此步骤。

## 删除 Git 代码库

前往您的 Git 代码库，然后依次点击**设置** > **危险可用区** > **删除此代码库**。
