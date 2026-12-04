# Microsoft.CognitiveServices/accounts - Bicep, ARM template & Terraform AzAPI reference

来源：https://learn.microsoft.com/en-us/azure/templates/microsoft.cognitiveservices/accounts

- [Latest](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/accounts)
- [2026-11-15-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2026-11-15-preview/accounts)
- [2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2026-11-01/accounts)
- [2026-09-15-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2026-09-15-preview/accounts)
- [2026-09-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2026-09-01/accounts)
- [2026-07-15-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2026-07-15-preview/accounts)
- [2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2026-07-01/accounts)
- [2026-05-15-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2026-05-15-preview/accounts)
- [2026-05-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2026-05-01/accounts)
- [2026-03-15-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2026-03-15-preview/accounts)
- [2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2026-03-01/accounts)
- [2026-01-15-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2026-01-15-preview/accounts)
- [2025-12-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2025-12-01/accounts)
- [2025-10-01-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2025-10-01-preview/accounts)
- [2025-09-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2025-09-01/accounts)
- [2025-07-01-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2025-07-01-preview/accounts)
- [2025-06-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2025-06-01/accounts)
- [2025-04-01-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2025-04-01-preview/accounts)
- [2024-10-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2024-10-01/accounts)
- [2024-06-01-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2024-06-01-preview/accounts)
- [2024-04-01-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2024-04-01-preview/accounts)
- [2023-10-01-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2023-10-01-preview/accounts)
- [2023-05-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2023-05-01/accounts)
- [2022-12-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2022-12-01/accounts)
- [2022-10-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2022-10-01/accounts)
- [2022-03-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2022-03-01/accounts)
- [2021-10-01](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2021-10-01/accounts)
- [2021-04-30](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2021-04-30/accounts)
- [2017-04-18](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2017-04-18/accounts)
- [2016-02-01-preview](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2016-02-01-preview/accounts)

::: zone pivot="deployment-language-bicep"

## Bicep resource definition

The accounts resource type can be deployed with operations that target:

- **Resource groups** - See [resource group deployment commands](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/deploy-to-resource-group)

For a list of changed properties in each API version, see [change log](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/change-log/accounts).

## Usage Examples

### Bicep Samples

A basic example of deploying Cognitive Services Account.

```bicep
param resourceName string = 'acctest0001'
param location string = 'westus2'

resource account 'Microsoft.CognitiveServices/accounts@2022-10-01' = {
  name: resourceName
  location: location
  sku: {
    name: 'S0'
    tier: 'Standard'
  }
  kind: 'SpeechServices'
  properties: {
    allowedFqdnList: []
    apiProperties: {}
    customSubDomainName: 'acctest-cogacc-230630032807723157'
    disableLocalAuth: false
    dynamicThrottlingEnabled: false
    publicNetworkAccess: 'Enabled'
    restrictOutboundNetworkAccess: false
  }
}

resource userAssignedIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: resourceName
  location: location
}
```

### Azure Verified Modules

The following [Azure Verified Modules](https://aka.ms/avm) can be used to deploy this resource type.

| Module | Description |
| --- | --- |
| [Azure AI Services (Cognitive Services)](https://github.com/Azure/bicep-registry-modules/tree/main/avm/res/cognitive-services/account) | AVM Resource Module for Azure AI Services (Cognitive Services) |

### Azure Quickstart Samples

The following [Azure Quickstart templates](https://aka.ms/azqst) contain Bicep samples for deploying this resource type.

| Bicep File | Description |
| --- | --- |
| [Azure AI Foundry basic setup](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/aifoundry-basics/main.bicep) | This set of templates demonstrates how to set up Azure AI Foundry with the basic setup, meaning with public internet access enabled, Microsoft-managed keys for encryption and Microsoft-managed identity configuration for the AI resource. |
| [Azure AI Foundry basic setup](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/aifoundry-cmk/main.bicep) | This set of templates demonstrates how to set up Azure AI Foundry with the basic setup, meaning with public internet access enabled, Microsoft-managed keys for encryption and Microsoft-managed identity configuration for the AI resource. |
| [Azure AI Foundry Network Restricted](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/aifoundry-network-restricted/main.bicep) | This set of templates demonstrates how to set up Azure AI Foundry with private link and egress disabled, using Microsoft-managed keys for encryption and Microsoft-managed identity configuration for the AI resource. |
| [Azure AI Foundry with Microsoft Entra ID Authentication](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/aifoundry-entraid-passthrough/main.bicep) | This set of templates demonstrates how to set up Azure AI Foundry with Microsoft Entra ID authentication for dependent resources, such as Azure AI Services and Azure Storage. |
| [Azure AI Studio basic setup](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/aistudio-cmk-service-side-encryption/main.bicep) | This set of templates demonstrates how to set up Azure AI Studio with the basic setup, meaning with public internet access enabled, Microsoft-managed keys for encryption and Microsoft-managed identity configuration for the AI resource. |
| [Azure AI Studio Network Restricted](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/machine-learning-network-restricted/main.bicep) | This set of templates demonstrates how to set up Azure AI Studio with private link and egress disabled, using Microsoft-managed keys for encryption and Microsoft-managed identity configuration for the AI resource. |
| [Basic Agent Setup API Keys](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.azure-ai-agent-service/basic-agent-keys/main.bicep) | This set of templates demonstrates how to set up Azure AI Agent Service with the basic setup using API keys authetication for the AI Service/AOAI connection. Agents use multi-tenant search and storage resources fully managed by Microsoft. You won’t have visibility or control over these underlying Azure resources. |
| [Basic Agent Setup Identity](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.azure-ai-agent-service/basic-agent-identity/main.bicep) | This set of templates demonstrates how to set up Azure AI Agent Service with the basic setup using managed identity authetication for the AI Service/AOAI connection. Agents use multi-tenant search and storage resources fully managed by Microsoft. You won’t have visibility or control over these underlying Azure resources. |
| [Deploy an Azure AI services multi-service resource](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.cognitiveservices/cognitive-services-universalkey/main.bicep) | This template deploys an Azure AI services resource to bring AI within reach of every developer without requiring machine learning expertise. All it takes is an API call to embed the ability to see, hear, speak, search, understand, and accelerate decision-making into your apps. |
| [Deploy an Azure AI Translator resource](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.cognitiveservices/cognitive-services-translate/main.bicep) | This template deploys an Azure AI Translator resource to bring AI within reach of every developer without requiring machine learning expertise. |
| [Deploy an Azure AI Vision resource](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.cognitiveservices/cognitive-services-Computer-vision-API/main.bicep) | This template deploys an Azure AI Vision resource to bring AI within reach of every developer without requiring machine learning expertise. |
| [Deploy Secure AI Foundry with a managed virtual network](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/aifoundry-networking-aoao/main.bicep) | This template creates a secure Azure AI Foundry environment with robust network and identity security restrictions. |
| [Network Secured Agent with User Managed Identity](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.azure-ai-agent-service/network-secured-agent/main.bicep) | This set of templates demonstrates how to set up Azure AI Agent Service with virtual network isolation using User Managed Identity authetication for the AI Service/AOAI connection and private network links to connect the agent to your secure data. |
| [Standard Agent Setup](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.azure-ai-agent-service/standard-agent/main.bicep) | This set of templates demonstrates how to set up Azure AI Agent Service with the standard setup, meaning with managed identity authentication for project/hub connections and public internet access enabled. Agents use customer-owned, single-tenant search and storage resources. With this setup, you have full control and visibility over these resources, but you will incur costs based on your usage. |

## Resource format

To create a Microsoft.CognitiveServices/accounts resource, add the following Bicep to your template.

```bicep
resource symbolicname 'Microsoft.CognitiveServices/accounts@2026-11-15-preview' = {
  identity: {
    type: 'string'
    userAssignedIdentities: {
      {customized property}: {}
    }
  }
  kind: 'string'
  location: 'string'
  name: 'string'
  properties: {
    a365LoggingEnabled: bool
    agentHostingConfigurations: [
      {
        name: 'string'
        hostingType: 'string'
        // For remaining properties, see AgentHostingConfiguration objects
      }
    ]
    allowedFqdnList: [
      'string'
    ]
    allowProjectManagement: bool
    amlWorkspace: {
      identityClientId: 'string'
      resourceId: 'string'
    }
    apiProperties: {
      aadClientId: 'string'
      aadTenantId: 'string'
      eventHubConnectionString: 'string'
      qnaAzureSearchEndpointId: 'string'
      qnaAzureSearchEndpointKey: 'string'
      qnaRuntimeEndpoint: 'string'
      statisticsEnabled: bool
      storageAccountConnectionString: 'string'
      superUser: 'string'
      websiteName: 'string'
    }
    associatedProjects: [
      'string'
    ]
    capabilitySettings: {
      blobStore: 'string'
      documentStore: 'string'
      vectorStore: 'string'
    }
    costControlConnections: {
      appInsightsConnectionId: 'string'
    }
    customSubDomainName: 'string'
    defaultProject: 'string'
    disableLocalAuth: bool
    dynamicThrottlingEnabled: bool
    encryption: {
      keySource: 'string'
      keyVaultProperties: {
        identityClientId: 'string'
        keyName: 'string'
        keyVaultUri: 'string'
        keyVersion: 'string'
      }
    }
    foundryAutoUpgrade: {
      mode: 'string'
      plannedByMicrosoft: bool
      scheduledAt: 'string'
      statusReason: 'string'
    }
    locations: {
      regions: [
        {
          customsubdomain: 'string'
          name: 'string'
          value: int
        }
      ]
      routingMethod: 'string'
    }
    migrationToken: 'string'
    networkAcls: {
      bypass: 'string'
      defaultAction: 'string'
      ipRules: [
        {
          value: 'string'
        }
      ]
      virtualNetworkRules: [
        {
          id: 'string'
          ignoreMissingVnetServiceEndpoint: bool
          state: 'string'
        }
      ]
    }
    networkInjections: [
      {
        scenario: 'string'
        subnetArmId: 'string'
        useMicrosoftManagedNetwork: bool
      }
    ]
    publicNetworkAccess: 'string'
    raiMonitorConfig: {
      adxStorageResourceId: 'string'
      identityClientId: 'string'
    }
    restore: bool
    restrictOutboundNetworkAccess: bool
    storedCompletionsDisabled: bool
    trustedCertificateSources: [
      {
        certificateBundleReferences: [
          {
            secretName: 'string'
            secretVersion: 'string'
          }
        ]
        resourceId: 'string'
        type: 'string'
      }
    ]
    userOwnedStorage: [
      {
        identityClientId: 'string'
        resourceId: 'string'
      }
    ]
  }
  sku: {
    capacity: int
    family: 'string'
    name: 'string'
    size: 'string'
    tier: 'string'
  }
  tags: {
    {customized property}: 'string'
  }
}
```

### AgentHostingConfiguration objects

Set the **hostingType** property to specify the type of object.

For **ManagedCluster**, use:

```bicep
{
  clusterResourceId: 'string'
  hostingManagementIdentityResourceId: 'string'
  hostingType: 'ManagedCluster'
  storageAccountResourceId: 'string'
  workloadIdentityResourceId: 'string'
}
```

## Property Values

### Microsoft.CognitiveServices/accounts

| Name | Description | Value |
| --- | --- | --- |
| identity | Identity for the resource. | Identity |
| kind | The kind (type) of cognitive service account. | string |
| location | The geo-location where the resource lives | string |
| name | The resource name | string Constraints:Min length = 2Max length = 64Pattern = `^[a-zA-Z0-9][a-zA-Z0-9_.-]*$` (required) |
| properties | Properties of Cognitive Services account. | AccountPropertiesOrAccountPropertiesRead |
| sku | The resource model definition representing SKU | Sku |
| tags | Resource tags | Dictionary of tag names and values. See [Tags in templates](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/tag-resources#arm-templates) |

### AccountPropertiesOrAccountPropertiesRead

| Name | Description | Value |
| --- | --- | --- |
| a365LoggingEnabled | Specifies whether A365 logging is enabled. Defaults to true. Set to false to opt out. | bool |
| agentHostingConfigurations | Customer-owned AKS hosting configurations for Foundry agents. This property can only be specified when the account is created; an existing account without a hosting configuration cannot add one later. This API version supports exactly one configuration, while the array shape is reserved for future API versions that may support multiple configurations. Once set, the configuration cannot be changed, removed, or reordered. Account update requests should omit this property or send the complete existing value unchanged. Responses only include hosting configuration types defined by the requested API version. | AgentHostingConfiguration[] |
| allowedFqdnList |  | string[] |
| allowProjectManagement | Specifies whether this resource support project management as child resources, used as containers for access management, data isolation and cost in AI Foundry. | bool |
| amlWorkspace | The user owned AML account properties. | UserOwnedAmlWorkspace |
| apiProperties | The api properties for special APIs. | ApiPropertiesOrApiPropertiesRead |
| associatedProjects | Specifies the projects, by project name, that are associated with this resource. | string[] |
| capabilitySettings | Reusable default agent capability settings inherited by child projects. | CapabilitySettings |
| costControlConnections | Account-level cost-control telemetry connections. Application Insights is optional.Budget notifications use their own Event Grid connection IDs; account-level Event Grid configuration is not exposed or accepted by this API version.Set this object to null in an account update to clear the Application Insights connection. Existing legacy Event Grid configuration is preserved.This property is available independently of Microsoft.CognitiveServices/CostControls subscription registration. | CostControlConnections |
| customSubDomainName | Optional subdomain name used for token-based authentication. | string |
| defaultProject | Specifies the project, by project name, that is targeted when data plane endpoints are called without a project parameter. | string |
| disableLocalAuth |  | bool |
| dynamicThrottlingEnabled | The flag to enable dynamic throttling. | bool |
| encryption | The encryption properties for this resource. | Encryption |
| foundryAutoUpgrade | Represents the foundry auto-upgrade configuration for a Cognitive Services account. | FoundryAutoUpgrade |
| locations | The multiregion settings of Cognitive Services account. | MultiRegionSettings |
| migrationToken | Resource migration token. | string Constraints:Sensitive value. Pass in as a secure parameter. |
| networkAcls | A collection of rules governing the accessibility from specific network locations. | NetworkRuleSet |
| networkInjections |  | NetworkInjection[] |
| publicNetworkAccess | Whether or not public endpoint access is allowed for this account. | 'Disabled''Enabled' |
| raiMonitorConfig | Cognitive Services Rai Monitor Config. | RaiMonitorConfig |
| restore |  | bool |
| restrictOutboundNetworkAccess |  | bool |
| storedCompletionsDisabled | The flag to disable stored completions. | bool |
| trustedCertificateSources | Private CA trust sources for supported features in an AIServices account with allowProjectManagement enabled. Supports one Azure Key Vault source containing version-pinned references to secrets with PEM-encoded CA certificates or certificate bundles. On PUT or PATCH, a non-null array replaces the complete configuration, so include all references to retain. Omit this property or send null to preserve the existing configuration; send an empty array to clear it. | TrustedCertificateSource[] |
| userOwnedStorage | The storage accounts for this resource. | UserOwnedStorage[] |

### AccountWriteTags

| Name | Description | Value |
| --- | --- | --- |

### AgentHostingConfiguration

| Name | Description | Value |
| --- | --- | --- |
| hostingType | Set to 'ManagedCluster' for type ManagedClusterAgentHostingConfiguration. | 'ManagedCluster' (required) |
| name | Unique name of the hosting configuration within the Foundry account. | string Constraints:Min length = 1Max length = 64 (required) |

### ApiPropertiesOrApiPropertiesRead

| Name | Description | Value |
| --- | --- | --- |
| aadClientId | (Metrics Advisor Only) The Azure AD Client Id (Application Id). | string Constraints:Max length = 500 |
| aadTenantId | (Metrics Advisor Only) The Azure AD Tenant Id. | string Constraints:Max length = 500 |
| eventHubConnectionString | (Personalization Only) The flag to enable statistics of Bing Search. | string Constraints:Max length = 1000Sensitive value. Pass in as a secure parameter.Pattern = `^( *)Endpoint=sb://(.*);( *)SharedAccessKeyName=(.*);( *)SharedAccessKey=(.*)$` |
| qnaAzureSearchEndpointId | (QnAMaker Only) The Azure Search endpoint id of QnAMaker. | string |
| qnaAzureSearchEndpointKey | (QnAMaker Only) The Azure Search endpoint key of QnAMaker. | string Constraints:Sensitive value. Pass in as a secure parameter. |
| qnaRuntimeEndpoint | (QnAMaker Only) The runtime endpoint of QnAMaker. | string |
| statisticsEnabled | (Bing Search Only) The flag to enable statistics of Bing Search. | bool |
| storageAccountConnectionString | (Personalization Only) The storage account connection string. | string Constraints:Max length = 1000Sensitive value. Pass in as a secure parameter.Pattern = `^(( *)DefaultEndpointsProtocol=(http|https)( *);( *))?AccountName=(.*)AccountKey=(.*)EndpointSuffix=(.*)$` |
| superUser | (Metrics Advisor Only) The super user of Metrics Advisor. | string Constraints:Max length = 500 |
| websiteName | (Metrics Advisor Only) The website name of Metrics Advisor. | string Constraints:Max length = 500 |

### CapabilitySettings

| Name | Description | Value |
| --- | --- | --- |
| blobStore | Azure resource ID of the blob store used by agent file and artifact storage. | string |
| documentStore | Azure resource ID of the document store used by agent runtime state. | string |
| vectorStore | Azure resource ID of the vector store used by agent retrieval and indexing. | string |

### CertificateBundleReference

| Name | Description | Value |
| --- | --- | --- |
| secretName | Name of the Key Vault secret containing the CA certificate or certificate bundle. | string Constraints:Min length = 1Max length = 127Pattern = `^[0-9a-zA-Z-]{1,127}$` (required) |
| secretVersion | Required, pinned version of the Key Vault secret. Newer secret versions are not followed automatically. To rotate a bundle, update this value and resubmit the complete account trust configuration. | string Constraints:Min length = 1Max length = 127Pattern = `^[0-9a-zA-Z-]{1,127}$` (required) |

### CostControlConnections

| Name | Description | Value |
| --- | --- | --- |
| appInsightsConnectionId | The full resource ID of the optional Application Insights connection. Set to null in an account update to remove it. | string |

### Encryption

| Name | Description | Value |
| --- | --- | --- |
| keySource | Enumerates the possible value of keySource for Encryption | 'Microsoft.CognitiveServices''Microsoft.KeyVault' |
| keyVaultProperties | Properties of KeyVault | KeyVaultProperties |

### FoundryAutoUpgrade

| Name | Description | Value |
| --- | --- | --- |
| mode | Gets or sets the auto-upgrade mode. | 'Disabled''Enabled' |
| plannedByMicrosoft | Gets or sets a value indicating whether the auto-upgrade is planned by Microsoft. | bool |
| scheduledAt | Gets or sets the scheduled time for the auto-upgrade. | string |
| statusReason | Gets or sets the status reason for the auto-upgrade configuration. | string |

### Identity

| Name | Description | Value |
| --- | --- | --- |
| type | The identity type. | 'None''SystemAssigned''SystemAssigned, UserAssigned''UserAssigned' |
| userAssignedIdentities | The list of user assigned identities associated with the resource. The user identity dictionary key references will be ARM resource ids in the form: '/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.ManagedIdentity/userAssignedIdentities/{identityName} | IdentityUserAssignedIdentities |

### IdentityUserAssignedIdentities

| Name | Description | Value |
| --- | --- | --- |

### IpRule

| Name | Description | Value |
| --- | --- | --- |
| value | An IPv4 address range in CIDR notation, such as '124.56.78.91' (simple IP address) or '124.56.78.0/24' (all addresses that start with 124.56.78). | string (required) |

### KeyVaultProperties

| Name | Description | Value |
| --- | --- | --- |
| identityClientId |  | string |
| keyName | Name of the Key from KeyVault | string |
| keyVaultUri | Uri of KeyVault | string |
| keyVersion | Version of the Key from KeyVault | string |

### ManagedClusterAgentHostingConfiguration

| Name | Description | Value |
| --- | --- | --- |
| clusterResourceId | Azure resource ID of the customer-owned AKS managed cluster that runs the hosted agent workloads. | string (required) |
| hostingManagementIdentityResourceId | Azure resource ID of the user-assigned managed identity used by the Foundry resource provider to manage the hosting configuration. The identity must be assigned to the Foundry account in identity.userAssignedIdentities. | string (required) |
| hostingType | Type of infrastructure used to host Foundry agents. | 'ManagedCluster' (required) |
| storageAccountResourceId | Azure resource ID of the customer-owned storage account used by the hosted agents. The storage account must be in the same subscription and region as the AKS cluster, and its data-plane endpoint must be reachable from the workload network. | string (required) |
| workloadIdentityResourceId | Azure resource ID of the separate user-assigned managed identity federated to service accounts on the AKS cluster. Hosted agents use this identity to access the Azure Storage blob data plane. | string (required) |

### MultiRegionSettings

| Name | Description | Value |
| --- | --- | --- |
| regions |  | RegionSetting[] |
| routingMethod | Multiregion routing methods. | 'Performance''Priority''Weighted' |

### NetworkInjection

| Name | Description | Value |
| --- | --- | --- |
| scenario | Specifies what features in AI Foundry network injection applies to. Currently only supports 'agent' for agent scenarios. 'none' means no network injection. | 'agent''none' |
| subnetArmId | Specify the subnet for which your Agent Client is injected into. | string |
| useMicrosoftManagedNetwork | Boolean to enable Microsoft Managed Network for subnet delegation | bool |

### NetworkRuleSet

| Name | Description | Value |
| --- | --- | --- |
| bypass | Setting for trusted services. | 'AzureServices''None' |
| defaultAction | The default action when no rule from ipRules and from virtualNetworkRules match. This is only used after the bypass property has been evaluated. | 'Allow''Deny' |
| ipRules | The list of IP address rules. | IpRule[] |
| virtualNetworkRules | The list of virtual network rules. | VirtualNetworkRule[] |

### RaiMonitorConfig

| Name | Description | Value |
| --- | --- | --- |
| adxStorageResourceId | The storage resource Id. | string |
| identityClientId | The identity client Id to access the storage. | string |

### RegionSetting

| Name | Description | Value |
| --- | --- | --- |
| customsubdomain | Maps the region to the regional custom subdomain. | string |
| name | Name of the region. | string |
| value | A value for priority or weighted routing methods. | int |

### Sku

| Name | Description | Value |
| --- | --- | --- |
| capacity | If the SKU supports scale out/in then the capacity integer should be included. If scale out/in is not possible for the resource this may be omitted. | int |
| family | If the service has different generations of hardware, for the same SKU, then that can be captured here. | string |
| name | The name of the SKU. Ex - P3. It is typically a letter+number code | string (required) |
| size | The SKU size. When the name field is the combination of tier and some other value, this would be the standalone code. | string |
| tier | This field is required to be implemented by the Resource Provider if the service has more than one tier, but is not required on a PUT. | 'Basic''Enterprise''Free''Premium''Standard' |

### TrustedCertificateSource

| Name | Description | Value |
| --- | --- | --- |
| certificateBundleReferences | References to secrets containing one or more PEM-encoded CA certificates. Each secret name and version pair must be unique within the source, using case-insensitive comparison. The same secret name can be referenced with different versions. | CertificateBundleReference[] (required) |
| resourceId | Azure resource ID of the Key Vault containing the referenced secrets. The account identity must have permission to read these secrets. | string (required) |
| type | Type of resource containing the certificate bundles. Currently only AzureKeyVault is supported. | 'AzureKeyVault' (required) |

### UserAssignedIdentity

| Name | Description | Value |
| --- | --- | --- |

### UserOwnedAmlWorkspace

| Name | Description | Value |
| --- | --- | --- |
| identityClientId | Identity Client id of a AML account resource. | string |
| resourceId | Full resource id of a AML account resource. | string |

### UserOwnedStorage

| Name | Description | Value |
| --- | --- | --- |
| identityClientId |  | string |
| resourceId | Full resource id of a Microsoft.Storage resource. | string |

### VirtualNetworkRule

| Name | Description | Value |
| --- | --- | --- |
| id | Full resource id of a vnet subnet, such as '/subscriptions/subid/resourceGroups/rg1/providers/Microsoft.Network/virtualNetworks/test-vnet/subnets/subnet1'. | string (required) |
| ignoreMissingVnetServiceEndpoint | Ignore missing vnet service endpoint or not. | bool |
| state | Gets the state of virtual network rule. | string |

::: zone-end

::: zone pivot="deployment-language-arm-template"

## ARM template resource definition

The accounts resource type can be deployed with operations that target:

- **Resource groups** - See [resource group deployment commands](https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/deploy-to-resource-group) For a list of changed properties in each API version, see [change log](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/change-log/accounts).

## Usage Examples

### Azure Quickstart Templates

The following [Azure Quickstart templates](https://aka.ms/azqst) deploy this resource type.

| Template | Description |
| --- | --- |
| [Azure AI Foundry basic setup](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/aifoundry-basics)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.machinelearningservices%2Faifoundry-basics%2Fazuredeploy.json) | This set of templates demonstrates how to set up Azure AI Foundry with the basic setup, meaning with public internet access enabled, Microsoft-managed keys for encryption and Microsoft-managed identity configuration for the AI resource. |
| [Azure AI Foundry basic setup](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/aifoundry-cmk)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.machinelearningservices%2Faifoundry-cmk%2Fazuredeploy.json) | This set of templates demonstrates how to set up Azure AI Foundry with the basic setup, meaning with public internet access enabled, Microsoft-managed keys for encryption and Microsoft-managed identity configuration for the AI resource. |
| [Azure AI Foundry Network Restricted](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/aifoundry-network-restricted)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.machinelearningservices%2Faifoundry-network-restricted%2Fazuredeploy.json) | This set of templates demonstrates how to set up Azure AI Foundry with private link and egress disabled, using Microsoft-managed keys for encryption and Microsoft-managed identity configuration for the AI resource. |
| [Azure AI Foundry with Microsoft Entra ID Authentication](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/aifoundry-entraid-passthrough)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.machinelearningservices%2Faifoundry-entraid-passthrough%2Fazuredeploy.json) | This set of templates demonstrates how to set up Azure AI Foundry with Microsoft Entra ID authentication for dependent resources, such as Azure AI Services and Azure Storage. |
| [Azure AI Studio basic setup](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/aistudio-cmk-service-side-encryption)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.machinelearningservices%2Faistudio-cmk-service-side-encryption%2Fazuredeploy.json) | This set of templates demonstrates how to set up Azure AI Studio with the basic setup, meaning with public internet access enabled, Microsoft-managed keys for encryption and Microsoft-managed identity configuration for the AI resource. |
| [Azure AI Studio Network Restricted](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/machine-learning-network-restricted)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.machinelearningservices%2Fmachine-learning-network-restricted%2Fazuredeploy.json) | This set of templates demonstrates how to set up Azure AI Studio with private link and egress disabled, using Microsoft-managed keys for encryption and Microsoft-managed identity configuration for the AI resource. |
| [Basic Agent Setup API Keys](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.azure-ai-agent-service/basic-agent-keys)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.azure-ai-agent-service%2Fbasic-agent-keys%2Fazuredeploy.json) | This set of templates demonstrates how to set up Azure AI Agent Service with the basic setup using API keys authetication for the AI Service/AOAI connection. Agents use multi-tenant search and storage resources fully managed by Microsoft. You won’t have visibility or control over these underlying Azure resources. |
| [Basic Agent Setup Identity](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.azure-ai-agent-service/basic-agent-identity)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.azure-ai-agent-service%2Fbasic-agent-identity%2Fazuredeploy.json) | This set of templates demonstrates how to set up Azure AI Agent Service with the basic setup using managed identity authetication for the AI Service/AOAI connection. Agents use multi-tenant search and storage resources fully managed by Microsoft. You won’t have visibility or control over these underlying Azure resources. |
| [Deploy an Azure AI services multi-service resource](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.cognitiveservices/cognitive-services-universalkey)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.cognitiveservices%2Fcognitive-services-universalkey%2Fazuredeploy.json) | This template deploys an Azure AI services resource to bring AI within reach of every developer without requiring machine learning expertise. All it takes is an API call to embed the ability to see, hear, speak, search, understand, and accelerate decision-making into your apps. |
| [Deploy an Azure AI Translator resource](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.cognitiveservices/cognitive-services-translate)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.cognitiveservices%2Fcognitive-services-translate%2Fazuredeploy.json) | This template deploys an Azure AI Translator resource to bring AI within reach of every developer without requiring machine learning expertise. |
| [Deploy an Azure AI Vision resource](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.cognitiveservices/cognitive-services-Computer-vision-API)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.cognitiveservices%2Fcognitive-services-Computer-vision-API%2Fazuredeploy.json) | This template deploys an Azure AI Vision resource to bring AI within reach of every developer without requiring machine learning expertise. |
| [Deploy Secure AI Foundry with a managed virtual network](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.machinelearningservices/aifoundry-networking-aoao)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.machinelearningservices%2Faifoundry-networking-aoao%2Fazuredeploy.json) | This template creates a secure Azure AI Foundry environment with robust network and identity security restrictions. |
| [Network Secured Agent with User Managed Identity](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.azure-ai-agent-service/network-secured-agent)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.azure-ai-agent-service%2Fnetwork-secured-agent%2Fazuredeploy.json) | This set of templates demonstrates how to set up Azure AI Agent Service with virtual network isolation using User Managed Identity authetication for the AI Service/AOAI connection and private network links to connect the agent to your secure data. |
| [Standard Agent Setup](https://github.com/Azure/azure-quickstart-templates/tree/master/quickstarts/microsoft.azure-ai-agent-service/standard-agent)[![Deploy to Azure](https://learn.microsoft.com/azure/templates/media/deploy-to-azure.svg)](https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Fmaster%2Fquickstarts%2Fmicrosoft.azure-ai-agent-service%2Fstandard-agent%2Fazuredeploy.json) | This set of templates demonstrates how to set up Azure AI Agent Service with the standard setup, meaning with managed identity authentication for project/hub connections and public internet access enabled. Agents use customer-owned, single-tenant search and storage resources. With this setup, you have full control and visibility over these resources, but you will incur costs based on your usage. |

## Resource format

To create a Microsoft.CognitiveServices/accounts resource, add the following JSON to your template.

```json
{
  "type": "Microsoft.CognitiveServices/accounts",
  "apiVersion": "2026-11-15-preview",
  "name": "string",
  "identity": {
    "type": "string",
    "userAssignedIdentities": {
      "{customized property}": {
      }
    }
  },
  "kind": "string",
  "location": "string",
  "properties": {
    "a365LoggingEnabled": "bool",
    "agentHostingConfigurations": [ {
      "name": "string",
      "hostingType": "string"
      // For remaining properties, see AgentHostingConfiguration objects
    } ],
    "allowedFqdnList": [ "string" ],
    "allowProjectManagement": "bool",
    "amlWorkspace": {
      "identityClientId": "string",
      "resourceId": "string"
    },
    "apiProperties": {
      "aadClientId": "string",
      "aadTenantId": "string",
      "eventHubConnectionString": "string",
      "qnaAzureSearchEndpointId": "string",
      "qnaAzureSearchEndpointKey": "string",
      "qnaRuntimeEndpoint": "string",
      "statisticsEnabled": "bool",
      "storageAccountConnectionString": "string",
      "superUser": "string",
      "websiteName": "string"
    },
    "associatedProjects": [ "string" ],
    "capabilitySettings": {
      "blobStore": "string",
      "documentStore": "string",
      "vectorStore": "string"
    },
    "costControlConnections": {
      "appInsightsConnectionId": "string"
    },
    "customSubDomainName": "string",
    "defaultProject": "string",
    "disableLocalAuth": "bool",
    "dynamicThrottlingEnabled": "bool",
    "encryption": {
      "keySource": "string",
      "keyVaultProperties": {
        "identityClientId": "string",
        "keyName": "string",
        "keyVaultUri": "string",
        "keyVersion": "string"
      }
    },
    "foundryAutoUpgrade": {
      "mode": "string",
      "plannedByMicrosoft": "bool",
      "scheduledAt": "string",
      "statusReason": "string"
    },
    "locations": {
      "regions": [
        {
          "customsubdomain": "string",
          "name": "string",
          "value": "int"
        }
      ],
      "routingMethod": "string"
    },
    "migrationToken": "string",
    "networkAcls": {
      "bypass": "string",
      "defaultAction": "string",
      "ipRules": [
        {
          "value": "string"
        }
      ],
      "virtualNetworkRules": [
        {
          "id": "string",
          "ignoreMissingVnetServiceEndpoint": "bool",
          "state": "string"
        }
      ]
    },
    "networkInjections": [
      {
        "scenario": "string",
        "subnetArmId": "string",
        "useMicrosoftManagedNetwork": "bool"
      }
    ],
    "publicNetworkAccess": "string",
    "raiMonitorConfig": {
      "adxStorageResourceId": "string",
      "identityClientId": "string"
    },
    "restore": "bool",
    "restrictOutboundNetworkAccess": "bool",
    "storedCompletionsDisabled": "bool",
    "trustedCertificateSources": [
      {
        "certificateBundleReferences": [
          {
            "secretName": "string",
            "secretVersion": "string"
          }
        ],
        "resourceId": "string",
        "type": "string"
      }
    ],
    "userOwnedStorage": [
      {
        "identityClientId": "string",
        "resourceId": "string"
      }
    ]
  },
  "sku": {
    "capacity": "int",
    "family": "string",
    "name": "string",
    "size": "string",
    "tier": "string"
  },
  "tags": {
    "{customized property}": "string"
  }
}
```

### AgentHostingConfiguration objects

Set the **hostingType** property to specify the type of object.

For **ManagedCluster**, use:

```json
{
  "clusterResourceId": "string",
  "hostingManagementIdentityResourceId": "string",
  "hostingType": "ManagedCluster",
  "storageAccountResourceId": "string",
  "workloadIdentityResourceId": "string"
}
```

## Property Values

### Microsoft.CognitiveServices/accounts

| Name | Description | Value |
| --- | --- | --- |
| apiVersion | The api version | '2026-11-15-preview' |
| identity | Identity for the resource. | Identity |
| kind | The kind (type) of cognitive service account. | string |
| location | The geo-location where the resource lives | string |
| name | The resource name | string Constraints:Min length = 2Max length = 64Pattern = `^[a-zA-Z0-9][a-zA-Z0-9_.-]*$` (required) |
| properties | Properties of Cognitive Services account. | AccountPropertiesOrAccountPropertiesRead |
| sku | The resource model definition representing SKU | Sku |
| tags | Resource tags | Dictionary of tag names and values. See [Tags in templates](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/tag-resources#arm-templates) |
| type | The resource type | 'Microsoft.CognitiveServices/accounts' |

### AccountPropertiesOrAccountPropertiesRead

| Name | Description | Value |
| --- | --- | --- |
| a365LoggingEnabled | Specifies whether A365 logging is enabled. Defaults to true. Set to false to opt out. | bool |
| agentHostingConfigurations | Customer-owned AKS hosting configurations for Foundry agents. This property can only be specified when the account is created; an existing account without a hosting configuration cannot add one later. This API version supports exactly one configuration, while the array shape is reserved for future API versions that may support multiple configurations. Once set, the configuration cannot be changed, removed, or reordered. Account update requests should omit this property or send the complete existing value unchanged. Responses only include hosting configuration types defined by the requested API version. | AgentHostingConfiguration[] |
| allowedFqdnList |  | string[] |
| allowProjectManagement | Specifies whether this resource support project management as child resources, used as containers for access management, data isolation and cost in AI Foundry. | bool |
| amlWorkspace | The user owned AML account properties. | UserOwnedAmlWorkspace |
| apiProperties | The api properties for special APIs. | ApiPropertiesOrApiPropertiesRead |
| associatedProjects | Specifies the projects, by project name, that are associated with this resource. | string[] |
| capabilitySettings | Reusable default agent capability settings inherited by child projects. | CapabilitySettings |
| costControlConnections | Account-level cost-control telemetry connections. Application Insights is optional.Budget notifications use their own Event Grid connection IDs; account-level Event Grid configuration is not exposed or accepted by this API version.Set this object to null in an account update to clear the Application Insights connection. Existing legacy Event Grid configuration is preserved.This property is available independently of Microsoft.CognitiveServices/CostControls subscription registration. | CostControlConnections |
| customSubDomainName | Optional subdomain name used for token-based authentication. | string |
| defaultProject | Specifies the project, by project name, that is targeted when data plane endpoints are called without a project parameter. | string |
| disableLocalAuth |  | bool |
| dynamicThrottlingEnabled | The flag to enable dynamic throttling. | bool |
| encryption | The encryption properties for this resource. | Encryption |
| foundryAutoUpgrade | Represents the foundry auto-upgrade configuration for a Cognitive Services account. | FoundryAutoUpgrade |
| locations | The multiregion settings of Cognitive Services account. | MultiRegionSettings |
| migrationToken | Resource migration token. | string Constraints:Sensitive value. Pass in as a secure parameter. |
| networkAcls | A collection of rules governing the accessibility from specific network locations. | NetworkRuleSet |
| networkInjections |  | NetworkInjection[] |
| publicNetworkAccess | Whether or not public endpoint access is allowed for this account. | 'Disabled''Enabled' |
| raiMonitorConfig | Cognitive Services Rai Monitor Config. | RaiMonitorConfig |
| restore |  | bool |
| restrictOutboundNetworkAccess |  | bool |
| storedCompletionsDisabled | The flag to disable stored completions. | bool |
| trustedCertificateSources | Private CA trust sources for supported features in an AIServices account with allowProjectManagement enabled. Supports one Azure Key Vault source containing version-pinned references to secrets with PEM-encoded CA certificates or certificate bundles. On PUT or PATCH, a non-null array replaces the complete configuration, so include all references to retain. Omit this property or send null to preserve the existing configuration; send an empty array to clear it. | TrustedCertificateSource[] |
| userOwnedStorage | The storage accounts for this resource. | UserOwnedStorage[] |

### AccountWriteTags

| Name | Description | Value |
| --- | --- | --- |

### AgentHostingConfiguration

| Name | Description | Value |
| --- | --- | --- |
| hostingType | Set to 'ManagedCluster' for type ManagedClusterAgentHostingConfiguration. | 'ManagedCluster' (required) |
| name | Unique name of the hosting configuration within the Foundry account. | string Constraints:Min length = 1Max length = 64 (required) |

### ApiPropertiesOrApiPropertiesRead

| Name | Description | Value |
| --- | --- | --- |
| aadClientId | (Metrics Advisor Only) The Azure AD Client Id (Application Id). | string Constraints:Max length = 500 |
| aadTenantId | (Metrics Advisor Only) The Azure AD Tenant Id. | string Constraints:Max length = 500 |
| eventHubConnectionString | (Personalization Only) The flag to enable statistics of Bing Search. | string Constraints:Max length = 1000Sensitive value. Pass in as a secure parameter.Pattern = `^( *)Endpoint=sb://(.*);( *)SharedAccessKeyName=(.*);( *)SharedAccessKey=(.*)$` |
| qnaAzureSearchEndpointId | (QnAMaker Only) The Azure Search endpoint id of QnAMaker. | string |
| qnaAzureSearchEndpointKey | (QnAMaker Only) The Azure Search endpoint key of QnAMaker. | string Constraints:Sensitive value. Pass in as a secure parameter. |
| qnaRuntimeEndpoint | (QnAMaker Only) The runtime endpoint of QnAMaker. | string |
| statisticsEnabled | (Bing Search Only) The flag to enable statistics of Bing Search. | bool |
| storageAccountConnectionString | (Personalization Only) The storage account connection string. | string Constraints:Max length = 1000Sensitive value. Pass in as a secure parameter.Pattern = `^(( *)DefaultEndpointsProtocol=(http|https)( *);( *))?AccountName=(.*)AccountKey=(.*)EndpointSuffix=(.*)$` |
| superUser | (Metrics Advisor Only) The super user of Metrics Advisor. | string Constraints:Max length = 500 |
| websiteName | (Metrics Advisor Only) The website name of Metrics Advisor. | string Constraints:Max length = 500 |

### CapabilitySettings

| Name | Description | Value |
| --- | --- | --- |
| blobStore | Azure resource ID of the blob store used by agent file and artifact storage. | string |
| documentStore | Azure resource ID of the document store used by agent runtime state. | string |
| vectorStore | Azure resource ID of the vector store used by agent retrieval and indexing. | string |

### CertificateBundleReference

| Name | Description | Value |
| --- | --- | --- |
| secretName | Name of the Key Vault secret containing the CA certificate or certificate bundle. | string Constraints:Min length = 1Max length = 127Pattern = `^[0-9a-zA-Z-]{1,127}$` (required) |
| secretVersion | Required, pinned version of the Key Vault secret. Newer secret versions are not followed automatically. To rotate a bundle, update this value and resubmit the complete account trust configuration. | string Constraints:Min length = 1Max length = 127Pattern = `^[0-9a-zA-Z-]{1,127}$` (required) |

### CostControlConnections

| Name | Description | Value |
| --- | --- | --- |
| appInsightsConnectionId | The full resource ID of the optional Application Insights connection. Set to null in an account update to remove it. | string |

### Encryption

| Name | Description | Value |
| --- | --- | --- |
| keySource | Enumerates the possible value of keySource for Encryption | 'Microsoft.CognitiveServices''Microsoft.KeyVault' |
| keyVaultProperties | Properties of KeyVault | KeyVaultProperties |

### FoundryAutoUpgrade

| Name | Description | Value |
| --- | --- | --- |
| mode | Gets or sets the auto-upgrade mode. | 'Disabled''Enabled' |
| plannedByMicrosoft | Gets or sets a value indicating whether the auto-upgrade is planned by Microsoft. | bool |
| scheduledAt | Gets or sets the scheduled time for the auto-upgrade. | string |
| statusReason | Gets or sets the status reason for the auto-upgrade configuration. | string |

### Identity

| Name | Description | Value |
| --- | --- | --- |
| type | The identity type. | 'None''SystemAssigned''SystemAssigned, UserAssigned''UserAssigned' |
| userAssignedIdentities | The list of user assigned identities associated with the resource. The user identity dictionary key references will be ARM resource ids in the form: '/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.ManagedIdentity/userAssignedIdentities/{identityName} | IdentityUserAssignedIdentities |

### IdentityUserAssignedIdentities

| Name | Description | Value |
| --- | --- | --- |

### IpRule

| Name | Description | Value |
| --- | --- | --- |
| value | An IPv4 address range in CIDR notation, such as '124.56.78.91' (simple IP address) or '124.56.78.0/24' (all addresses that start with 124.56.78). | string (required) |

### KeyVaultProperties

| Name | Description | Value |
| --- | --- | --- |
| identityClientId |  | string |
| keyName | Name of the Key from KeyVault | string |
| keyVaultUri | Uri of KeyVault | string |
| keyVersion | Version of the Key from KeyVault | string |

### ManagedClusterAgentHostingConfiguration

| Name | Description | Value |
| --- | --- | --- |
| clusterResourceId | Azure resource ID of the customer-owned AKS managed cluster that runs the hosted agent workloads. | string (required) |
| hostingManagementIdentityResourceId | Azure resource ID of the user-assigned managed identity used by the Foundry resource provider to manage the hosting configuration. The identity must be assigned to the Foundry account in identity.userAssignedIdentities. | string (required) |
| hostingType | Type of infrastructure used to host Foundry agents. | 'ManagedCluster' (required) |
| storageAccountResourceId | Azure resource ID of the customer-owned storage account used by the hosted agents. The storage account must be in the same subscription and region as the AKS cluster, and its data-plane endpoint must be reachable from the workload network. | string (required) |
| workloadIdentityResourceId | Azure resource ID of the separate user-assigned managed identity federated to service accounts on the AKS cluster. Hosted agents use this identity to access the Azure Storage blob data plane. | string (required) |

### MultiRegionSettings

| Name | Description | Value |
| --- | --- | --- |
| regions |  | RegionSetting[] |
| routingMethod | Multiregion routing methods. | 'Performance''Priority''Weighted' |

### NetworkInjection

| Name | Description | Value |
| --- | --- | --- |
| scenario | Specifies what features in AI Foundry network injection applies to. Currently only supports 'agent' for agent scenarios. 'none' means no network injection. | 'agent''none' |
| subnetArmId | Specify the subnet for which your Agent Client is injected into. | string |
| useMicrosoftManagedNetwork | Boolean to enable Microsoft Managed Network for subnet delegation | bool |

### NetworkRuleSet

| Name | Description | Value |
| --- | --- | --- |
| bypass | Setting for trusted services. | 'AzureServices''None' |
| defaultAction | The default action when no rule from ipRules and from virtualNetworkRules match. This is only used after the bypass property has been evaluated. | 'Allow''Deny' |
| ipRules | The list of IP address rules. | IpRule[] |
| virtualNetworkRules | The list of virtual network rules. | VirtualNetworkRule[] |

### RaiMonitorConfig

| Name | Description | Value |
| --- | --- | --- |
| adxStorageResourceId | The storage resource Id. | string |
| identityClientId | The identity client Id to access the storage. | string |

### RegionSetting

| Name | Description | Value |
| --- | --- | --- |
| customsubdomain | Maps the region to the regional custom subdomain. | string |
| name | Name of the region. | string |
| value | A value for priority or weighted routing methods. | int |

### Sku

| Name | Description | Value |
| --- | --- | --- |
| capacity | If the SKU supports scale out/in then the capacity integer should be included. If scale out/in is not possible for the resource this may be omitted. | int |
| family | If the service has different generations of hardware, for the same SKU, then that can be captured here. | string |
| name | The name of the SKU. Ex - P3. It is typically a letter+number code | string (required) |
| size | The SKU size. When the name field is the combination of tier and some other value, this would be the standalone code. | string |
| tier | This field is required to be implemented by the Resource Provider if the service has more than one tier, but is not required on a PUT. | 'Basic''Enterprise''Free''Premium''Standard' |

### TrustedCertificateSource

| Name | Description | Value |
| --- | --- | --- |
| certificateBundleReferences | References to secrets containing one or more PEM-encoded CA certificates. Each secret name and version pair must be unique within the source, using case-insensitive comparison. The same secret name can be referenced with different versions. | CertificateBundleReference[] (required) |
| resourceId | Azure resource ID of the Key Vault containing the referenced secrets. The account identity must have permission to read these secrets. | string (required) |
| type | Type of resource containing the certificate bundles. Currently only AzureKeyVault is supported. | 'AzureKeyVault' (required) |

### UserAssignedIdentity

| Name | Description | Value |
| --- | --- | --- |

### UserOwnedAmlWorkspace

| Name | Description | Value |
| --- | --- | --- |
| identityClientId | Identity Client id of a AML account resource. | string |
| resourceId | Full resource id of a AML account resource. | string |

### UserOwnedStorage

| Name | Description | Value |
| --- | --- | --- |
| identityClientId |  | string |
| resourceId | Full resource id of a Microsoft.Storage resource. | string |

### VirtualNetworkRule

| Name | Description | Value |
| --- | --- | --- |
| id | Full resource id of a vnet subnet, such as '/subscriptions/subid/resourceGroups/rg1/providers/Microsoft.Network/virtualNetworks/test-vnet/subnets/subnet1'. | string (required) |
| ignoreMissingVnetServiceEndpoint | Ignore missing vnet service endpoint or not. | bool |
| state | Gets the state of virtual network rule. | string |

::: zone-end

::: zone pivot="deployment-language-terraform"

## Terraform (AzAPI provider) resource definition

The accounts resource type can be deployed with operations that target:

- **Resource groups** For a list of changed properties in each API version, see [change log](https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/change-log/accounts).

## Usage Examples

### Terraform Samples

A basic example of deploying Cognitive Services Account.

```terraform
terraform {
  required_providers {
    azapi = {
      source = "Azure/azapi"
    }
  }
}

provider "azapi" {
  skip_provider_registration = false
}

variable "resource_name" {
  type    = string
  default = "acctest0001"
}

variable "location" {
  type    = string
  default = "westus2"
}

resource "azapi_resource" "resourceGroup" {
  type     = "Microsoft.Resources/resourceGroups@2020-06-01"
  name     = var.resource_name
  location = var.location
}

resource "azapi_resource" "userAssignedIdentity" {
  type                      = "Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31"
  parent_id                 = azapi_resource.resourceGroup.id
  name                      = var.resource_name
  location                  = var.location
  schema_validation_enabled = false
  response_export_values    = ["*"]
}

resource "azapi_resource" "account" {
  type      = "Microsoft.CognitiveServices/accounts@2022-10-01"
  parent_id = azapi_resource.resourceGroup.id
  name      = var.resource_name
  location  = var.location
  identity {
    type         = "SystemAssigned, UserAssigned"
    identity_ids = [azapi_resource.userAssignedIdentity.id]
  }

  body = {
    kind = "SpeechServices"
    properties = {
      allowedFqdnList = [
      ]
      apiProperties = {
      }
      customSubDomainName           = "acctest-cogacc-230630032807723157"
      disableLocalAuth              = false
      dynamicThrottlingEnabled      = false
      publicNetworkAccess           = "Enabled"
      restrictOutboundNetworkAccess = false
    }
    sku = {
      name = "S0"
      tier = "Standard"
    }
  }
  schema_validation_enabled = false
  response_export_values    = ["*"]
}
```

### Azure Verified Modules

The following [Azure Verified Modules](https://aka.ms/avm) can be used to deploy this resource type.

| Module | Description |
| --- | --- |
| [Cognitive Service](https://github.com/Azure/terraform-azurerm-avm-res-cognitiveservices-account) | AVM Resource Module for Cognitive Services account ( Open AI) |

## Resource format

To create a Microsoft.CognitiveServices/accounts resource, add the following Terraform to your template.

```terraform
resource "azapi_resource" "symbolicname" {
  type = "Microsoft.CognitiveServices/accounts@2026-11-15-preview"
  name = "string"
  parent_id = "string"
  identity {
    type = "string"
    identity_ids = [
      "string"
    ]
  }
  location = "string"
  tags = {
    {customized property} = "string"
  }
  body = {
    kind = "string"
    properties = {
      a365LoggingEnabled = bool
      agentHostingConfigurations = [
        {
          name = "string"
          hostingType = "string"
          // For remaining properties, see AgentHostingConfiguration objects
        }
      ]
      allowedFqdnList = [
        "string"
      ]
      allowProjectManagement = bool
      amlWorkspace = {
        identityClientId = "string"
        resourceId = "string"
      }
      apiProperties = {
        aadClientId = "string"
        aadTenantId = "string"
        eventHubConnectionString = "string"
        qnaAzureSearchEndpointId = "string"
        qnaAzureSearchEndpointKey = "string"
        qnaRuntimeEndpoint = "string"
        statisticsEnabled = bool
        storageAccountConnectionString = "string"
        superUser = "string"
        websiteName = "string"
      }
      associatedProjects = [
        "string"
      ]
      capabilitySettings = {
        blobStore = "string"
        documentStore = "string"
        vectorStore = "string"
      }
      costControlConnections = {
        appInsightsConnectionId = "string"
      }
      customSubDomainName = "string"
      defaultProject = "string"
      disableLocalAuth = bool
      dynamicThrottlingEnabled = bool
      encryption = {
        keySource = "string"
        keyVaultProperties = {
          identityClientId = "string"
          keyName = "string"
          keyVaultUri = "string"
          keyVersion = "string"
        }
      }
      foundryAutoUpgrade = {
        mode = "string"
        plannedByMicrosoft = bool
        scheduledAt = "string"
        statusReason = "string"
      }
      locations = {
        regions = [
          {
            customsubdomain = "string"
            name = "string"
            value = int
          }
        ]
        routingMethod = "string"
      }
      migrationToken = "string"
      networkAcls = {
        bypass = "string"
        defaultAction = "string"
        ipRules = [
          {
            value = "string"
          }
        ]
        virtualNetworkRules = [
          {
            id = "string"
            ignoreMissingVnetServiceEndpoint = bool
            state = "string"
          }
        ]
      }
      networkInjections = [
        {
          scenario = "string"
          subnetArmId = "string"
          useMicrosoftManagedNetwork = bool
        }
      ]
      publicNetworkAccess = "string"
      raiMonitorConfig = {
        adxStorageResourceId = "string"
        identityClientId = "string"
      }
      restore = bool
      restrictOutboundNetworkAccess = bool
      storedCompletionsDisabled = bool
      trustedCertificateSources = [
        {
          certificateBundleReferences = [
            {
              secretName = "string"
              secretVersion = "string"
            }
          ]
          resourceId = "string"
          type = "string"
        }
      ]
      userOwnedStorage = [
        {
          identityClientId = "string"
          resourceId = "string"
        }
      ]
    }
    sku = {
      capacity = int
      family = "string"
      name = "string"
      size = "string"
      tier = "string"
    }
  }
}
```

### AgentHostingConfiguration objects

Set the **hostingType** property to specify the type of object.

For **ManagedCluster**, use:

```terraform
{
  clusterResourceId = "string"
  hostingManagementIdentityResourceId = "string"
  hostingType = "ManagedCluster"
  storageAccountResourceId = "string"
  workloadIdentityResourceId = "string"
}
```

## Property Values

### Microsoft.CognitiveServices/accounts

| Name | Description | Value |
| --- | --- | --- |
| identity | Identity for the resource. | Identity |
| kind | The kind (type) of cognitive service account. | string |
| location | The geo-location where the resource lives | string |
| name | The resource name | string Constraints:Min length = 2Max length = 64Pattern = `^[a-zA-Z0-9][a-zA-Z0-9_.-]*$` (required) |
| properties | Properties of Cognitive Services account. | AccountPropertiesOrAccountPropertiesRead |
| sku | The resource model definition representing SKU | Sku |
| tags | Resource tags | Dictionary of tag names and values. |
| type | The resource type | "Microsoft.CognitiveServices/accounts@2026-11-15-preview" |

### AccountPropertiesOrAccountPropertiesRead

| Name | Description | Value |
| --- | --- | --- |
| a365LoggingEnabled | Specifies whether A365 logging is enabled. Defaults to true. Set to false to opt out. | bool |
| agentHostingConfigurations | Customer-owned AKS hosting configurations for Foundry agents. This property can only be specified when the account is created; an existing account without a hosting configuration cannot add one later. This API version supports exactly one configuration, while the array shape is reserved for future API versions that may support multiple configurations. Once set, the configuration cannot be changed, removed, or reordered. Account update requests should omit this property or send the complete existing value unchanged. Responses only include hosting configuration types defined by the requested API version. | AgentHostingConfiguration[] |
| allowedFqdnList |  | string[] |
| allowProjectManagement | Specifies whether this resource support project management as child resources, used as containers for access management, data isolation and cost in AI Foundry. | bool |
| amlWorkspace | The user owned AML account properties. | UserOwnedAmlWorkspace |
| apiProperties | The api properties for special APIs. | ApiPropertiesOrApiPropertiesRead |
| associatedProjects | Specifies the projects, by project name, that are associated with this resource. | string[] |
| capabilitySettings | Reusable default agent capability settings inherited by child projects. | CapabilitySettings |
| costControlConnections | Account-level cost-control telemetry connections. Application Insights is optional.Budget notifications use their own Event Grid connection IDs; account-level Event Grid configuration is not exposed or accepted by this API version.Set this object to null in an account update to clear the Application Insights connection. Existing legacy Event Grid configuration is preserved.This property is available independently of Microsoft.CognitiveServices/CostControls subscription registration. | CostControlConnections |
| customSubDomainName | Optional subdomain name used for token-based authentication. | string |
| defaultProject | Specifies the project, by project name, that is targeted when data plane endpoints are called without a project parameter. | string |
| disableLocalAuth |  | bool |
| dynamicThrottlingEnabled | The flag to enable dynamic throttling. | bool |
| encryption | The encryption properties for this resource. | Encryption |
| foundryAutoUpgrade | Represents the foundry auto-upgrade configuration for a Cognitive Services account. | FoundryAutoUpgrade |
| locations | The multiregion settings of Cognitive Services account. | MultiRegionSettings |
| migrationToken | Resource migration token. | string Constraints:Sensitive value. Pass in as a secure parameter. |
| networkAcls | A collection of rules governing the accessibility from specific network locations. | NetworkRuleSet |
| networkInjections |  | NetworkInjection[] |
| publicNetworkAccess | Whether or not public endpoint access is allowed for this account. | 'Disabled''Enabled' |
| raiMonitorConfig | Cognitive Services Rai Monitor Config. | RaiMonitorConfig |
| restore |  | bool |
| restrictOutboundNetworkAccess |  | bool |
| storedCompletionsDisabled | The flag to disable stored completions. | bool |
| trustedCertificateSources | Private CA trust sources for supported features in an AIServices account with allowProjectManagement enabled. Supports one Azure Key Vault source containing version-pinned references to secrets with PEM-encoded CA certificates or certificate bundles. On PUT or PATCH, a non-null array replaces the complete configuration, so include all references to retain. Omit this property or send null to preserve the existing configuration; send an empty array to clear it. | TrustedCertificateSource[] |
| userOwnedStorage | The storage accounts for this resource. | UserOwnedStorage[] |

### AccountWriteTags

| Name | Description | Value |
| --- | --- | --- |

### AgentHostingConfiguration

| Name | Description | Value |
| --- | --- | --- |
| hostingType | Set to 'ManagedCluster' for type ManagedClusterAgentHostingConfiguration. | 'ManagedCluster' (required) |
| name | Unique name of the hosting configuration within the Foundry account. | string Constraints:Min length = 1Max length = 64 (required) |

### ApiPropertiesOrApiPropertiesRead

| Name | Description | Value |
| --- | --- | --- |
| aadClientId | (Metrics Advisor Only) The Azure AD Client Id (Application Id). | string Constraints:Max length = 500 |
| aadTenantId | (Metrics Advisor Only) The Azure AD Tenant Id. | string Constraints:Max length = 500 |
| eventHubConnectionString | (Personalization Only) The flag to enable statistics of Bing Search. | string Constraints:Max length = 1000Sensitive value. Pass in as a secure parameter.Pattern = `^( *)Endpoint=sb://(.*);( *)SharedAccessKeyName=(.*);( *)SharedAccessKey=(.*)$` |
| qnaAzureSearchEndpointId | (QnAMaker Only) The Azure Search endpoint id of QnAMaker. | string |
| qnaAzureSearchEndpointKey | (QnAMaker Only) The Azure Search endpoint key of QnAMaker. | string Constraints:Sensitive value. Pass in as a secure parameter. |
| qnaRuntimeEndpoint | (QnAMaker Only) The runtime endpoint of QnAMaker. | string |
| statisticsEnabled | (Bing Search Only) The flag to enable statistics of Bing Search. | bool |
| storageAccountConnectionString | (Personalization Only) The storage account connection string. | string Constraints:Max length = 1000Sensitive value. Pass in as a secure parameter.Pattern = `^(( *)DefaultEndpointsProtocol=(http|https)( *);( *))?AccountName=(.*)AccountKey=(.*)EndpointSuffix=(.*)$` |
| superUser | (Metrics Advisor Only) The super user of Metrics Advisor. | string Constraints:Max length = 500 |
| websiteName | (Metrics Advisor Only) The website name of Metrics Advisor. | string Constraints:Max length = 500 |

### CapabilitySettings

| Name | Description | Value |
| --- | --- | --- |
| blobStore | Azure resource ID of the blob store used by agent file and artifact storage. | string |
| documentStore | Azure resource ID of the document store used by agent runtime state. | string |
| vectorStore | Azure resource ID of the vector store used by agent retrieval and indexing. | string |

### CertificateBundleReference

| Name | Description | Value |
| --- | --- | --- |
| secretName | Name of the Key Vault secret containing the CA certificate or certificate bundle. | string Constraints:Min length = 1Max length = 127Pattern = `^[0-9a-zA-Z-]{1,127}$` (required) |
| secretVersion | Required, pinned version of the Key Vault secret. Newer secret versions are not followed automatically. To rotate a bundle, update this value and resubmit the complete account trust configuration. | string Constraints:Min length = 1Max length = 127Pattern = `^[0-9a-zA-Z-]{1,127}$` (required) |

### CostControlConnections

| Name | Description | Value |
| --- | --- | --- |
| appInsightsConnectionId | The full resource ID of the optional Application Insights connection. Set to null in an account update to remove it. | string |

### Encryption

| Name | Description | Value |
| --- | --- | --- |
| keySource | Enumerates the possible value of keySource for Encryption | 'Microsoft.CognitiveServices''Microsoft.KeyVault' |
| keyVaultProperties | Properties of KeyVault | KeyVaultProperties |

### FoundryAutoUpgrade

| Name | Description | Value |
| --- | --- | --- |
| mode | Gets or sets the auto-upgrade mode. | 'Disabled''Enabled' |
| plannedByMicrosoft | Gets or sets a value indicating whether the auto-upgrade is planned by Microsoft. | bool |
| scheduledAt | Gets or sets the scheduled time for the auto-upgrade. | string |
| statusReason | Gets or sets the status reason for the auto-upgrade configuration. | string |

### Identity

| Name | Description | Value |
| --- | --- | --- |
| type | The identity type. | 'None''SystemAssigned''SystemAssigned, UserAssigned''UserAssigned' |
| userAssignedIdentities | The list of user assigned identities associated with the resource. The user identity dictionary key references will be ARM resource ids in the form: '/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.ManagedIdentity/userAssignedIdentities/{identityName} | IdentityUserAssignedIdentities |

### IdentityUserAssignedIdentities

| Name | Description | Value |
| --- | --- | --- |

### IpRule

| Name | Description | Value |
| --- | --- | --- |
| value | An IPv4 address range in CIDR notation, such as '124.56.78.91' (simple IP address) or '124.56.78.0/24' (all addresses that start with 124.56.78). | string (required) |

### KeyVaultProperties

| Name | Description | Value |
| --- | --- | --- |
| identityClientId |  | string |
| keyName | Name of the Key from KeyVault | string |
| keyVaultUri | Uri of KeyVault | string |
| keyVersion | Version of the Key from KeyVault | string |

### ManagedClusterAgentHostingConfiguration

| Name | Description | Value |
| --- | --- | --- |
| clusterResourceId | Azure resource ID of the customer-owned AKS managed cluster that runs the hosted agent workloads. | string (required) |
| hostingManagementIdentityResourceId | Azure resource ID of the user-assigned managed identity used by the Foundry resource provider to manage the hosting configuration. The identity must be assigned to the Foundry account in identity.userAssignedIdentities. | string (required) |
| hostingType | Type of infrastructure used to host Foundry agents. | 'ManagedCluster' (required) |
| storageAccountResourceId | Azure resource ID of the customer-owned storage account used by the hosted agents. The storage account must be in the same subscription and region as the AKS cluster, and its data-plane endpoint must be reachable from the workload network. | string (required) |
| workloadIdentityResourceId | Azure resource ID of the separate user-assigned managed identity federated to service accounts on the AKS cluster. Hosted agents use this identity to access the Azure Storage blob data plane. | string (required) |

### MultiRegionSettings

| Name | Description | Value |
| --- | --- | --- |
| regions |  | RegionSetting[] |
| routingMethod | Multiregion routing methods. | 'Performance''Priority''Weighted' |

### NetworkInjection

| Name | Description | Value |
| --- | --- | --- |
| scenario | Specifies what features in AI Foundry network injection applies to. Currently only supports 'agent' for agent scenarios. 'none' means no network injection. | 'agent''none' |
| subnetArmId | Specify the subnet for which your Agent Client is injected into. | string |
| useMicrosoftManagedNetwork | Boolean to enable Microsoft Managed Network for subnet delegation | bool |

### NetworkRuleSet

| Name | Description | Value |
| --- | --- | --- |
| bypass | Setting for trusted services. | 'AzureServices''None' |
| defaultAction | The default action when no rule from ipRules and from virtualNetworkRules match. This is only used after the bypass property has been evaluated. | 'Allow''Deny' |
| ipRules | The list of IP address rules. | IpRule[] |
| virtualNetworkRules | The list of virtual network rules. | VirtualNetworkRule[] |

### RaiMonitorConfig

| Name | Description | Value |
| --- | --- | --- |
| adxStorageResourceId | The storage resource Id. | string |
| identityClientId | The identity client Id to access the storage. | string |

### RegionSetting

| Name | Description | Value |
| --- | --- | --- |
| customsubdomain | Maps the region to the regional custom subdomain. | string |
| name | Name of the region. | string |
| value | A value for priority or weighted routing methods. | int |

### Sku

| Name | Description | Value |
| --- | --- | --- |
| capacity | If the SKU supports scale out/in then the capacity integer should be included. If scale out/in is not possible for the resource this may be omitted. | int |
| family | If the service has different generations of hardware, for the same SKU, then that can be captured here. | string |
| name | The name of the SKU. Ex - P3. It is typically a letter+number code | string (required) |
| size | The SKU size. When the name field is the combination of tier and some other value, this would be the standalone code. | string |
| tier | This field is required to be implemented by the Resource Provider if the service has more than one tier, but is not required on a PUT. | 'Basic''Enterprise''Free''Premium''Standard' |

### TrustedCertificateSource

| Name | Description | Value |
| --- | --- | --- |
| certificateBundleReferences | References to secrets containing one or more PEM-encoded CA certificates. Each secret name and version pair must be unique within the source, using case-insensitive comparison. The same secret name can be referenced with different versions. | CertificateBundleReference[] (required) |
| resourceId | Azure resource ID of the Key Vault containing the referenced secrets. The account identity must have permission to read these secrets. | string (required) |
| type | Type of resource containing the certificate bundles. Currently only AzureKeyVault is supported. | 'AzureKeyVault' (required) |

### UserAssignedIdentity

| Name | Description | Value |
| --- | --- | --- |

### UserOwnedAmlWorkspace

| Name | Description | Value |
| --- | --- | --- |
| identityClientId | Identity Client id of a AML account resource. | string |
| resourceId | Full resource id of a AML account resource. | string |

### UserOwnedStorage

| Name | Description | Value |
| --- | --- | --- |
| identityClientId |  | string |
| resourceId | Full resource id of a Microsoft.Storage resource. | string |

### VirtualNetworkRule

| Name | Description | Value |
| --- | --- | --- |
| id | Full resource id of a vnet subnet, such as '/subscriptions/subid/resourceGroups/rg1/providers/Microsoft.Network/virtualNetworks/test-vnet/subnets/subnet1'. | string (required) |
| ignoreMissingVnetServiceEndpoint | Ignore missing vnet service endpoint or not. | bool |
| state | Gets the state of virtual network rule. | string |

::: zone-end