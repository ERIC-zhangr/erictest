# Azure security baseline for Microsoft Foundry

来源：https://learn.microsoft.com/en-us/security/benchmark/azure/baselines/azure-ai-foundry-security-baseline

Important

This security baseline is based on a previous version of Microsoft Cloud Security Benchmark (v1.0) and may contain outdated guidance. For the latest security guidance, see the [Microsoft Foundry documentation](https://learn.microsoft.com/en-us/azure/ai-foundry/).

This security baseline applies guidance from the [Microsoft cloud security benchmark version 1.0](https://learn.microsoft.com/en-us/security/benchmark/azure/overview) to Microsoft Foundry. The Microsoft cloud security benchmark provides recommendations on how you can secure your cloud solutions on Azure. The content is grouped by the security controls defined by the Microsoft cloud security benchmark and the related guidance applicable to Foundry.

You can monitor this security baseline and its recommendations using Microsoft Defender for Cloud. Azure Policy definitions will be listed in the Regulatory Compliance section of the Microsoft Defender for Cloud portal page.

When a feature has relevant Azure Policy Definitions, they are listed in this baseline to help you measure compliance with the Microsoft cloud security benchmark controls and recommendations. Some recommendations may require a paid Microsoft Defender plan to enable certain security scenarios.

Note

**Features** not applicable to Foundry have been excluded.\*\*.

## Security profile

The security profile summarizes high-impact behaviors of Foundry, which may result in increased security considerations.

| Service Behavior Attribute | Value |
| --- | --- |
| Product Category | AI+ML |
| Customer can access HOST / OS | Full Access |
| Service can be deployed into customer's virtual network | True |
| Stores customer content at rest | True |

## Network security

*For more information, see the [Microsoft cloud security benchmark: Network security](https://learn.microsoft.com/security/benchmark/azure/mcsb-network-security).*

### NS-1: Establish network segmentation boundaries

#### Features

##### Virtual Network Integration

**Description**: Service supports deployment into customer's private Virtual Network (VNet). [Learn more](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-for-azure-services#services-that-can-be-deployed-into-a-virtual-network).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Shared |

**Configuration Guidance**: You can set up private link connection to access Foundry from your virtual network. You can use built-in Managed Network Isolation feature to provide network isolation for your computing resources on Foundry such as compute instance.

**Reference**: [How to configure a private link for Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/configure-private-link)

##### Network Security Group Support

**Description**: Service network traffic respects Network Security Groups rule assignment on its subnets. [Learn more](https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Feature notes**: Network Security Group (NSG) is supported by Foundry. It is customers' responsibility to ensure configuring the policies properly and apply the NSG to the resources.

**Configuration Guidance**: Use network security groups (NSG) to restrict or monitor traffic by port, protocol, source IP address, or destination IP address. Create NSG rules to restrict your service's open ports (such as preventing management ports from being accessed from untrusted networks). Be aware that by default, NSGs deny all inbound traffic but allow traffic from virtual network and Azure Load Balancers.

### NS-2: Secure cloud services with network controls

#### Features

##### Azure Private Link

**Description**: Service native IP filtering capability for filtering network traffic (not to be confused with NSG or Azure Firewall). [Learn more](https://learn.microsoft.com/en-us/azure/private-link/private-link-overview).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Configuration Guidance**: Deploy private endpoints for all Azure resources that support the Private Link feature, to establish a private access point for the resources.

**Reference**: [How to configure a private link for Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/configure-private-link)

##### Disable Public Network Access

**Description**: Service supports disabling public network access either through using service-level IP ACL filtering rule (not NSG or Azure Firewall) or using a 'Disable Public Network Access' toggle switch. [Learn more](https://learn.microsoft.com/en-us/security/benchmark/azure/security-controls-v3-network-security#ns-2-secure-cloud-services-with-network-controls).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Feature notes**: Disabling public internet access is supported by Foundry, customer may configure Azure Private Link for secured access to Foundry and compute resources.

**Configuration Guidance**: Disable public network access either using the service-level IP ACL filtering rule or a toggling switch for public network access.

**Reference**: [How to configure a private link for Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/configure-private-link)

## Identity management

*For more information, see the [Microsoft cloud security benchmark: Identity management](https://learn.microsoft.com/security/benchmark/azure/mcsb-identity-management).*

### IM-1: Use centralized identity and authentication system

#### Features

##### Azure AD Authentication Required for Data Plane Access

**Description**: Service supports using Azure AD authentication for data plane access. [Learn more](https://learn.microsoft.com/en-us/azure/active-directory/authentication/overview-authentication).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | True | Microsoft |

**Feature notes**: Azure Role-based access control is used to manage access to Foundry with pre-defined roles. Users in your Microsoft Entra ID should have roles assigned to access the resources within Foundry.

**Configuration Guidance**: No additional configurations are required as this is enabled on a default deployment.

**Reference**: [Role-based access control for Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/rbac-azure-ai-foundry)

##### Local Authentication Methods for Data Plane Access

**Description**: Local authentications methods supported for data plane access, such as a local username and password. [Learn more](https://learn.microsoft.com/en-us/azure/app-service/overview-authentication-authorization).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| False | Not Applicable | Not Applicable |

**Feature notes**: Local authentication to the data plane is not supported by Foundry. Customers should use Azure Entra ID to manage the access to the data plane. However, customer can configure local authentication for compute instance which is by default disabled.

**Configuration Guidance**: This feature is not supported to secure this service.

### IM-3: Manage application identities securely and automatically

#### Features

##### Managed Identities

**Description**: Data plane actions support authentication using managed identities. [Learn more](https://learn.microsoft.com/en-us/azure/active-directory/managed-identities-azure-resources/overview).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Feature notes**: Managed identity is supported by Foundry. However, customers should ensure the managed identity is properly configured for the target resources to enable the access.

**Configuration Guidance**: Use Azure managed identities instead of service principals when possible, which can authenticate to Azure services and resources that support Azure Active Directory (Azure AD) authentication. Managed identity credentials are fully managed, rotated, and protected by the platform, avoiding hard-coded credentials in source code or configuration files.

##### Service Principals

**Description**: Data plane supports authentication using service principals. [Learn more](https://learn.microsoft.com/en-us/powershell/azure/create-azure-service-principal-azureps).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Feature notes**: Service Principals are supported by Foundry and can be configured for resources supporting the AI project, including Storage Account and Azure Key Vault, etc.

**Configuration Guidance**: There is no current Microsoft guidance for this feature configuration. Please review and determine if your organization wants to configure this security feature.

### IM-7: Restrict resource access based on conditions

#### Features

##### Conditional Access for Data Plane

**Description**: Data plane access can be controlled using Azure AD Conditional Access Policies. [Learn more](https://learn.microsoft.com/en-us/azure/active-directory/conditional-access/overview).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Feature notes**: Conditional Access is supported by Foundry, however, customers need to configure the policies which are not by default enabled.

**Configuration Guidance**: Define the applicable conditions and criteria for Azure Active Directory (Azure AD) conditional access in the workload. Consider common use cases such as blocking or granting access from specific locations, blocking risky sign-in behavior, or requiring organization-managed devices for specific applications.

### IM-8: Restrict the exposure of credential and secrets

#### Features

##### Service Credential and Secrets Support Integration and Storage in Azure Key Vault

**Description**: Data plane supports native use of Azure Key Vault for credential and secrets store. [Learn more](https://learn.microsoft.com/en-us/azure/key-vault/secrets/about-secrets).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | True | Microsoft |

**Feature notes**: Customers may use Azure Key Vault to manage secrets like connection strings for your resource connections. For data isolation, secrets can't be retrieved across projects via APIs.

**Configuration Guidance**: No additional configurations are required as this is enabled on a default deployment.

**Reference**: [Foundry architecture](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/architecture)

## Privileged access

*For more information, see the [Microsoft cloud security benchmark: Privileged access](https://learn.microsoft.com/security/benchmark/azure/mcsb-privileged-access).*

### PA-1: Separate and limit highly privileged/administrative users

#### Features

##### Local Admin Accounts

**Description**: Service has the concept of a local administrative account. [Learn more](https://learn.microsoft.com/en-us/security/benchmark/azure/security-controls-v3-privileged-access#pa-1-separate-and-limit-highly-privilegedadministrative-users).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | True | Microsoft |

**Feature notes**: During the creation of a compute instance, customers can configure root access under security page. Avoid the usage of local authentication methods or accounts, these should be disabled wherever possible. Instead use Azure AD to authenticate where possible.

**Configuration Guidance**: No additional configurations are required as this is enabled on a default deployment.

**Reference**: [How to create and manage compute instances in Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/create-manage-compute)

### PA-7: Follow just enough administration (least privilege) principle

#### Features

##### Azure RBAC for Data Plane

**Description**: Azure Role-Based Access Control (Azure RBAC) can be used to managed access to service's data plane actions. [Learn more](https://learn.microsoft.com/en-us/azure/role-based-access-control/overview).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | True | Microsoft |

**Feature notes**: Azure Role-based access control is supported by Foundry with pre-defined roles. Customers need to assign the roles to users before they can access Foundry.

**Configuration Guidance**: No additional configurations are required as this is enabled on a default deployment.

**Reference**: [Role-based access control for Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/rbac-azure-ai-foundry)

### PA-8: Determine access process for cloud provider support

#### Features

##### Customer Lockbox

**Description**: Customer Lockbox can be used for Microsoft support access. [Learn more](https://learn.microsoft.com/en-us/azure/security/fundamentals/customer-lockbox-overview).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| False | Not Applicable | Not Applicable |

**Configuration Guidance**: This feature is not supported to secure this service.

## Data protection

*For more information, see the [Microsoft cloud security benchmark: Data protection](https://learn.microsoft.com/security/benchmark/azure/mcsb-data-protection).*

### DP-1: Discover, classify, and label sensitive data

#### Features

##### Sensitive Data Discovery and Classification

**Description**: Tools (such as Azure Purview or Azure Information Protection) can be used for data discovery and classification in the service. [Learn more](https://learn.microsoft.com/en-us/security/benchmark/azure/security-controls-v3-data-protection#dp-1-discover-classify-and-label-sensitive-data).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| False | Not Applicable | Not Applicable |

**Feature notes**: Sensitive Data Discovery and Classification is not supported by Foundry at this time. While data in transit and at rest are encrypted, customers need to consider configurable features including network isolation, access control, etc. to protect the data.

**Configuration Guidance**: This feature is not supported to secure this service.

### DP-2: Monitor anomalies and threats targeting sensitive data

#### Features

##### Data Leakage/Loss Prevention

**Description**: Service supports DLP solution to monitor sensitive data movement (in customer's content). [Learn more](https://learn.microsoft.com/en-us/security/benchmark/azure/security-controls-v3-data-protection#dp-2-monitor-anomalies-and-threats-targeting-sensitive-data).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| False | Not Applicable | Not Applicable |

**Feature notes**: Data Leakage/Loss Prevention (DLP) solution is not supported by Foundry at this time. Customer should consider applying controls which helps to secure the data, including network isolation, access management, etc.

**Configuration Guidance**: This feature is not supported to secure this service.

### DP-3: Encrypt sensitive data in transit

#### Features

##### Data in Transit Encryption

**Description**: Service supports data in-transit encryption for data plane. [Learn more](https://learn.microsoft.com/en-us/azure/security/fundamentals/double-encryption#data-in-transit).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | True | Microsoft |

**Feature notes**: Foundry uses encryption to protect data at rest and in transit. By default, Microsoft-managed keys are used for encryption.

**Configuration Guidance**: No additional configurations are required as this is enabled on a default deployment.

### DP-4: Enable data at rest encryption by default

#### Features

##### Data at Rest Encryption Using Platform Keys

**Description**: Data at-rest encryption using platform keys is supported, any customer content at rest is encrypted with these Microsoft managed keys. [Learn more](https://learn.microsoft.com/en-us/azure/security/fundamentals/encryption-atrest#encryption-at-rest-in-microsoft-cloud-services).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | True | Microsoft |

**Feature notes**: Azure AI is built on top of multiple Azure services. The data is stored securely using encryption keys that Microsoft provides by default.

**Configuration Guidance**: No additional configurations are required as this is enabled on a default deployment.

### DP-5: Use customer-managed key option in data at rest encryption when required

#### Features

##### Data at Rest Encryption Using CMK

**Description**: Data at-rest encryption using customer-managed keys is supported for customer content stored by the service. [Learn more](https://learn.microsoft.com/en-us/azure/security/fundamentals/encryption-models).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Feature notes**: Foundry uses encryption to protect data at rest and in transit. By default, Microsoft-managed keys are used for encryption. However, customers can use their own encryption keys (customer-managed keys, CMK). Customers choose to use this feature need to upload their keys into Azure Key Vault to benefit from the feature.

**Configuration Guidance**: If required for regulatory compliance, define the use case and service scope where encryption using customer-managed keys are needed. Enable and implement data at rest encryption using customer-managed key for those services.

**Reference**: [/azure/ai-services/encryption/cognitive-services-encryption-keys-portal](https://learn.microsoft.com/en-us/azure/ai-services/encryption/cognitive-services-encryption-keys-portal)

### DP-6: Use a secure key management process

#### Features

##### Key Management in Azure Key Vault

**Description**: The service supports Azure Key Vault integration for any customer keys, secrets, or certificates. [Learn more](https://learn.microsoft.com/en-us/azure/key-vault/general/overview).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | True | Microsoft |

**Feature notes**: When an Azure AI Hub resource is created, an Azure Key Vault is required as dependent resource.

**Configuration Guidance**: No additional configurations are required as this is enabled on a default deployment.

**Reference**: [Foundry architecture](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/architecture)

### DP-7: Use a secure certificate management process

#### Features

##### Certificate Management in Azure Key Vault

**Description**: The service supports Azure Key Vault integration for any customer certificates. [Learn more](https://learn.microsoft.com/en-us/azure/key-vault/certificates/certificate-scenarios).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| False | Not Applicable | Not Applicable |

**Configuration Guidance**: This feature is not supported to secure this service.

## Asset management

*For more information, see the [Microsoft cloud security benchmark: Asset management](https://learn.microsoft.com/security/benchmark/azure/mcsb-asset-management).*

### AM-2: Use only approved services

#### Features

##### Azure Policy Support

**Description**: Service configurations can be monitored and enforced via Azure Policy. [Learn more](https://learn.microsoft.com/en-us/azure/governance/policy/tutorials/create-and-manage).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Feature notes**: Foundry provides built-in Azure Policies. However, the policies are not enabled by default. Customers should review and choose to enable the policies where needed.

**Configuration Guidance**: Use Microsoft Defender for Cloud to configure Azure Policy to audit and enforce configurations of your Azure resources. Use Azure Monitor to create alerts when there is a configuration deviation detected on the resources. Use Azure Policy [deny] and [deploy if not exists] effects to enforce secure configuration across Azure resources.

**Reference**: [/azure/ai-services/policy-reference](../../../../azure/ai-services/policy-reference.md)

### AM-5: Use only approved applications in virtual machine

#### Features

##### Microsoft Defender for Cloud - Adaptive Application Controls

**Description**: Service can limit what customer applications run on the virtual machine using Adaptive Application Controls in Microsoft Defender for Cloud. [Learn more](https://learn.microsoft.com/en-us/azure/defender-for-cloud/adaptive-application-controls).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| False | Not Applicable | Not Applicable |

**Feature notes**: Microsoft Defender for Servers agent installation is currently not supported.

**Configuration Guidance**: This feature is not supported to secure this service.

## Logging and threat detection

*For more information, see the [Microsoft cloud security benchmark: Logging and threat detection](https://learn.microsoft.com/security/benchmark/azure/mcsb-logging-threat-detection).*

### LT-1: Enable threat detection capabilities

#### Features

##### Microsoft Defender for Service / Product Offering

**Description**: Service has an offering-specific Microsoft Defender solution to monitor and alert on security issues. [Learn more](https://learn.microsoft.com/en-us/azure/security-center/azure-defender).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Feature notes**: Microsoft Defender can be configured for various resources attached to Foundry. Customer can review the availability via the Micrsoft Defender Documentation.

**Configuration Guidance**: Use Azure Active Directory (Azure AD) as the default authentication method to control your management plane access. When you get an alert from Microsoft Defender for Key Vault, investigate and respond to the alert.

**Reference**: [Microsoft Defender products and services](https://learn.microsoft.com/en-us/defender/)

### LT-4: Enable logging for security investigation

#### Features

##### Azure Resource Logs

**Description**: Service produces resource logs that can provide enhanced service-specific metrics and logging. The customer can configure these resource logs and send them to their own data sink like a storage account or log analytics workspace. [Learn more](https://learn.microsoft.com/en-us/azure/azure-monitor/platform/platform-logs-overview).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | True | Microsoft |

**Feature notes**: Azure monitor and Azure Log Analytics provide monitoring and logging for the underlying resources used by Foundry.

**Configuration Guidance**: No additional configurations are required as this is enabled on a default deployment.

**Reference**: [Foundry architecture](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/architecture)

## Posture and vulnerability management

*For more information, see the [Microsoft cloud security benchmark: Posture and vulnerability management](https://learn.microsoft.com/security/benchmark/azure/mcsb-posture-vulnerability-management).*

### PV-3: Define and establish secure configurations for compute resources

#### Features

##### Azure Automation State Configuration

**Description**: Azure Automation State Configuration can be used to maintain the security configuration of the operating system. [Learn more](https://learn.microsoft.com/en-us/azure/automation/automation-dsc-overview).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| False | Not Applicable | Not Applicable |

**Configuration Guidance**: This feature is not supported to secure this service.

##### Azure Policy Guest Configuration Agent

**Description**: Azure Policy guest configuration agent can be installed or deployed as an extension to compute resources. [Learn more](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/guest-configuration).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Feature notes**: Foundry provides built-in Azure Policies. However, the policies are not enabled by default. Customers should review and choose to enable the policies where needed.

**Configuration Guidance**: There is no current Microsoft guidance for this feature configuration. Please review and determine if your organization wants to configure this security feature.

**Reference**: [/azure/ai-services/policy-reference](../../../../azure/ai-services/policy-reference.md)

##### Custom VM Images

**Description**: Service supports using user-supplied VM images or pre-built images from the marketplace with certain baseline configurations pre-applied. [Learn more](https://learn.microsoft.com/en-us/security/benchmark/azure/security-controls-v3-posture-vulnerability-management#pv-3-define-and-establish-secure-configurations-for-compute-resources).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| False | Not Applicable | Not Applicable |

**Feature notes**: The VM image on the compute resources is managed by Microsoft, and custom VM Images are not supported.

**Configuration Guidance**: This feature is not supported to secure this service.

##### Custom Containers Images

**Description**: Service supports using user-supplied container images or pre-built images from the marketplace with certain baseline configurations pre-applied. [Learn more](https://learn.microsoft.com/en-us/security/benchmark/azure/security-controls-v3-posture-vulnerability-management#pv-3-define-and-establish-secure-configurations-for-compute-resources).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Feature notes**: Customers may choose to use custom container image on the compute resources attached to the AI project.

**Configuration Guidance**: Use a pre-configured hardened image from a trusted supplier such as Microsoft or build the desired secure configuration baseline into the container image template

### PV-5: Perform vulnerability assessments

#### Features

##### Vulnerability Assessment using Microsoft Defender

**Description**: Service can be scanned for vulnerability scan using Microsoft Defender for Cloud or other Microsoft Defender services embedded vulnerability assessment capability (including Microsoft Defender for server, container registry, App Service, SQL, and DNS). [Learn more](https://learn.microsoft.com/en-us/azure/defender-for-cloud/deploy-vulnerability-assessment-tvm).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Configuration Guidance**: Follow recommendations from Microsoft Defender for Cloud for performing vulnerability assessments on your Azure virtual machines, container images, and SQL servers.

**Reference**: [Vulnerability management for Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/vulnerability-management)

### PV-6: Rapidly and automatically remediate vulnerabilities

#### Features

##### Azure Automation Update Management

**Description**: Service can use Azure Automation Update Management to deploy patches and updates automatically. [Learn more](https://learn.microsoft.com/en-us/azure/automation/update-management/overview).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| False | Not Applicable | Not Applicable |

**Feature notes**: Azure Automation Update is not supported by Foundry. Deployments may leverage VM images and Docker Images. The update/patch methods and frequency are documented in the documentation - Vulnerability management for Foundry (/en-us/azure/ai-foundry/concepts/vulnerability-management).

**Configuration Guidance**: This feature is not supported to secure this service.

## Endpoint security

*For more information, see the [Microsoft cloud security benchmark: Endpoint security](https://learn.microsoft.com/security/benchmark/azure/mcsb-endpoint-security).*

### ES-1: Use Endpoint Detection and Response (EDR)

#### Features

##### EDR Solution

**Description**: Endpoint Detection and Response (EDR) feature such as Azure Defender for servers can be deployed into the endpoint. [Learn more](https://learn.microsoft.com/en-us/microsoft-365/security/defender-endpoint/).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| False | Not Applicable | Not Applicable |

**Configuration Guidance**: This feature is not supported to secure this service.

### ES-2: Use modern anti-malware software

#### Features

##### Anti-Malware Solution

**Description**: Anti-malware feature such as Microsoft Defender Antivirus, Microsoft Defender for Endpoint can be deployed on the endpoint. [Learn more](https://learn.microsoft.com/en-us/azure/security-center/security-center-services?tabs=features-windows#supported-endpoint-protection-solutions-).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| False | Not Applicable | Not Applicable |

**Feature notes**: The Anti-Malware solution is not supported on the endpoints of Foundry. However, customers can choose to install anti-malware solutions on the compute instance. For details, please refer to /en-us/azure/ai-foundry/concepts/vulnerability-management#compute-instance.

**Configuration Guidance**: This feature is not supported to secure this service.

### ES-3: Ensure anti-malware software and signatures are updated

#### Features

##### Anti-Malware Solution Health Monitoring

**Description**: Anti-malware solution provides health status monitoring for platform, engine, and automatic signature updates. [Learn more](https://learn.microsoft.com/en-us/microsoft-365/security/defender-endpoint/manage-updates-baselines-microsoft-defender-antivirus).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Feature notes**: Customers can choose to install anti-malware solutions on the compute instance attached to the AI project.

**Configuration Guidance**: Configure your anti-malware solution to ensure the platform, engine and signatures are updated rapidly and consistently and their status can be monitored.

**Reference**: [Vulnerability management for Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/vulnerability-management)

## Backup and recovery

*For more information, see the [Microsoft cloud security benchmark: Backup and recovery](https://learn.microsoft.com/security/benchmark/azure/mcsb-backup-recovery).*

### BR-1: Ensure regular automated backups

#### Features

##### Azure Backup

**Description**: The service can be backed up by the Azure Backup service. [Learn more](https://learn.microsoft.com/en-us/azure/backup/backup-overview).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| True | False | Customer |

**Feature notes**: Azure backup can be configured on the storage account attached to the AI project.

**Configuration Guidance**: Enable Azure Backup and configure the backup source (such as Azure Virtual Machines, SQL Server, HANA databases, or File Shares) on a desired frequency and with a desired retention period. For Azure Virtual Machines, you can use Azure Policy to enable automatic backups.

**Reference**: [Configure and manage backup for Azure Blobs using Azure Backup](https://learn.microsoft.com/en-us/azure/backup/blob-backup-configure-manage?tabs=operational-backup)

##### Service Native Backup Capability

**Description**: Service supports its own native backup capability (if not using Azure Backup). [Learn more](https://learn.microsoft.com/en-us/security/benchmark/azure/security-controls-v3-backup-recovery#br-1-ensure-regular-automated-backups).

| Supported | Enabled By Default | Configuration Responsibility |
| --- | --- | --- |
| False | Not Applicable | Not Applicable |

**Feature notes**: Foundry doesn't provide a native backup feature. Customers should use Azure Backup for resources under the AI projects.

**Configuration Guidance**: This feature is not supported to secure this service.