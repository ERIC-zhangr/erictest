---
title: "客户管理的加密密钥 (CMEK)"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek?hl=zh-cn
---

# 客户管理的加密密钥 (CMEK)

默认情况下，Gemini Enterprise Agent Platform Workbench 会对静态客户内容进行加密。Agent Platform Workbench 会为您处理加密，您无需执行任何额外操作。此选项称为“Google 默认加密”。

如果您想要控制加密密钥，则可以将 [Cloud KMS](https://docs.cloud.google.com/kms/docs?hl=zh-cn) 中客户管理的加密密钥 (CMEK) 与集成 CMEK 的服务（包括 Agent Platform Workbench）搭配使用。使用 Cloud KMS 密钥时，您可以控制其保护级别、位置、轮替时间表、使用和访问权限以及加密边界。

 使用 Cloud KMS 还可让您[跟踪密钥使用情况](https://docs.cloud.google.com/kms/docs/view-key-usage?hl=zh-cn)、查看审核日志以及控制密钥生命周期。 这样您就可以在 Cloud KMS 中控制和管理用于保护数据的对称[密钥加密密钥 (KEK)](https://docs.cloud.google.com/kms/docs/envelope-encryption?hl=zh-cn#key_encryption_keys)，而不是由 Google 拥有和管理这些密钥。

使用 CMEK 设置资源后，访问 Agent Platform Workbench 资源的体验与使用 Google 默认加密方式类似。如需详细了解加密选项，请参阅[客户管理的加密密钥 (CMEK)](https://docs.cloud.google.com/kms/docs/cmek?hl=zh-cn)。

本页面介绍了将 CMEK 用于 Gemini Enterprise Agent Platform Workbench 的一些具体优势和限制，并说明了如何将新的 Agent Platform Workbench 实例配置为使用 CMEK。

如需详细了解如何将 CMEK 用于 Gemini Enterprise Agent Platform，请参阅 [Agent Platform CMEK 页面](../../../machine-learning/general/cmek.md)。

## CMEK 的优势

一般来说，如果您需要完全控制用于加密数据的密钥，则 CMEK 最有用。借助 CMEK，您可以在 Cloud Key Management Service 中管理密钥。例如，您可以轮替或停用密钥，也可以使用 Cloud KMS API 设置轮替时间表。

运行 Agent Platform Workbench 实例时，您的实例在由 Gemini Enterprise Agent Platform Workbench 管理的虚拟机上运行。
当您为 Agent Platform Workbench 实例启用 CMEK 时，Agent Platform Workbench 将使用您指定的密钥（而不是由 Google 管理的密钥）来加密虚拟机的启动磁盘中的数据。

CMEK 密钥不会加密与 Agent Platform Workbench 实例关联的元数据，例如实例的名称和区域。与 Agent Platform Workbench 实例关联的元数据始终使用 Google 的默认加密机制进行加密。

## CMEK 的限制

为了减少延迟时间并防止资源依赖于跨多个故障域的服务，Google 建议您使用位于同一位置的密钥来保护区域级 Agent Platform Workbench 实例。

- 您可以使用位于同一位置或全球位置的密钥来加密区域级 Agent Platform Workbench 实例。例如，您可以使用 `us-west1` 或 `global` 中的密钥加密 `us-west1-a` 可用区内的磁盘中的数据。
- 您可以在任何位置使用密钥来加密全局实例。
- 为 Agent Platform Workbench 配置 CMEK 不会自动为您使用的其他 Google Cloud 产品配置 CMEK。如需使用 CMEK 加密其他 Google Cloud 产品中的数据，您必须完成其他配置。

## 为 Agent Platform Workbench 实例配置 CMEK

以下部分介绍了如何在 Cloud KMS 中创建密钥环和密钥，向服务账号加密者和解密者授予针对密钥的权限，以及创建使用 CMEK 的 Agent Platform Workbench 实例。

### 准备工作

我们建议您使用支持[职责分离](https://docs.cloud.google.com/kms/docs/separation-of-duties?hl=zh-cn)的设置。如需为 Agent Platform Workbench 配置 CMEK，您可以使用两个单独的 Google Cloud 项目：

- Cloud KMS 项目：用于管理加密密钥的项目
- Agent Platform Workbench 项目：用于访问 Agent Platform Workbench 实例并与您的应用场景所需的任何其他 Google Cloud 产品进行交互的项目

或者，您也可以使用单个 Google Cloud 项目。为此，请对以下所有任务使用同一项目。

#### 设置 Cloud KMS 项目

#### 设置 Agent Platform Workbench 项目

#### 设置 Google Cloud CLI

gcloud CLI 对于本页面中的某些步骤是必需的，对于其他步骤则是可选的。

[安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn) Google Cloud CLI。

 安装完成后，运行以下命令来[初始化](https://docs.cloud.google.com/sdk/docs/initializing?hl=zh-cn) Google Cloud CLI：

```bash
gcloud init
```

如果您使用的是外部身份提供方 (IdP)，则必须先[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。

> **注意**：您可以在 Google Cloud 控制台中运行 gcloud CLI，而无需安装 Google Cloud CLI。如需在 Google Cloud 控制台中运行 gcloud CLI，请[使用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)。

### 创建密钥环和密钥

创建密钥环和密钥时，请注意以下要求：

- 在选择密钥环的位置时，请使用 `global` 或 Agent Platform Workbench 实例所在的位置。
- 请务必在 Cloud KMS 项目中创建密钥环和密钥。

如需创建密钥环和密钥，请参阅[创建对称加密密钥](https://docs.cloud.google.com/kms/docs/creating-keys?hl=zh-cn)。

### 授予 Agent Platform Workbench 权限

如需将 CMEK 用于 Agent Platform Workbench 实例，您必须向 Agent Platform Workbench 实例授予使用密钥加密和解密数据的权限。您需要向项目的[服务代理](https://docs.cloud.google.com/iam/docs/service-agents?hl=zh-cn)和 Compute Engine 服务账号授予此权限。

如需查找 Agent Platform Workbench 项目的特定账号，请使用 Google Cloud 控制台。

1. 在 Google Cloud 控制台中，前往 **IAM** 页面

   [转到 IAM](https://console.cloud.google.com/iam-admin/iam?hl=zh-cn)
2. 选择**包括 Google 提供的角色授权**。
3. 查找与以下电子邮件地址格式匹配的成员。记下电子邮件地址，并在以下步骤中使用。

   将 `NOTEBOOKS_PROJECT_NUMBER` 替换为您的 Agent Platform Workbench 项目的[项目编号](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy?hl=zh-cn#projects)。

   如需向这些账号授予使用您的密钥加密和解密数据的权限，您可以使用 Google Cloud 控制台或 gcloud CLI。

   ### 控制台

   1. 在 Google Cloud 控制台中，前往**密钥管理**页面。

      [前往密钥管理](https://console.cloud.google.com/security/kms?project=_&hl=zh-cn)
   2. 选择您的 Cloud KMS 项目。
   3. 点击您在[创建密钥环和密钥](../../../index.md#creating-key-ring-and-key)中创建的密钥环的名称。**密钥环详细信息**页面将打开。
   4. 选中您在[创建密钥环和密钥](../../../index.md#creating-key-ring-and-key)中创建的密钥对应的复选框。如果标有密钥名称的信息面板尚未打开，请点击**显示信息面板**。
   5. 在信息面板中，点击 person_add **添加成员**。系统会打开**向“`KEY_NAME`”添加成员**对话框。在此对话框中，执行以下操作：

     1. 在**新成员**字段中，输入您项目的服务代理的电子邮件地址：

        ```bash session
        service-NOTEBOOKS_PROJECT_NUMBER@gcp-sa-notebooks.iam.gserviceaccount.com
        ```
     2. 在**选择角色**列表中，点击 **Cloud KMS**，然后选择 **Cloud KMS CryptoKey Encrypter/Decrypter** 角色。
     3. 点击**保存**。

   6. 对 Compute Engine 服务代理重复以下步骤：

      ```bash session
      service-NOTEBOOKS_PROJECT_NUMBER@compute-system.iam.gserviceaccount.com
      ```

   ### gcloud

   1. 如需向项目的服务代理授予使用您的密钥加密和解密数据的权限，请运行以下命令：

      ```bash
      gcloud kms keys add-iam-policy-binding KEY_NAME \
        --keyring=KEY_RING_NAME \
        --location=REGION \
        --project=KMS_PROJECT_ID \
        --member=serviceAccount:service-NOTEBOOKS_PROJECT_NUMBER@gcp-sa-notebooks.iam.gserviceaccount.com \
        --role=roles/cloudkms.cryptoKeyEncrypterDecrypter
      ```

      替换以下内容：

     - `KEY_NAME`：您在[创建密钥环和密钥](../../../index.md#creating-key-ring-and-key)中创建的密钥的名称
     - `KEY_RING_NAME`：您在[创建密钥环和密钥](../../../index.md#creating-key-ring-and-key)中创建的密钥环
     - `REGION`：您创建密钥环的区域
     - `KMS_PROJECT_ID`：Cloud KMS 项目的 ID
     - `NOTEBOOKS_PROJECT_NUMBER`：您在上一部分中记下作为服务账号邮箱一部分的 Agent Platform Workbench 项目的项目编号。

   2. 如需向 Compute Engine 服务账号授予使用您的密钥加密和解密数据的权限，请运行以下命令：

      ```bash
      gcloud kms keys add-iam-policy-binding KEY_NAME \
        --keyring=KEY_RING_NAME \
        --location=REGION \
        --project=KMS_PROJECT_ID \
        --member=serviceAccount:service-NOTEBOOKS_PROJECT_NUMBER@compute-system.iam.gserviceaccount.com \
        --role=roles/cloudkms.cryptoKeyEncrypterDecrypter
      ```

  - 您项目的服务代理的电子邮件地址如下所示：

    ```transact-sql
    service-NOTEBOOKS_PROJECT_NUMBER@gcp-sa-notebooks.iam.gserviceaccount.com
    ```
  - Compute Engine 服务账号的电子邮件地址如下所示：

    ```transact-sql
    service-NOTEBOOKS_PROJECT_NUMBER@compute-system.iam.gserviceaccount.com
    ```

### 使用 CMEK 创建 Agent Platform Workbench 实例

您已授予 Agent Platform Workbench 实例使用您的密钥加密和解密数据的权限后，可以创建使用此密钥加密数据的 Agent Platform Workbench 实例。

以下示例展示了如何通过 Google Cloud 控制台使用您的密钥加密和解密数据。

如需创建具有客户管理的加密密钥的 Agent Platform Workbench 实例，您可以使用 Google Cloud 控制台或 gcloud CLI：

### 控制台

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击 add_box **新建**。
3. 在**新建实例**对话框中，点击**高级选项**。
4. 在**创建实例**对话框的**详细信息**部分中，为新实例提供以下信息：

  - **名称**：新实例的名称
  - **区域**：您的密钥和密钥环所在的区域
  - **可用区**：您所选区域内的可用区

5. 在**磁盘**部分的**加密**中，选择**客户管理的加密密钥 (CMEK)**。
6. 点击**选择客户管理的密钥**。

  - 如果要使用的客户管理的密钥在列表中，请选择该密钥。
  - 如果要使用的客户管理的密钥不在列表中，请输入客户管理的密钥的资源 ID。客户管理的密钥的资源 ID 格式如下所示：

    ```bash session
    projects/NOTEBOOKS_PROJECT_NUMBER/locations/REGION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME
    ```

    替换以下内容：

    - `NOTEBOOKS_PROJECT_NUMBER`：Agent Platform Workbench 项目的 ID
    - `REGION`：您创建了密钥环并且打算在其中创建 Agent Platform Workbench 实例的区域
    - `KEY_RING_NAME`：您在[创建密钥环和密钥](../../../index.md#creating-key-ring-and-key)中创建的密钥环
    - `KEY_NAME`：您在[创建密钥环和密钥](../../../index.md#creating-key-ring-and-key)中创建的密钥的名称

7. 完成实例创建对话框的其余部分，然后点击**创建**。

### gcloud

如需使用 gcloud CLI 创建具有客户管理的加密密钥的 Agent Platform Workbench 实例，请运行以下命令。本示例假设您希望创建一个机器类型为 `n1-standard-1` 的 Agent Platform Workbench 实例和一个 100 GB 的标准永久性启动磁盘。

```bash
gcloud notebooks instances create notebook-vm-cmek \
    --location=REGION \
    --vm-image-family=IMAGE_FAMILY \
    --vm-image-project=cloud-notebooks-managed \
    --machine-type="n1-standard-1" \
    --boot-disk-type="PD_STANDARD" \
    --boot-disk-size=100 \
    --kms-key=KEY_NAME \
    --kms-project=KMS_PROJECT_ID \
    --kms-location=REGION \
    --kms-keyring=KEY_RING_NAME \
    --disk-encryption=CMEK \
    --metadata='proxy-mode=project_editors'
```

替换以下内容：

- `REGION`：您创建了密钥环并且打算在其中创建 Agent Platform Workbench 实例的区域
- `IMAGE_FAMILY`：要用于创建 Agent Platform Workbench 实例的映像系列
- `KEY_NAME`：您在[创建密钥环和密钥](../../../index.md#creating-key-ring-and-key)中创建的密钥的名称
- `KMS_PROJECT_ID`：Cloud KMS 项目的 ID
- `KEY_RING_NAME`：您在[创建密钥环和密钥](../../../index.md#creating-key-ring-and-key)中创建的密钥环

## 后续步骤

- 详细了解[Google Cloud上的 CMEK](https://docs.cloud.google.com/kms/docs/cmek?hl=zh-cn)。
- 了解[如何将 CMEK 与其他 Google Cloud产品搭配使用](https://docs.cloud.google.com/kms/docs/using-other-products?hl=zh-cn)。
