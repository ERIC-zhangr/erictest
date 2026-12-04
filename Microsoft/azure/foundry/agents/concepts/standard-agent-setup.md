# Set up standard agent resources for Foundry Agent Service - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/standard-agent-setup

Standard agent setup uses customer-managed, single-tenant Azure resources to store agent state and keep all agent data under your control. Use standard setup when you need full data sovereignty, compliance with enterprise security policies, or project-level isolation.

In this setup:

- Agent states (conversations, responses) are stored in your own Azure resources.
- You maintain complete control over data residency and access.

Tip

For a simpler setup that uses Microsoft-managed resources, see [Environment setup](../environment-setup.md) and choose the basic agent setup option.

## Prerequisites

- An Azure subscription. [Create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- An [Azure Cosmos DB for NoSQL](https://learn.microsoft.com/en-us/azure/cosmos-db/nosql/) account. For throughput requirements, see Cosmos DB throughput requirements.
- An [Azure Storage](https://learn.microsoft.com/en-us/azure/storage/common/storage-account-overview) account.
- A [Foundry IQ (Azure AI Search)](https://learn.microsoft.com/en-us/azure/search/search-what-is-azure-search) resource.
- An [Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/general/overview) resource for secrets management.
- Azure CLI version 2.50 or later. Run `az --version` to verify.
- Permissions for the identity that runs a capability settings deployment. Beyond creating the account and project, this identity needs **Storage Blob Data Contributor** on the storage account and **Cosmos DB Operator** on the Cosmos DB account. Foundry IQ doesn't require a caller role. See [Configure agent capability settings](https://learn.microsoft.com/en-us/azure/foundry/how-to/configure-capability-settings#permissions).
- A deployed agent-compatible model (for example, gpt-4o).

## Resource overview

Important

**Standard setups require you to Bring Your Own (BYO) resources so that all agent data stays in your Azure tenant:**

| Resource | What it stores |
| --- | --- |
| **Azure Storage** (BYO File Storage) | Files uploaded by developers and end-users |
| **Foundry IQ** (BYO Search) | Vector stores created by the agent |
| **Azure Cosmos DB** (BYO Thread Storage) | Messages, conversation history, and agent metadata |

All data processed by Foundry Agent Service is automatically stored at rest in these resources, helping you meet compliance requirements and enterprise security standards.

### Cosmos DB throughput requirements

Your Azure Cosmos DB for NoSQL account must have a total throughput limit of at least **3000 RU/s**. Both **Provisioned Throughput** and **Serverless** modes are supported.

The **Standard setup** uses **five baseline containers**, each requiring **1000 RU/s**. Hosted agents that use the durable state store also create an additional container at runtime:

| Container | Purpose |
| --- | --- |
| `thread-message-store` | End-user conversations |
| `system-thread-message-store` | Internal system messages |
| `agent-entity-store` | Agent metadata (instructions, tools, name) |
| `agent-definitions-v1` | Agent metadata (instructions, tools, name, versions) |
| `run-state-v1` | Internal messages and end-user conversations |
| `state-storage-v1` (created on first state-store access) | Durable state-store metadata and application or framework state, such as checkpoints and application-managed conversation history |

`thread-message-store`, `system-thread-message-store`, and `agent-entity-store` are part of the **Foundry Agent Service (Classic)** Standard Setup.

**Foundry Agent Service (New)** uses **`agent-definitions-v1`** and **`run-state-v1`**.

Hosted agents also use `state-storage-v1` when agent code or an integrated framework accesses the durable state store. Agent Service creates this container on first access if it doesn't exist, rather than during initial project provisioning. The BYO container name is `<workspaceId>-state-storage-v1`, where `<workspaceId>` is the project's workspace ID. For details about its contents, see [Durable state store for hosted agents](agent-state-store.md#storage-in-a-standard-setup).

The older containers belong to the **Classic** experience and are not used by the new runtime.

Warning

The **Classic** and **New** Foundry Agent Service runtimes use **different Cosmos DB containers**.

## Project-level data isolation

Standard setup enforces project-level data isolation by default. Two blob storage containers are automatically provisioned in your storage account: one for files and one for intermediate system data (chunks, embeddings). Three containers are provisioned in your Cosmos DB account: one for user threads, one for system messages, and one for agent configuration data such as instructions, tools, and names. This default behavior reduces setup complexity while still enforcing strict data boundaries between projects.

## Capability settings

Capability settings are properties on the Foundry account and the project that declare which Azure resources hold agent state, vector data, and files. Set them on the account to establish defaults for its projects, and override an individual store on a project when that project needs a different resource.

Agent Service provisions the required underlying infrastructure and the connections to your resources during provisioning. These capability-settings-managed connections are immutable while in use, so you can't edit or delete them directly. You also can't update capability settings on an existing project. To change which resources a project uses, delete and recreate the project with the desired settings.

For the full settings list, permissions, and Bicep examples, see [Configure agent capability settings](https://learn.microsoft.com/en-us/azure/foundry/how-to/configure-capability-settings).

## Provision resources step by step

### Manual provisioning

Follow these steps to manually provision all resources needed for standard agent setup. Allow approximately 30-45 minutes for the full provisioning process.

#### Phase 1: Create dependent resources

1. Create or reuse the following resources. You can create new resources or pass in the resource ID of existing ones:
    - Azure Cosmos DB for NoSQL account
    - Azure Storage account
    - Foundry IQ resource
    - Azure Key Vault resource (used for managing secrets and connection strings for the agent infrastructure)
    - [Optional] Azure Application Insights resource
    - [Optional] Existing Foundry resource

#### Phase 2: Create Foundry resources and capability settings

1. Create a Microsoft Foundry resource.
2. Create account-level connections:
    - Create an account connection to the Application Insights resource.
3. Deploy gpt-4o or another agent-compatible model.
4. Set capability settings on the account, referencing the resource IDs of your Cosmos DB account, Foundry IQ service, and Storage account.
5. Create a project. The project inherits the account capability settings unless you override an individual store. Agent Service provisions the required underlying infrastructure and the connections to your resources as part of this step.

#### Phase 3: Assign runtime roles to the project managed identity

The project managed identity includes both System-assigned Managed Identity (SMI) and User-assigned Managed Identity (UMI). These roles govern runtime access for running agents. They're separate from the permissions the deploying identity needs, and one doesn't substitute for the other.

1. Assign the project managed identity (for SMI) the following roles:
    - **Cosmos DB Operator** at the account level for the Cosmos DB resource.
    - **Storage Account Contributor** at the account level for the Storage Account resource.

#### Phase 4: Assign granular resource permissions

1. Assign the project managed identity (both SMI and UMI) the following roles on the specified resource scopes:
    - **Foundry IQ**:
        - Search Index Data Contributor
        - Search Service Contributor
    - **Azure Blob Storage Container**: `<workspaceId>-azureml-blobstore`
        - Storage Blob Data Contributor
    - **Azure Blob Storage Container**: `<workspaceId>-azureml-agent`
        - Storage Blob Data Owner
    - **Cosmos DB for NoSQL Database**: `enterprise_memory`
        - Cosmos DB Built-in Data Contributor
        - Scope: Database level to cover all containers (no individual container-specific role assignment is needed).

#### Phase 5: Grant developer access

1. Assign all developers who need to create or edit agents in the project the **Foundry User** role on the project scope.

    Important

    The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.

### Use a Bicep template

Use an existing Azure OpenAI, Azure Storage account, Azure Cosmos DB for NoSQL account, or Foundry IQ resource by providing the full Azure Resource Manager (ARM) resource ID in the [standard agent template file](https://github.com/microsoft-foundry/foundry-samples/blob/main/infrastructure/infrastructure-setup-bicep/43-standard-agent-setup-with-customization/main.bicep).

#### Use an existing Azure OpenAI resource

1. Follow the steps in [Environment setup](../environment-setup.md) to get the Foundry Tools account resource ID.
2. In the standard agent template file, replace the following placeholder:

    ```console
    existingAoaiResourceId:/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.CognitiveServices/accounts/{serviceName}
    ```

#### Use an existing Azure Storage account for file storage

1. Sign in to the Azure CLI and select the subscription with your storage account:

    ```console
    az login
    ```
2. Run the following command to get your storage account resource ID:

    ```console
    az storage account show --resource-group <your-resource-group> --name <your-storage-account> --query "id" --output tsv
    ```

    The output is the `aiStorageAccountResourceID` value you need in the template.
3. In the standard agent template file, replace the following placeholder:

    ```console
    aiStorageAccountResourceId:/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Storage/storageAccounts/{storageAccountName}
    ```

#### Use an existing Azure Cosmos DB for NoSQL account for thread storage

An Azure Cosmos DB for NoSQL account is created for each Foundry account. For throughput requirements and multi-project scaling, see Cosmos DB throughput requirements.

Note

Insufficient RU/s capacity in the Cosmos DB account causes provisioning failures during deployment.

1. Sign in to the Azure CLI and select the subscription with your Cosmos DB account:

    ```console
    az login
    ```
2. Run the following command to get your Azure Cosmos DB account resource ID:

    ```console
    az cosmosdb show --resource-group <your-resource-group> --name <your-cosmosdb-account> --query "id" --output tsv
    ```

    The output is the `cosmosDBResourceId` value you need in the template.
3. In the standard agent template file, replace the following placeholder:

    ```console
    cosmosDBResourceId:/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.DocumentDB/databaseAccounts/{cosmosDbAccountName}
    ```

#### Use an existing Foundry IQ resource

1. Sign in to the Azure CLI and select the subscription with your search resource:

    ```console
    az login
    ```
2. Run the following command to get your Foundry IQ resource ID:

    ```console
    az search service show --resource-group <your-resource-group> --name <your-search-service> --query "id" --output tsv
    ```
3. In the standard agent template file, replace the following placeholder:

    ```console
    aiSearchServiceResourceId:/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Search/searchServices/{searchServiceName}
    ```

## Verify your setup

After you complete provisioning, verify the setup is working correctly:

1. In the Azure portal, navigate to your Foundry project and confirm that all connections (Storage, Cosmos DB, and Foundry IQ) appear under the project settings.
2. Confirm that a GET on the project returns the capability settings you expect, including any values inherited from the account.
3. Verify role assignments by navigating to each resource's **Access control (IAM)** page and confirming the project managed identity has the expected roles.
4. Create a test agent to confirm end-to-end functionality.

## Troubleshoot common issues

| Symptom | Cause | Resolution |
| --- | --- | --- |
| Provisioning fails with a Cosmos DB throughput error | Insufficient Cosmos DB throughput | Ensure your Cosmos DB account has at least 3000 RU/s (1000 RU/s per container × 3 containers). For multiple projects, multiply by the number of projects. |
| `403 Forbidden` when the agent reads or writes files | Missing storage role assignments | Verify the project managed identity has **Storage Blob Data Contributor** on the `<workspaceId>-azureml-blobstore` container and **Storage Blob Data Owner** on the `<workspaceId>-azureml-agent` container. |
| `SearchIndexNotFound` or `403` on search operations | Missing search roles | Confirm that the project managed identity has both **Search Index Data Contributor** and **Search Service Contributor** on your Foundry IQ resource. |
| `AuthorizationFailed` when creating or editing agents | Missing user role | Assign the **Foundry User** role to the developer on the project scope. |
| Deployment fails before any resource is provisioned | The deploying identity is missing a provisioning role | Confirm the caller holds **Storage Blob Data Contributor** and **Cosmos DB Operator**. See [Configure agent capability settings](https://learn.microsoft.com/en-us/azure/foundry/how-to/configure-capability-settings#permissions). |
| An Agent Service request returns `400 invalid_configuration` with "A customer-managed downstream dependency returned an error. Please verify that all dependent services (e.g., Key Vault, private endpoints) are accessible and correctly configured." | A call from Agent Service to your own Azure Cosmos DB account (BYO thread storage) failed. Key Vault and private endpoints in the message are examples of what can block that call, such as the private endpoint to the Cosmos DB account or the Key Vault that holds its customer-managed key. | Start with the Cosmos DB account that the project uses for thread storage. Confirm that the account exists and is available. If you use private networking, confirm that its private endpoint is approved and that `<account>.documents.azure.com` and `<account>-<region>.documents.azure.com` resolve to private IP addresses from the agent subnet. If the account uses customer-managed keys, confirm that the Key Vault key is enabled and that Cosmos DB can still access it. Confirm that the project managed identity has **Cosmos DB Built-in Data Contributor** on the `enterprise_memory` database. |