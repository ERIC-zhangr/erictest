---
title: "智能体检索中的客户管理的加密密钥 (CMEK)"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/cmek?hl=zh-cn
---

智能体检索（以前称为 Vector Search 2.0）允许您使用通过 [Cloud Key Management Service](https://docs.cloud.google.com/kms/docs/key-management-service?hl=zh-cn) 管理的加密密钥来保护静态数据。通过此集成，您可以控制用于加密核心客户内容的密钥，包括轮替和撤消这些密钥。

默认情况下，数据使用 Google 管理的平台默认设置进行加密。CMEK 可让您直接控制加密密钥。

> **注意** ：不支持手动和自动重新加密（在不停机的情况下将核心内容重新封装到新密钥版本）。

如需了解详情，请参阅[客户管理的加密密钥 (CMEK)](../../machine-learning/general/cmek.md) 文档。

## 前提条件和限制条件

如需将 CMEK 与[集合](collections/collections.md)搭配使用，必须满足以下前提条件和限制：

- Cloud KMS 密钥必须与它所保护的[集合](collections/collections.md)位于同一 Google Cloud 区域。例如，`us-central1` 区域中的集合必须使用位于 `us-central1` 的 Cloud KMS 密钥。
- 您必须向 Per-Product-Per-Project (P4) 服务账号授予 Cloud KMS 密钥的 `cryptoKeyEncrypterDecrypter` 角色。P4 服务账号采用以下格式：`service-${CONSUMER_PROJECT_NUMBER}@gcp-sa-vectorsearch.iam.gserviceaccount.com`

> **警告**： 不得立即删除之前的密钥版本，以免加密数据丢失。保留至少 30 天。

## 创建受 CMEK 保护的集合

满足所有前提条件后，您可以使用 gcloud CLI、REST API 或 Python SDK 创建启用了 CMEK 的新集合。

### 使用 gcloud CLI

使用 `--kms-key` 参数指定 Cloud KMS 密钥的完全限定资源 ID：

```transact-sql
gcloud vector-search collections create [COLLECTION_ID] \
    --kms-key projects/[KMS_PROJECT_ID]/locations/[REGION]/keyRings/[KEY_RING]/cryptoKeys/[KEY]
```

### 使用 REST API

在 `POST` 请求的正文中添加 `encryption_spec`：

```restructuredtext
{
  "encryption_spec": {
    "crypto_key_name": "projects/[PROJECT_ID]/locations/[REGION]/keyRings/[KEY_RING]/cryptoKeys/[KEY]"
  }
}
```

### 使用 Python SDK

使用 Python SDK：

```python

request = vectorsearch_v1beta.CreateCollectionRequest(
    parent=f"projects/{PROJECT_ID}/locations/{LOCATION}",
    collection_id=collection_id,
    collection={
        "data_schema": {...},
        "vector_schema": {...},
        # Specifies the customer-managed encryption key spec for a Collection
        "encryption_spec": {
            "crypto_key_name": f"projects/{PROJECT_ID}/locations/{LOCATION}/keyRings/{KEY_RING}/cryptoKeys/{KEY}"
        }
    },
)

operation = vector_search_service_client.create_collection(request=request)
operation.result()
```

## 将数据对象从非 CMEK 集合迁移到启用了 CMEK 的集合

无法为现有集合启用 CMEK。您必须改为将数据对象迁移到启用了 CMEK 的新集合中。

为此，请执行以下操作：

1. 将数据对象从现有集合导出到 Cloud Storage 存储桶。
2. [创建](cmek.md#create)启用了 CMEK 的新集合。
3. [将数据对象导入](data-objects/data-objects.md#import)集合。

## 密钥轮替

在 Cloud KMS 中轮替密钥时，新数据会使用主密钥版本进行加密，而现有数据仍会使用先前版本进行加密。如需了解详情，请参阅[密钥轮替](https://cloud.google.com/kms/docs/key-rotation?hl=zh-cn)。

## 密钥撤消

撤消或停用密钥会立即停用集合。关联的 ANN 索引会自动取消部署，并且内存中的数据会被清除。对该集合执行的读取、写入和搜索操作将会失败。

如果密钥恢复，集合不会自动重新启用。

> **注意**： 如需紧急恢复，请与支持团队联系。如果密钥在撤消后 7 天内恢复，则数据可恢复。

## CMEK 支持的资源

CMEK 涵盖的 Gemini Enterprise Agent Platform 资源如下。
CMEK 对预览版功能的支持也处于预览版状态。

| 资源 | 已加密材料 | 文档链接 |
| --- | --- | --- |
| [数据集](../../reference/rest/v1/projects.locations.datasets.md) | `DataItems` 和 `Annotations` 的所有用户导入的数据（例如文本内容）。 用户创建的内容，例如 `AnnotationSpecs, ColumnSpecs`。 | [创建用于训练分类和回归模型的数据集](https://docs.cloud.google.com/vertex-ai/docs/tabular-data/classification-regression/create-dataset?hl=zh-cn) [创建用于训练预测模型的数据集](https://docs.cloud.google.com/vertex-ai/docs/tabular-data/forecasting/create-dataset?hl=zh-cn) |
| [索引](../../reference/rest/v1/projects.locations.indexes.md) | 用于 Gemini Enterprise Agent Platform 上的 Vector Search 索引的所有数据文件，存储在 Cloud Storage、Pub/Sub 和内部存储空间中。必须使用相同的密钥创建索引和 IndexEndpoint。 集合中的所有索引都必须使用相同的密钥创建。 | [在 Vector Search 中管理索引](https://docs.cloud.google.com/vertex-ai/docs/vector-search/create-manage-index?hl=zh-cn)： [在 Vector Search 中管理索引 2](https://docs.cloud.google.com/vertex-ai/docs/vector-search-2/indexes/indexes?hl=zh-cn) |
| [合集](collections/collections.md) | *集合*用于存储相关数据对象。 | [在 Vector Search 2 中管理集合](https://docs.cloud.google.com/vertex-ai/docs/vector-search-2/collections/collections?hl=zh-cn) |
| [DataObjects](data-objects/data-objects.md) | 集合将数据存储为单独的 JSON 对象，称为数据对象。 | [在 Vector Search 2 中管理数据对象](https://docs.cloud.google.com/vertex-ai/docs/vector-search-2/data-objects/data-objects?hl=zh-cn) |
