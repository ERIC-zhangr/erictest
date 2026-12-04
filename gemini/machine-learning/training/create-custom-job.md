---
title: "创建无服务器训练作业"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job?hl=zh-cn
---

无服务器训练作业（Agent Platform API 中的 `CustomJob` 资源）是在 Gemini Enterprise Agent Platform 中运行自定义机器学习 (ML) 训练代码的基本方法。

## 提交作业之前

在 Agent Platform 中创建 `CustomJob` 之前，您必须创建一个 Python 训练应用或自定义容器映像来定义要在 Agent Platform 上运行的训练代码和依赖项。

我们建议您使用 Google Cloud CLI 的自动封装功能（如[本指南后面部分](../../index.md#create)所述），在本地机器上通过代码创建 Docker 容器映像，将此容器映像推送到 Artifact Registry，并创建 `CustomJob`，所有这些操作都通过一个命令完成。

否则，您必须手动创建 [Python 训练应用](create-python-pre-built-container.md)或[自定义容器映像](create-custom-container.md)。

如果您不确定选择哪个选项，请参阅[训练代码要求](code-requirements.md)了解详情。

## 自定义作业包含的内容

创建自定义作业时，您需要指定 Agent Platform 运行训练代码所需的设置，包括：

- 用于单节点训练的一个工作器池 ([`WorkerPoolSpec`](../../reference/rest/v1/CustomJobSpec.md#workerpoolspec))，或用于分布式训练的多个工作器池
- 用于配置作业调度的可选设置 ([`Scheduling`](../../reference/rest/v1/CustomJobSpec.md#scheduling))、[为训练代码设置特定的环境变量](code-requirements.md#environment-variables)、[使用自定义服务账号](../general/custom-service-account.md)和[使用 VPC 网络对等互连](../general/vpc-peering.md)

在工作器池中，您可以指定以下设置：

- [机器类型和加速器](configure-compute.md)
- [工作器池运行的训练代码的配置](configure-container-settings.md)：Python 训练应用 ([`PythonPackageSpec`](../../reference/rest/v1/CustomJobSpec.md#pythonpackagespec)) 或自定义容器 ([`ContainerSpec`](../../reference/rest/v1/CustomJobSpec.md#containerspec))

您还可以将自定义作业配置为在永久性资源上运行，而不是在作业启动期间创建新的计算资源。如需详细了解永久性资源，请参阅[永久性资源概览](persistent-resource-overview.md)。

## 配置分布式训练

您可以通过指定多个工作器池，为分布式训练分布式训练配置 `CustomJob`。

此页面上的大多数示例均为使用一个工作器池的单副本训练作业。要修改它们以进行分布式训练，请执行以下操作：

- 使用第一个工作器池配置主副本，并将副本计数设置为 1。
- [添加更多工作器池](distributed-training.md#additional-worker-pools)来配置工作器副本、参数服务器副本或评估器副本（如果您的机器学习框架支持分布式训练的这些额外集群任务）。

详细了解如何[使用分布式训练](distributed-training.md)。

## 创建 `CustomJob`

要创建 `CustomJob`，请按照以下标签页之一中的说明操作，具体取决于您要使用的工具。如果您使用 gcloud CLI，则可以使用单条命令将本地机器上的训练代码自动打包到 Docker 容器映像中，并将该容器映像推送到 Artifact Registry，然后创建 `CustomJob`。其他选项假定您已[创建 Python 训练应用或自定义容器映像](../../index.md#before)。

### gcloud

以下示例使用 [`gcloud ai custom-jobs create` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create?hl=zh-cn)。

如果您的训练代码在本地计算机上，我们建议您按照[使用自动封装](../../index.md#autopackaging)部分进行操作。或者，如果您已[创建 Python 训练应用或自定义容器映像](../../index.md#before)，请直接跳到[无自动封装](../../index.md#without-autopackaging)部分。

### 使用自动封装

如果您的本地计算机上有训练代码，则可以使用单个命令执行以下操作：

- 根据您的代码构建自定义 Docker 映像。
- 将该映像推送到 Artifact Registry。
- 根据映像启动 `CustomJob`。

结果类似于使用任何其他自定义容器创建 `CustomJob`：如果此命令对工作流来说很方便，您可以使用此版本的命令。

#### 准备工作

由于此版本的命令会构建和推送 Docker 映像，因此您必须在本地计算机上执行以下配置：

1. [安装 Docker Engine。](https://docs.docker.com/engine/install/)
2. 如果您使用的是 Linux，请[配置 Docker，以便可以在没有 `sudo` 的情况下运行它](https://docs.docker.com/engine/install/linux-postinstall/#manage-docker-as-a-non-root-user)。
3. 启用 Artifact Registry API（如果尚未启用）。

   **启用 API 所需的角色**

   如需启用 API，您需要拥有 `serviceusage.services.enable` 权限。如果您创建了项目，则可能已经通过 Owner 角色 (`roles/owner`) 拥有此权限。否则，您可以通过 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 获得此权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

   [启用 API](https://console.cloud.google.com/apis/enableflow?apiid=artifactregistry.googleapis.com&hl=zh-cn)
4. [为 Docker 配置身份验证](https://docs.cloud.google.com/artifact-registry/docs/docker/store-docker-container-images?hl=zh-cn#auth)，以便将 Docker 映像推送到 Artifact Registry：

   ```bash
   gcloud auth configure-docker
   ```

#### 构建并推送 Docker 映像，然后创建 `CustomJob`

以下命令基于预构建的训练容器映像和本地 Python 代码构建 Docker 映像，将该映像推送到 Artifact Registry，然后创建 `CustomJob`。

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=EXECUTOR_IMAGE_URI,local-package-path=WORKING_DIRECTORY,script=SCRIPT_PATH
```

请替换以下内容：

- `LOCATION`：将运行容器或 Python 软件包的区域。
- `JOB_NAME`：必填。`CustomJob` 的显示名称。
- `MACHINE_TYPE`：机器类型。请参阅[可用于训练的机器类型](configure-compute.md)。
- `REPLICA_COUNT`：要使用的工作器副本的数量。在大多数情况下，对于[第一个工作器池](../../index.md#configure_distributed_training)，请设置为 `1`。
- `EXECUTOR_IMAGE_URI`：运行所提供代码的容器映像的 URI。请参阅[可用于训练的预构建容器](pre-built-containers.md)。

  此映像充当您使用此命令构建的新 Docker 映像的基础映像。
- `WORKING_DIRECTORY`：本地文件系统中的目录，包含运行训练代码的入口点脚本（请参阅以下列表项）。

  您可以使用该脚本的父级目录或更高级别的目录。为了指定完全限定的 Python 模块名称，您可能需要使用更高级别的目录（请参阅下面的列表项）。如果更高级层的目录包含 `requirements.txt` 或 `setup.py`，您可能还需要使用更高级别目录。如需了解详情，请参阅[安装依赖项](../../index.md#install-dependencies)。

  请注意即使您指定更高级别的目录，此命令也会将入口点脚本的父目录复制到 Docker 映像。
- `SCRIPT_PATH`：相对于本地文件系统上的 `WORKING_DIRECTORY` 的路径，指向作为训练代码入口点的脚本。该脚本可以是 Python 脚本（以 `.py` 结尾）或 Bash 脚本。

  例如，如果要运行 `/hello-world/trainer/task.py` 且 `WORKING_DIRECTORY` 为 `/hello-world`，请使用 `trainer/task.py` 作为此值。

  ##### 使用 `python-module`，而不要使用 `script`

  您可以选择将 `script=SCRIPT_PATH` 替换为 `python-module=PYTHON_MODULE`，以指定 `WORKING_DIRECTORY` 中 Python 模块的名称，以作为训练的入口点运行。例如，您可以指定 `python-module=trainer.task`，而不是 `script=trainer/task.py`。

  在这种情况下，生成的 Docker 容器会将代码[作为模块加载](https://docs.python.org/3/using/cmdline.html#cmdoption-m)而不是加载脚本。如果您的入口点脚本在 `WORKING_DIRECTORY` 中导入其他 Python 模块，则建议您使用此选项。

#### 安装依赖项

使用自动封装功能时，您可以按照与使用 gcloud CLI 的 `local-run` 命令相同的方式在容器中安装 Python 依赖项。如需了解安装 Python 依赖项的各种方法，请参阅 `local-run` 命令指南的[安装依赖项](containerize-run-code-local.md#dependencies)部分。

使用自动封装时，指定依赖项的语法与使用 `local-run` 命令时略有不同。您必须在 `--worker-pool-spec` 标志的值中使用选项，而不是使用命令行标志来指定依赖项。此外，这些选项中的值必须用分号（而不是逗号）分隔。。具体而言，语法：

- 使用 `--worker-pool-spec` 标志的值中的 `local-package-path` 选项，而不是 `local-run` 命令的 `--local-package-path` 标志。如果您使用此选项指定的工作目录包含 `requirements.txt` 或 `setup.py` 文件，则自动封装功能会根据此文件安装依赖项。

  上面的示例演示了此语法。
- （可选）在 `--worker-pool-spec` 标志的值中使用 `requirements` 选项，而不是 `--requirements` 标志。请勿使用逗号分隔 PyPI 依赖项，而是使用分号。
- （可选）在 `--worker-pool-spec` 标志的值中使用 `extra-packages` 选项，而不是 `--extra-packages` 标志。请勿使用逗号分隔本地依赖项，而是使用分号。
- （可选）在 `--worker-pool-spec` 标志的值中使用 `extra-dirs` 选项，而不是 `--extra-dirs` 标志。请勿使用逗号分隔目录路径，而是使用分号。

以下示例展示了如何使用所有可选技术安装依赖项。（您可以指定其中的任何子集。）为了演示分号语法，该示例为每个选项指定了两个值。要缩短示例的长度，请将其他 `--worker-pool-spec` 选项替换为 `[...]`。

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=[...],requirements=PYPI_DEP_1;PYPI_DEP_2,extra-packages=LOCAL_DEP_1;LOCAL_DEP_2,extra-dirs=EXTRA_DIR_1;EXTRA_DIR_2
```

如需了解这些占位符的适当值，请参阅 `local-run` 命令指南中的“安装依赖项”。

### 不自动封装

如果您不使用自动封装，则可以使用类似于以下其中一项的命令创建 `CustomJob`。根据您[是创建 Python 训练应用还是自定义容器映像](../../index.md#before)，选择以下标签页之一：

### Python 训练应用

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --python-package-uris=PYTHON_PACKAGE_URIS \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=EXECUTOR_IMAGE_URI,python-module=PYTHON_MODULE
```

替换以下内容：

- `LOCATION`：将运行容器或 Python 软件包的区域。
- `JOB_NAME`：必填。`CustomJob` 的显示名称。
- `PYTHON_PACKAGE_URIS`：以逗号分隔的 Cloud Storage URI 列表，指定作为训练程序的 Python 软件包文件及其从属软件包。软件包 URI 的数量上限为 100。
- `MACHINE_TYPE`：机器类型。请参阅[可用于训练的机器类型](configure-compute.md)。
- `REPLICA_COUNT`：要使用的工作器副本的数量。在大多数情况下，对于[第一个工作器池](../../index.md#configure_distributed_training)，请设置为 `1`。
- `EXECUTOR_IMAGE_URI`：运行所提供代码的容器映像的 URI。请参阅[可用于训练的预构建容器](pre-built-containers.md)。
- `PYTHON_MODULE`：安装软件包后要运行的 Python 模块名称。

### 自定义容器映像

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI
```

替换以下内容：

- `LOCATION`：将运行容器或 Python 软件包的区域。
- `JOB_NAME`：必填。`CustomJob` 的显示名称。
- `MACHINE_TYPE`：机器类型。请参阅[可用于训练的机器类型](configure-compute.md)。
- `REPLICA_COUNT`：要使用的工作器副本的数量。在大多数情况下，对于[第一个工作器池](../../index.md#configure_distributed_training)，请设置为 `1`。
- `CUSTOM_CONTAINER_IMAGE_URI`：要在每个工作器副本上运行的容器映像的 Artifact Registry 或 Docker Hub URI。

### 分布式训练

如需执行[分布式训练](configure-container-settings.md)，您需要为作业配置多个副本。例如，使用 Google Cloud CLI 时，您可以多次指定 `--worker-pool-spec` 标志。

如果您使用自动封装，则必须仅指定 `local-package-path`、`script` 以及与第一个工作器池中的自动封装相关的其他选项。在后续工作器池中省略与训练代码相关的字段，所有字段都将使用通过自动封装构建的相同训练容器。

例如，以下命令会调整前面的自动封装示例以使用第二个工作器池：

```carbon
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=EXECUTOR_IMAGE_URI,local-package-path=WORKING_DIRECTORY,script=SCRIPT_PATH \
  --worker-pool-spec=machine-type=SECOND_POOL_MACHINE_TYPE,replica-count=SECOND_POOL_REPLICA_COUNT
```

如果您不使用自动封装，请完全独立地指定每个工作器池；请勿省略任何字段。

以下命令调整了之前的示例以使用第二个工作器池：

### Python 训练应用

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --python-package-uris=PYTHON_PACKAGE_URIS \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=EXECUTOR_IMAGE_URI,python-module=PYTHON_MODULE \
  --worker-pool-spec=machine-type=SECOND_POOL_MACHINE_TYPE,replica-count=SECOND_POOL_REPLICA_COUNT,executor-image-uri=SECOND_POOL_EXECUTOR_IMAGE_URI,python-module=SECOND_POOL_PYTHON_MODULE
```

> **注意**：在这种情况下，每个工作器池使用相同的 Python 软件包 URI。

### 自定义容器映像

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI \
  --worker-pool-spec=machine-type=SECOND_POOL_MACHINE_TYPE,replica-count=SECOND_POOL_REPLICA_COUNT,container-image-uri=SECOND_POOL_CUSTOM_CONTAINER_IMAGE_URI
```

### 高级配置

如果您想指定前面示例中未提供的配置选项，则可以使用 `--config` 标志指定本地环境中的 `config.yaml` 文件的路径，该文件包含 [`CustomJobSpec`](../../reference/rest/Shared.Types/CustomJobSpec.md) 的字段。例如：

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --config=config.yaml
```

请参阅 [`config.yaml` 文件示例](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create?hl=zh-cn#--config)。

### 控制台

在 Google Cloud 控制台中，您无法直接创建 `CustomJob` 资源。
但是，您可以创建一个用于创建 `CustomJob` 的 `TrainingPipeline` 资源。

以下说明介绍了如何创建 `TrainingPipeline`，用于创建 `CustomJob` 且不执行其他操作。如果您想要使用其他 `TrainingPipeline` 功能（例如使用代管式数据集进行训练或在训练结束时创建 `Model` 资源），请参阅[创建训练流水线](create-training-pipeline.md)。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**训练流水线**页面。

   [转到“训练流水线”](https://console.cloud.google.com/agent-platform/training/training-pipelines?hl=zh-cn)
2. 点击 **add_box 创建**以打开**训练新模型**窗格。
3. 在**训练方法**步骤中，指定以下设置：

   点击**继续**。

  1. 在**数据集**下拉列表中，选择**无代管式数据集**。
  2. 选择**自定义训练（高级）**。

4. 在**模型详情**步骤中，选择**训练新模型**或**训练新版本**。如果您选择训练新模型，请为模型输入一个名称 `MODEL_NAME`。点击**继续**。
5. 在**训练容器**步骤中，指定以下设置：

   点击**继续**。

  1. 选择[要使用**预构建容器**还是**自定义容器**](custom-training-methods.md#pre-built-custom)进行训练。
  2. 根据您的选择，执行以下相应操作：

    - 如果要使用预构建容器进行训练，请向 Agent Platform 提供使用您上传到 Cloud Storage 的训练软件包所需的信息：

      1. 使用**模型框架**和**模型框架版本**下拉列表指定要使用的[预构建容器](pre-built-containers.md)。
      2. 在**软件包位置**字段中，指定[您创建并上传的 Python 训练应用](create-python-pre-built-container.md)的 Cloud Storage URI。此文件通常以 `.tar.gz` 结尾。
      3. 在 **Python 模块**字段中，输入[训练应用的入口点的模块名称](create-python-pre-built-container.md#python-modules)。

    - 如果要使用[自定义容器进行训练](create-custom-container.md)，请在**容器映像**字段中指定容器映像的 Artifact Registry 或 Docker Hub URI。

  3. 在 **Model output directory** 字段中，您可以指定您有权访问的存储桶中的目录的 Cloud Storage URI。目录不需要已经存在。

     此值会在 [`baseOutputDirectory` API 字段](../../reference/rest/Shared.Types/CustomJobSpec.md#FIELDS.base_output_directory)中传递给 Agent Platform，该字段设置[训练应用在其运行时可以访问的几个环境变量](code-requirements.md#environment-variables)。
  4. **可选**：在**参数**字段中，您可以指定 Agent Platform 开始运行训练代码时使用的参数。所有参数的总长度上限为 10 万个字符。这些参数的行为因您使用的容器类型而异：

    - 如果您使用的是预构建容器，Agent Platform 会将参数作为命令行标志传递给 **Python 模块**。
    - 如果您使用的是自定义容器，则 Agent Platform 会[使用参数替换容器的 `CMD` 指令](configure-container-settings.md#configure)。

6. 在**超参数调节**步骤中，确保未选中**启用超参数调节**复选框。点击**继续**。
7. 在**计算和价格**步骤中，指定以下设置：

   点击**继续**。

  1. 在**区域**下拉列表中，选择一个[支持自定义训练的区域](../general/locations.md)。
  2. 在**工作器池 0** 部分中，指定用于训练的[计算资源](configure-compute.md)。

     如果指定加速器，请[确保所选加速器类型在所选区域可用](../general/locations.md#region_considerations)。

     如果您要执行[分布式训练](distributed-training.md)，则点击 **Add more worker pools**，并为您需要的每个额外工作器池指定一组额外的计算资源。

8. 在**预测容器**步骤中，选择 **No prediction container**。
9. 点击**开始训练**以启动无服务器训练流水线。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：将运行容器或 Python 软件包的区域。
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `JOB_NAME`：必填。`CustomJob` 的显示名称。
- 定义自定义训练作业：

  - `MACHINE_TYPE`：机器类型。请参阅[可用于训练的机器类型](configure-compute.md)。
  - `ACCELERATOR_TYPE`：（可选）附加到作业的加速器类型。
  - `ACCELERATOR_COUNT`：（可选）附加到作业的加速器数量。
  - `DISK_TYPE`：（可选）用于作业的启动磁盘类型：`pd-standard`（默认）或 `pd-ssd`。[详细了解磁盘类型](https://docs.cloud.google.com/compute/docs/disks?hl=zh-cn#disk-types)。
  - `DISK_SIZE`：（可选）用于作业的启动磁盘大小（以 GB 为单位）。默认值为 100。
  - `REPLICA_COUNT`：要使用的工作器副本的数量。在大多数情况下，对于[第一个工作器池](../../index.md#configure_distributed_training)，请设置为 `1`。
  - 如果训练应用在自定义容器中运行，请指定以下内容：

    - `CUSTOM_CONTAINER_IMAGE_URI`：要在每个工作器副本上运行的容器映像的 Artifact Registry 或 Docker Hub URI。
      /li>
    - `CUSTOM_CONTAINER_COMMAND`：（可选）启动容器时要调用的命令。此命令会替换容器的默认入口点。
    - `CUSTOM_CONTAINER_ARGS`：（可选）启动容器时要传递的参数。

  - 如果训练应用是在预构建容器中运行的 Python 软件包，请指定以下内容：

    - `EXECUTOR_IMAGE_URI`：运行所提供代码的容器映像的 URI。请参阅[可用于训练的预构建容器](pre-built-containers.md)。
    - `PYTHON_PACKAGE_URIS`：以逗号分隔的 Cloud Storage URI 列表，指定作为训练程序的 Python 软件包文件及其从属软件包。软件包 URI 的数量上限为 100。
    - `PYTHON_MODULE`：安装软件包后要运行的 Python 模块名称。
    - `PYTHON_PACKAGE_ARGS`：（可选）要传递给 Python 模块的命令行参数。

  - 了解[作业调度选项](../../reference/rest/v1/CustomJobSpec.md#Scheduling)。
  - `TIMEOUT`：（可选）作业的最长运行时间。

- 指定要应用于此自定义作业的任何标签的 `LABEL_NAME` 和 `LABEL_VALUE`。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs
```

请求 JSON 正文：

```
{
  "displayName": "JOB_NAME",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": MACHINE_TYPE,
          "acceleratorType": ACCELERATOR_TYPE,
          "acceleratorCount": ACCELERATOR_COUNT
        },
        "replicaCount": REPLICA_COUNT,
        "diskSpec": {
          "bootDiskType": DISK_TYPE,
          "bootDiskSizeGb": DISK_SIZE
        },

        // Union field task can be only one of the following:
        "containerSpec": {
          "imageUri": CUSTOM_CONTAINER_IMAGE_URI,
          "command": [
            CUSTOM_CONTAINER_COMMAND
          ],
          "args": [
            CUSTOM_CONTAINER_ARGS
          ]
        },
        "pythonPackageSpec": {
          "executorImageUri": EXECUTOR_IMAGE_URI,
          "packageUris": [
            PYTHON_PACKAGE_URIS
          ],
          "pythonModule": PYTHON_MODULE,
          "args": [
            PYTHON_PACKAGE_ARGS
          ]
        }
        // End of list of possible types for union field task.
      }
      // Specify one workerPoolSpec for single replica training, or multiple workerPoolSpecs
      // for distributed training.
    ],
    "scheduling": {
      "timeout": TIMEOUT
    }
  },
  "labels": {
    LABEL_NAME_1": LABEL_VALUE_1,
    LABEL_NAME_2": LABEL_VALUE_2
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs" | Select-Object -Expand Content
```

响应包含有关规范的信息以及 `JOB_ID`。

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID",
  "displayName": "JOB_NAME",
  "trainingTaskInputs": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "n1-standard-4"
        },
        "replicaCount": "1",
        "pythonPackageSpec": {
          "executorImageUri": "us-docker.pkg.dev/vertex-ai/training/training-tf-cpu.2-1:latest",
          "packageUris": [
            "gs://BUCKET_NAME/training/hello-custom-training-1.0.tar.gz"
          ],
          "pythonModule": "trainer.task",
          "args": [
            "--model-dir=gs://BUCKET_NAME/output/"
          ]
        }
      }
    ]
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-09-15T19:09:54.342080Z",
  "startTime": "2020-09-15T19:13:42.991045Z",
}
```

### Java

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../start/client-libraries.md)中的 Java 设置说明执行操作。

 如需了解详情，请参阅 [Agent Platform Java API 参考文档](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1?hl=zh-cn)。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```java
import com.google.cloud.aiplatform.v1.AcceleratorType;
import com.google.cloud.aiplatform.v1.ContainerSpec;
import com.google.cloud.aiplatform.v1.CustomJob;
import com.google.cloud.aiplatform.v1.CustomJobSpec;
import com.google.cloud.aiplatform.v1.JobServiceClient;
import com.google.cloud.aiplatform.v1.JobServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.MachineSpec;
import com.google.cloud.aiplatform.v1.WorkerPoolSpec;
import java.io.IOException;

// Create a custom job to run machine learning training code in Vertex AI
public class CreateCustomJobSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "PROJECT";
    String displayName = "DISPLAY_NAME";

    // Vertex AI runs your training application in a Docker container image. A Docker container
    // image is a self-contained software package that includes code and all dependencies. Learn
    // more about preparing your training application at
    // https://cloud.google.com/vertex-ai/docs/training/overview#prepare_your_training_application
    String containerImageUri = "CONTAINER_IMAGE_URI";
    createCustomJobSample(project, displayName, containerImageUri);
  }

  static void createCustomJobSample(String project, String displayName, String containerImageUri)
      throws IOException {
    JobServiceSettings settings =
        JobServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();
    String location = "us-central1";

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (JobServiceClient client = JobServiceClient.create(settings)) {
      MachineSpec machineSpec =
          MachineSpec.newBuilder()
              .setMachineType("n1-standard-4")
              .setAcceleratorType(AcceleratorType.NVIDIA_TESLA_T4)
              .setAcceleratorCount(1)
              .build();

      ContainerSpec containerSpec =
          ContainerSpec.newBuilder().setImageUri(containerImageUri).build();

      WorkerPoolSpec workerPoolSpec =
          WorkerPoolSpec.newBuilder()
              .setMachineSpec(machineSpec)
              .setReplicaCount(1)
              .setContainerSpec(containerSpec)
              .build();

      CustomJobSpec customJobSpecJobSpec =
          CustomJobSpec.newBuilder().addWorkerPoolSpecs(workerPoolSpec).build();

      CustomJob customJob =
          CustomJob.newBuilder()
              .setDisplayName(displayName)
              .setJobSpec(customJobSpecJobSpec)
              .build();
      LocationName parent = LocationName.of(project, location);
      CustomJob response = client.createCustomJob(parent, customJob);
      System.out.format("response: %s\n", response);
      System.out.format("Name: %s\n", response.getName());
    }
  }
}
```

### Node.js

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../start/client-libraries.md)中的 Node.js 设置说明执行操作。

 如需了解详情，请参阅 [Agent Platform Node.js API 参考文档](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest?hl=zh-cn)。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const customJobDisplayName = 'YOUR_CUSTOM_JOB_DISPLAY_NAME';
// const containerImageUri = 'YOUR_CONTAINER_IMAGE_URI';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Job Service Client library
const {JobServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const jobServiceClient = new JobServiceClient(clientOptions);

async function createCustomJob() {
  // Configure the parent resource
  const parent = `projects/${project}/locations/${location}`;
  const customJob = {
    displayName: customJobDisplayName,
    jobSpec: {
      workerPoolSpecs: [
        {
          machineSpec: {
            machineType: 'n1-standard-4',
            acceleratorType: 'NVIDIA_TESLA_T4',
            acceleratorCount: 1,
          },
          replicaCount: 1,
          containerSpec: {
            imageUri: containerImageUri,
            command: [],
            args: [],
          },
        },
      ],
    },
  };
  const request = {parent, customJob};

  // Create custom job request
  const [response] = await jobServiceClient.createCustomJob(request);

  console.log('Create custom job response:\n', JSON.stringify(response));
}
createCustomJob();
```

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

```transact-sql
def create_custom_job_with_experiment_autologging_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    script_path: str,
    container_uri: str,
    service_account: str,
    experiment: str,
    experiment_run: Optional[str] = None,
) -> None:
    aiplatform.init(project=project, location=location, staging_bucket=staging_bucket, experiment=experiment)

    job = aiplatform.CustomJob.from_local_script(
        display_name=display_name,
        script_path=script_path,
        container_uri=container_uri,
        enable_autolog=True,
    )

    job.run(
        service_account=service_account,
        experiment=experiment,
        experiment_run=experiment_run,
    )
```

## 后续步骤

- 了解如何使用 [Cloud Profiler](tensorboard-profiler.md) 找出训练性能瓶颈，以更快、更低的费用训练模型。
- 请参阅[创建训练流水线](create-training-pipeline.md)，了解如何创建训练流水线以在 Gemini Enterprise Agent Platform 中运行无服务器训练应用。
- 了解如何[根据资源可用性安排无服务器训练作业](schedule-jobs-dws.md)。
