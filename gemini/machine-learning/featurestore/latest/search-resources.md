---
title: "搜索 Vertex AI Feature Store 资源"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/search-resources?hl=zh-cn
---

您可以使用 Vertex AI Feature Store 中的高级搜索功能来搜索在线存储区实例、特征视图及特征。

搜索结果中包含以下资源：

- 您拥有读取权限的 Vertex AI Feature Store 资源。
- 与特征组和特征相关联，但不直接与 BigQuery 数据源相关联的特征视图。这些特征视图的元数据不会在 Knowledge Catalog 中进行管理，也不会包含在搜索结果中。

## 准备工作

在 Vertex AI Feature Store 中使用高级搜索功能之前，您必须先完成以下步骤：

1. 启用 Dataplex API（如果尚未启用）。

   **启用 API 所需的角色**

   如需启用 API，您需要拥有 `serviceusage.services.enable` 权限。如果您是项目创建者，则可能已通过 Owner 角色 (`roles/owner`) 获得此权限。否则，您可以通过 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 获得此权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

   [启用 API](https://console.cloud.google.com/apis/enableflow?apiid=dataplex.googleapis.com&hl=zh-cn)
2. 确保您在相应项目中拥有以下 IAM 权限：

   `dataplex.projects.search`

     请注意，您无需在要纳入搜索范围的所有项目中都拥有此权限。

## 搜索资源

如需搜索 Vertex AI Feature Store 资源，请按以下步骤操作：

### 控制台

1. 前往**高级搜索**页面。

   [前往“高级搜索”](https://console.cloud.google.com/vertex-ai/feature-store/advanced-search?hl=zh-cn)。
2. 输入以下搜索参数：

  - **关键字**：可选。输入搜索关键字，以便根据资源名称或元数据进行搜索。
  - **资源类型**：点击要搜索的资源类型。可用选项包括：

    - **全部** - 在搜索结果中包含在线存储区、特征视图和特征组。
    - **在线存储区** - 仅在搜索结果中包含在线存储区实例。您可以选择一种**存储类型**，以根据在线传送类型过滤搜索结果。
    - **特征视图** - 仅在搜索结果中包含特征视图。您可以选择提供一个**特征名称**来过滤搜索结果，以使其仅包含与该特征名称关联的特征视图。
    - **特征组** - 仅在搜索结果中包含特征组。您可以选择提供一个**特征名称**，以根据特征组中特征的名称来过滤搜索结果。

  - **搜索所有项目**：如需搜索所有 Google Cloud项目中的资源，请选中此复选框。如需仅搜索所选项目中的资源，请取消选中该复选框。

3. 点击**搜索**。

   如需在 Knowledge Catalog 中查看资源的元数据，请点击搜索结果中相应资源的名称，然后点击**在 Dataplex 中查看**。
