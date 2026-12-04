---
title: "在线传送类型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types?hl=zh-cn
---

Vertex AI Feature Store 提供了以下类型的在线传送，可用于传送特征以进行在线预测：

- [Bigtable 在线传送](../../../index.md#bigtable_serving)
- [优化的在线传送](../../../index.md#optimized_serving)（[已弃用](../../../index.md#optimized_serving)），您可以选择以下配置之一：

  - [通过公共端点进行优化的在线传送](../../../index.md#optimized_public)
  - [通过 Private Service Connect 端点进行优化的在线传送](../../../index.md#optimized_private)

## Bigtable 在线传送

Bigtable 在线传送适用于具有高数据耐用性的大量数据（大约为 TB 级数据）。Bigtable 在线传送支持为其特征视图执行[预定数据同步和持续数据同步](create-featureview.md#sync_featuredata)。

请注意，Bigtable 在线传送不支持嵌入管理。如果您想管理和提供嵌入，请使用 [Vector Search](../../../build/vector-search/overview.md)。

如需使用 Bigtable 在线传送，您需要执行以下步骤：

1. [为 Bigtable 在线传送创建在线存储区。](create-onlinestore.md#create_fos_bigtable)
2. [创建特征视图实例。](create-featureview.md)
3. [使用 Bigtable 在线传送提取特征值。](serve-feature-values.md#bigtable_serving)

## 优化的在线传送

> Gemini Enterprise Agent Platform Feature Store 优化在线传送已弃用。
>  自 2026 年 5 月 17 日起，我们将不再添加新功能，只会提供关键补丁。此功能将于 2027 年 2 月 17 日完全停用，届时 API 将不再可用。
>
>
>
>
> 如需改进延迟时间和费用优化，请迁移到 [Bigtable 在线传送](online-serving-types.md#bigtable_serving)。
>  如需高效存储和提供嵌入，请使用专门构建的 [Vector Search](../../../build/vector-search/overview.md)。

借助优化的在线传送，您可以从公共端点或 Private Service Connect 端点传送特征值。

为优化的在线传送创建的所有网店实例都支持嵌入管理。

优化后的在线传送支持安排数据同步，但不支持为特征视图进行持续数据同步。如果您想使用持续数据同步功能将数据从 BigQuery 数据源近乎实时地同步到特征视图，请使用 Bigtable 在线传送。

### 通过公共端点进行优化的在线传送

默认情况下，为优化的在线传送创建的在线存储区可让您通过公共端点传送特征。如需使用通过公共端点进行优化的在线传送，您需要执行以下步骤：

1. [为通过公共端点进行优化的在线传送创建在线存储区。](create-onlinestore.md#create_fos_optimized_public)
2. [创建特征视图实例。](create-featureview.md)
3. [使用优化的在线传送从公共端点提取特征值。](serve-feature-values.md#optimized_serving_public)

### 通过 Private Service Connect 端点进行优化的在线传送

Private Service Connect 端点是专用服务端点。如需使用通过 Private Service Connect 端点进行优化的在线传送，您需要执行以下步骤：

1. [为通过 Private Service Connect 端点进行优化的在线传送创建在线存储区。](create-onlinestore.md#create_fos_optimized_private)
2. [创建特征视图实例。](create-featureview.md)
3. [使用优化的在线传送从 Private Service Connect 端点提取特征值。](serve-feature-values.md#optimized_serving_private)

## 设置在线传送以传送 null 特征值或仅传送非 null 特征值

在线传送期间，如果您只想传送最新的特征值（包括 null 值），则必须使用以下设置：

1. 通过创建将 `dense` 参数设置为 `true` 的特征组来[注册特征数据源](create-featuregroup.md)。
2. 在[创建在线存储区实例](create-onlinestore.md)时，选择 Bigtable 在线传送。
3. 在[创建特征视图](create-featureview.md)时，使用 `cron` 参数设置预定的数据同步。

如果您在设置特征数据源和在线传送时使用任何其他配置，Vertex AI Feature Store 将仅传送最新的非 null 特征值。如果特征的最新值为 null，则 Vertex AI Feature Store 会传送该特征最新的非 null 历史值。如果没有非 null 历史值，Vertex AI Feature Store 会将 null 作为特征值进行传送。

## 后续步骤

- 了解如何[创建在线存储区实例](create-onlinestore.md)。
- 了解如何[创建特征视图](update-feature.md)。
- 了解如何[传送特征值](serve-feature-values.md)。
