

# Using AWS Agent Registry with AWS Organizations

 AWS Agent Registry integrates with AWS Organizations so that you can automatically catalog supported resources across your organization’s member accounts and management account in a single registry.

To do this, you enable *auto-detection* for a registry. AWS Agent Registry then creates a record for each supported resource that it finds in your member accounts and management account, with no setup required in those accounts. For the supported resource types, see [What auto-detection discovers](#registry-organizations-what-is-discovered). A registry with organization-wide auto-detection is called an *organization-scoped registry*. It stays in sync as resources change and as accounts join or leave the organization.

This page explains how auto-detection works with AWS Organizations, how to enable it, and how to manage the records it produces.

**Manual records are still supported**  
Auto-detection populates a registry from resources it discovers. You can still create and manage records manually in the same registry. For how to tell auto-detected records apart from records you add yourself, see [Identifying auto-detected records](registry-auto-detection.md#registry-auto-detection-identifying).

## How auto-detection works with AWS Organizations
<a name="registry-organizations-how-it-works"></a>

### Accounts
<a name="registry-organizations-accounts"></a>

Two accounts take part in auto-detection:
+  **Management account** – The management account of your AWS organization enables trusted access for auto-detection and registers the delegated administrator. These are AWS Organizations operations that only the management account can perform.
+  **Registry administrator** – The account that owns the organization-scoped registry and its auto-detected records. We recommend using a **delegated administrator** account for this, following the AWS security best practice of least privilege. The management account can also own the registry, but we don’t recommend this.

For the limit on organization-scoped registries per Region, see [Organization scope and account scope](registry-auto-detection.md#registry-auto-detection-scopes) in [Auto-detecting resources in AWS Agent Registry](registry-auto-detection.md).

### What auto-detection discovers
<a name="registry-organizations-what-is-discovered"></a>

An organization-scoped registry discovers the supported resource types in every member account and the management account of the organization, in the registry’s Region. It discovers resources that already exist when you turn it on and resources created afterward. For the list of types and the fields each one fills in, see [Supported resource types for auto-detection](registry-auto-detection-resource-types.md).

For each discovered resource, AWS Agent Registry creates a record in the registry administrator’s registry. The record’s provenance `sourceId` is the Amazon Resource Name (ARN) of the source resource, so you can trace each record to the member account or management account it came from. There’s nothing to install or configure in those accounts.

For how records stay in sync, how to identify and enrich them, and when auto-detection is active, see [Auto-detecting resources in AWS Agent Registry](registry-auto-detection.md).

## Prerequisites
<a name="registry-organizations-prerequisites"></a>

Before you enable auto-detection, make sure you have the following:
+ Your accounts are members of an organization in AWS Organizations, with all features enabled. For more information, see [Enabling all features in your organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html) in the * AWS Organizations User Guide*.
+ You can sign in to the **management account** to enable trusted access and register the delegated administrator.
+ You can sign in to the account that will be the **registry administrator** — the delegated administrator is recommended — to create the organization-scoped registry.
+ You have the permissions described in [Permissions](#registry-organizations-permissions) in each of those accounts.

## Permissions
<a name="registry-organizations-permissions"></a>

### In the management account
<a name="registry-organizations-permissions-management"></a>

To enable trusted access and register the delegated administrator, the caller in the management account needs these AWS Organizations permissions:
+  `organizations:EnableAWSServiceAccess` 
+  `organizations:RegisterDelegatedAdministrator` 
+  `organizations:DeregisterDelegatedAdministrator` and `organizations:DisableAWSServiceAccess` to turn the feature off later

The management account also needs `iam:CreateServiceLinkedRole` to create the AWS Agent Registry service-linked role. This role must exist in the management account before an organization-scoped registry can be created — see Step 1 in "Enabling auto-detection across your organization".

### In the registry administrator account
<a name="registry-organizations-permissions-admin"></a>

To create and manage the organization-scoped registry and its records, the caller needs AWS Agent Registry permissions, including `agent-registry:CreateRegistry`, `agent-registry:UpdateRegistry`, `agent-registry:GetRegistry`, `agent-registry:ListRegistryRecords`, and `agent-registry:UpdateRegistryRecord`. For the full list and example policies, see [IAM Permissions](registry-iam-permissions.md).

## Enabling auto-detection across your organization
<a name="registry-organizations-enabling"></a>

Enabling auto-detection is a three-step process: the management account enables trusted access and registers a delegated administrator, and then the administrator creates an organization-scoped registry with auto-detection turned on.

**Note**  
The steps in this section must be performed in order. After you register the delegated administrator (step 2), it can take a short time for the organization state to propagate. Until it does, creating an organization-scoped registry (step 3) is rejected. See [Troubleshooting auto-detection](#registry-organizations-troubleshooting).

### Step 1: Enable trusted access and create the service-linked role (management account)
<a name="registry-organizations-step1"></a>

Sign in to the management account, enable trusted access for auto-detection, and make sure the management account has the AWS Agent Registry service-linked role.

**Important**  
The AWS Agent Registry service-linked role (`AWSServiceRoleForAgentRegistry`) must exist in the **management account** before an organization-scoped registry can be created — including when the registry is created by the delegated administrator rather than the management account. Enabling trusted access from the AWS Agent Registry console creates this role for you. If you set up with the AWS CLI or API, create it explicitly with the second command below.  
If the organization-scoped registry is encrypted with a customer managed key, the service-linked role must *also* exist in the **registry administrator** account (typically the delegated administrator) before `CreateRegistry` is called. The KMS key policy in that account names the service-linked role as a principal, and IAM rejects any key policy that references a principal that does not yet exist. Enabling trusted access provisions the role in the registry administrator account through ASLRP, but propagation can be briefly delayed — until the role lands there, `CreateRegistry` fails against the KMS key policy. To avoid this race, have the registry administrator account create the role directly with `aws iam create-service-linked-role --aws-service-name agent-registry.amazonaws.com`.  
Organization-scoped registries that do not use a customer managed key don’t need this extra step — `CreateRegistry` creates the service-linked role in the registry administrator account if it isn’t already there.

 **Console** 

1. Open the [AWS Agent Registry console — Settings](https://console.aws.amazon.com/agent-registry/home?region=us-east-1#/settings).

1. In the ** AWS Organizations integration details** section, choose **Edit**.

1. On the ** AWS Organizations settings** page, under **Trusted access**, turn on the **Enabled** toggle. This authorizes AWS Agent Registry to discover resources across member accounts and creates the `AWSServiceRoleForAgentRegistry` service-linked role in this account.

1. Under **Delegated administrator account**, enter the 12-digit account ID of the member account you want to use as the registry administrator.

1. Choose **Save**.

 ** AWS CLI** 

Enable trusted access for auto-detection:

```bash
aws organizations enable-aws-service-access \
  --service-principal agent-registry.amazonaws.com
```

Create the AWS Agent Registry service-linked role in the management account:

```bash
aws iam create-service-linked-role \
  --aws-service-name agent-registry.amazonaws.com
```

### Step 2: Register a delegated administrator (management account)
<a name="registry-organizations-step2"></a>

Still in the management account, register the account that will own the organization-scoped registry as the delegated administrator for auto-detection.

**Note**  
The account you register must already be a member of your organization. If it isn’t, add it in AWS Organizations before running this step.

 **Console** 

The delegated administrator is registered as part of Step 1 above. When you configure trusted access and enter the delegated administrator account ID on the AWS Organizations settings page, both steps are completed together.

 ** AWS CLI** 

Replace `<delegated-admin-account-id>` with the 12-digit account ID of the account you want to use as the registry administrator.

```bash
aws organizations register-delegated-administrator \
  --account-id <delegated-admin-account-id> \
  --service-principal agent-registry.amazonaws.com
```

### Step 3: Create an organization-scoped registry (registry administrator)
<a name="registry-organizations-step3"></a>

Sign in to the delegated administrator account and create a registry with an auto-detection configuration that sets `scope` to `ORGANIZATION` and `enabled` to `true`. `enabled` must be `true` for auto-detection to activate — if it’s `false`, the registry is created but its auto-detection status never becomes `ACTIVE` and no resources are detected.

 **Console** 

1. Open the [AWS Agent Registry console — Registry](https://console.aws.amazon.com/agent-registry/home?region=us-east-1#/registries).

1. Choose **Create registry**.

1. Complete the required fields (**Name**, and optionally **Description**, **Discovery Authorization**, **Record approval**, **KMS key**, and **Tags**).

1. Expand the **Auto-detection** section.

1. Turn on the **Enable auto-detection** toggle. The **Scope** options appear.

1. For **Scope**, choose **Organization**. The service access permissions are displayed. The console also lists any prerequisites that still need attention, such as enabling trusted access or registering a delegated administrator.

1. Choose **Create registry**.

 **Organization** is preselected when the console can confirm that your account can use organization scope. Otherwise, **Account** is preselected and you must select **Organization** before you continue. This happens when your account is neither the management account nor a registered delegated administrator, or when the console can’t verify your organization membership. For more information about the differences between the scopes, see [Organization scope and account scope](registry-auto-detection.md#registry-auto-detection-scopes).

**Note**  
Auto-detection runs in the current Region. To discover resources in other Regions, create a separate registry with auto-detection enabled in each Region. An organization can have only one organization-scoped registry with active auto-detection in each Region, regardless of which account owns the registry.

 ** AWS CLI** 

```bash
aws agent-registry-control create-registry \
  --name "my-organization-registry" \
  --description "Auto-detected resources across my organization" \
  --auto-detection-configuration '{"scope":"ORGANIZATION","enabled":true}' \
  --region my-region
```

When you run `get-registry` or `list-registries`, you see two separate status fields. The registry `status` field starts as `CREATING` and transitions to `READY` when provisioning completes. The `autoDetection.status` field is tracked separately: it is `INACTIVE` until auto-detection is running, then becomes `ACTIVE`. When the registry `status` is `READY` and `autoDetection.status` is `ACTIVE`, records begin to appear for supported resources across your member accounts.

**Note**  
Setting `enabled` to `true` requests auto-detection but is not sufficient on its own. The `autoDetection.status` field becomes `ACTIVE` only when both preconditions are met: trusted access is enabled for auto-detection, and the registry is owned by the management account or a registered delegated administrator. These conditions also have to propagate, which can take a short time after you enable trusted access or register a delegated administrator.

### Verify that resources are being detected
<a name="registry-organizations-verify"></a>

List the registry’s records and look for records created by auto-detection:

```bash
aws agent-registry-control list-registry-records \
  --registry-id <registry-id-or-arn> \
  --region my-region
```

**Note**  
On first setup, auto-detection discovers the resources that already exist in your member accounts, and this initial discovery can take up to 20 minutes. Records for preexisting resources might not appear immediately.

For how to tell auto-detected records apart from records you add yourself, see [Identifying auto-detected records](registry-auto-detection.md#registry-auto-detection-identifying).

## Turning off auto-detection for your organization
<a name="registry-organizations-turning-off"></a>

To stop discovering resources and delete the registry, see [Turning off auto-detection](registry-auto-detection.md#registry-auto-detection-turning-off). Use the `scope` parameter set to `ORGANIZATION` in the auto-detection configuration.

### Deregister the delegated administrator or disable trusted access
<a name="registry-organizations-deregister"></a>

To remove auto-detection at the organization level, the management account can deregister the delegated administrator and disable trusted access:

```bash
aws organizations deregister-delegated-administrator \
  --account-id <delegated-admin-account-id> \
  --service-principal agent-registry.amazonaws.com
```

```bash
aws organizations disable-aws-service-access \
  --service-principal agent-registry.amazonaws.com
```

Disabling trusted access, or deregistering a delegated administrator that owns the registry, also sets the registry’s `autoDetectionConfiguration.enabled` to `false` and its `autoDetection.status` to `INACTIVE`. The status reason shows "Trusted access was disabled for the organization."

**Important**  
If you re-enable trusted access after disabling it, auto-detection does not resume automatically. You must manually update the registry’s auto-detection configuration to set `enabled` back to `true`.

## Troubleshooting auto-detection
<a name="registry-organizations-troubleshooting"></a>

For troubleshooting auto-detection issues, see [Auto-detection errors](registry-troubleshooting.md#registry-troubleshooting-auto-detection) in the main troubleshooting page.