---
title: "在永久性资源上运行无服务器训练作业"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-train?hl=zh-cn
---

本页面介绍如何使用 Google Cloud CLI、Agent Platform SDK for Python 和 REST API 在永久性资源上运行无服务器训练作业。

通常，在您
[创建无服务器训练作业](create-custom-job.md)时，您需要
指定作业创建和运行的计算资源。创建永久性资源后，您可以改为将无服务器训练作业配置为在该永久性资源的一个或多个资源池上运行。在永久性资源上运行自定义训练作业可以显著缩短创建计算资源时所需的作业启动时间。

## 所需的角色

如需获得在永久性资源上运行无服务器训练作业所需的权限，请让管理员向您授予项目的[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

此预定义角色包含在永久性资源上运行无服务器训练作业所需的 `aiplatform.customJobs.create` 权限。

您也可以使用[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取此权限。

## 创建在永久性资源上运行的训练作业

如需创建在永久性资源上运行的无服务器训练作业，请在遵循[创建无服务器训练作业](create-custom-job.md)的标准操作说明的基础上进行以下修改：

### gcloud

- 指定 `--persistent-resource-id` 标志并将值设置为要使用的永久性资源的 ID (`PERSISTENT_RESOURCE_ID`)。
- 指定 `--worker-pool-spec` 标志，使 `machine-type` 和 `disk-type` 的值与永久性资源中的相应资源池完全匹配。指定一个 `--worker-pool-spec` 用于单节点训练，指定多个用于分布式训练。
- 指定小于或等于相应资源池的 `replica-count` 或 `max-replica-count` 的 `replica-count`。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅
 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```transact-sql
def create_custom_job_on_persistent_resource_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    container_uri: str,
    persistent_resource_id: str,
    service_account: Optional[str] = None,
) -> None:
    aiplatform.init(
        project=project, location=location, staging_bucket=staging_bucket
    )

    worker_pool_specs = [{
        "machine_spec": {
            "machine_type": "n1-standard-4",
            "accelerator_type": "NVIDIA_TESLA_K80",
            "accelerator_count": 1,
        },
        "replica_count": 1,
        "container_spec": {
            "image_uri": container_uri,
            "command": [],
            "args": [],
        },
    }]

    custom_job = aiplatform.CustomJob(
        display_name=display_name,
        worker_pool_specs=worker_pool_specs,
        persistent_resource_id=persistent_resource_id,
    )

    custom_job.run(service_account=service_account)
```

### REST

- 指定 `persistent_resource_id` 参数，并将值设置为要使用的永久性资源的 ID (`PERSISTENT_RESOURCE_ID`)。
- 指定 `worker_pool_specs` 参数，使每个资源池的 `machine_spec` 和 `disk_spec` 值与永久性资源中的相应资源池完全匹配。指定一个 `machine_spec` 用于单节点训练，指定多个用于分布式训练。
- 指定一个小于或等于相应资源池的 `replica_count` 或 `max_replica_count` 的 `replica_count`，该数量不包括在该资源池上运行的任何其他作业的副本数。

## 后续步骤

- [了解永久性资源](persistent-resource-overview.md)。
- [创建和使用永久性资源](persistent-resource-create.md)。
- [获取永久性资源的相关信息](persistent-resource-get.md)。
- [重新启动永久性资源](persistent-resource-reboot.md)。
- [删除永久性资源](persistent-resource-delete.md)。
