

# Sharing a registry across accounts with AWS RAM

You can share an AWS Agent Registry registry with other AWS accounts using AWS Resource Access Manager (RAM). With RAM sharing, accounts outside your own can discover, publish to, or administer records in your registry—without owning the registry itself.

When you share a registry, RAM creates and manages a resource-based policy on your behalf. You choose a managed permission that controls which actions the consumer account can perform, and RAM handles the rest.

## How cross-account sharing works
<a name="registry-cross-account-how-it-works"></a>

Cross-account sharing follows a three-step process:

1.  **Registry owner shares the registry**—The owner creates a RAM resource share, selects a managed permission, and adds one or more consumer account IDs as principals. RAM attaches a resource-based policy to the registry.

1.  **Consumer accepts the invitation**—For accounts outside the owner’s AWS Organization, RAM sends an invitation that the consumer must accept. For accounts within the same organization (with [RAM sharing with Organizations enabled](https://docs.aws.amazon.com/ram/latest/userguide/getting-started-sharing.html#getting-started-sharing-orgs)), acceptance is automatic—no invitation is required.

1.  **Consumer accesses the shared registry**—The consumer calls AWS Agent Registry APIs using their own credentials against the owner’s registry ARN. The actions they can perform depend on the managed permission attached to the share.

Cross-account sharing has the following key characteristics:
+ Only the registry owner can initiate sharing.
+ RAM creates and manages the resource-based policy on your behalf—you select a managed permission to control which actions it grants.
+ The managed permission you select determines what the consumer can do (discover, publish, or administer).
+ Control-plane registry mutations (`UpdateRegistry`, `DeleteRegistry`) always remain with the owner—they cannot be delegated through RAM.
+ If the registry has a record visibility configuration, AWS Agent Registry evaluates each shared-account caller against the owner’s single configuration, using that caller’s own attributes. Only the owner’s account can read or change the configuration. For more information, see [Record visibility configurations within authorization](registry-record-visibility-evaluation.md#registry-record-visibility-authorization-layering).

## Prerequisites
<a name="registry-cross-account-prerequisites"></a>

Before you share a registry, make sure you meet the following requirements:

 **In the registry owner account:** 
+ The registry is in `READY` status.
+ The caller has IAM permissions for AWS RAM operations (`ram:CreateResourceShare`, `ram:AssociateResourceShare`, `ram:DisassociateResourceShare`, `ram:DeleteResourceShare`, `ram:GetResourceShares`, `ram:GetResourceShareAssociations`) and `agent-registry:PutResourcePolicy`.

 **In the consumer account:** 
+ The caller has IAM permissions for the AWS Agent Registry actions that correspond to the managed permission attached to the share.
+ For external (cross-organization) shares, the caller also needs `ram:GetResourceShareInvitations` and `ram:AcceptResourceShareInvitation` (or `ram:RejectResourceShareInvitation`).

 **For organization-internal sharing:** 
+  AWS RAM sharing with AWS Organizations must be enabled. For more information, see [Enable sharing with AWS Organizations](https://docs.aws.amazon.com/ram/latest/userguide/getting-started-sharing.html#getting-started-sharing-orgs) in the * AWS RAM User Guide*.
+ When organization sharing is enabled, accounts within the organization do not need to accept invitations—the share takes effect automatically.

## RAM managed permissions for AWS Agent Registry
<a name="registry-cross-account-managed-permissions"></a>

When you share a registry, you attach an AWS RAM managed permission that controls which actions the consumer account can perform. AWS Agent Registry provides four managed permissions for sharing a registry and one for sharing a Publisher. These let you grant the minimum access needed for each use case.

### AWSRAMDefaultPermissionAgentRegistryReadOnly
<a name="registry-cross-account-permission-readonly"></a>

This is the default permission for the `agent-registry:Registry` resource type. When you create a resource share without specifying a permission, RAM attaches this permission automatically. It grants read-only access to registry metadata and records—both control-plane reads and data-plane discovery—but does not allow publishing records or invoking the registry’s Model Context Protocol (MCP) endpoint.

 **Use case:** Share a registry for visibility and auditing. The consumer can browse and search the catalog, but cannot publish, modify, or invoke tools through the MCP endpoint.

This permission grants the following actions to the consumer account:
+  `agent-registry:GetRegistry`—View registry configuration and metadata.
+  `agent-registry:GetRegistryRecord`—Read individual record details (control plane).
+  `agent-registry:ListRegistryRecords`—List all records in the registry (control plane).
+  `agent-registry:SearchDiscoverableRegistryRecords`—Search approved records using hybrid, semantic, or keyword search.
+  `agent-registry:GetDiscoverableRegistryRecord`—Get full details of an approved record (data plane).
+  `agent-registry:ListDiscoverableRegistryRecords`—List approved records (data plane).
+  `agent-registry:ListTagsForResource`—List the tags attached to the registry or a record. Read-only; it does not grant the ability to add or remove tags.

### AWSRAMPermissionAgentRegistryForConsumer
<a name="registry-cross-account-permission-consumer"></a>

This permission grants data-plane discovery access plus the ability to invoke the registry’s MCP endpoint. Use this permission for the **consumer** persona—AI agents or human users who need to discover and use tools registered in the catalog.

 **Use case:** Share a registry with an account whose agents need to discover tools and invoke them through the MCP endpoint. The consumer cannot create or manage records.

This permission grants the following actions to the consumer account:
+  `agent-registry:SearchDiscoverableRegistryRecords`—Search approved records.
+  `agent-registry:GetDiscoverableRegistryRecord`—Get full details of an approved record.
+  `agent-registry:ListDiscoverableRegistryRecords`—List approved records.
+  `agent-registry:InvokeRegistryMcp`—Invoke the registry’s MCP endpoint.

### AWSRAMPermissionAgentRegistryForPublisher
<a name="registry-cross-account-permission-publisher"></a>

This permission grants everything the Consumer permission grants, plus control-plane access to create, update, delete, and submit records for approval. Use this permission for the **publisher** persona—builders in a shared account who contribute resources to a centrally owned registry.

**Note**  
 *Publisher* in `AWSRAMPermissionAgentRegistryForPublisher` refers to the builder persona, not the Publisher construct used for public discovery. This managed permission grants record-authoring access to a registry. It is unrelated to sharing a verified Publisher identifier. For the Publisher construct, see [Publishers](registry-publishers.md). To share a Publisher across accounts, use the `AWSRAMPermissionAgentDiscoveryForPublisher` managed permission; see [Sharing Publishers with AWS Resource Access Manager](#registry-cross-account-publisher-sharing).

 **Use case:** Share a registry with a team that needs to publish MCP servers, agents, or tools into your catalog. The publisher can manage their own records and discover others, but cannot approve or reject records.

This permission grants the following actions to the consumer account:
+  `agent-registry:GetRegistry`—View registry configuration.
+  `agent-registry:CreateRegistryRecord`—Create new records.
+  `agent-registry:UpdateRegistryRecord`—Update existing records.
+  `agent-registry:DeleteRegistryRecord`—Delete records.
+  `agent-registry:GetRegistryRecord`—Read individual record details.
+  `agent-registry:ListRegistryRecords`—List all records.
+  `agent-registry:SubmitRegistryRecordForApproval`—Submit records for curator review.
+  `agent-registry:SearchDiscoverableRegistryRecords`—Search approved records.
+  `agent-registry:GetDiscoverableRegistryRecord`—Get full details of an approved record.
+  `agent-registry:ListDiscoverableRegistryRecords`—List approved records.
+  `agent-registry:InvokeRegistryMcp`—Invoke the registry’s MCP endpoint.
+  `agent-registry:ListTagsForResource`—List the tags attached to the registry or a record. Read-only; it does not grant the ability to add or remove tags.

### AWSRAMPermissionAgentRegistryForAdmin
<a name="registry-cross-account-permission-admin"></a>

This permission grants everything the Publisher permission grants, plus the ability to approve, reject, or deprecate records. Use this permission for the **admin** persona—a delegated administrator in another account who curates the shared registry on behalf of the owner.

 **Use case:** Share a registry with an account that manages the full record lifecycle—publishing, reviewing, and approving records—without owning the registry infrastructure itself. The admin cannot update or delete the registry.

This permission grants the following actions to the consumer account:
+  `agent-registry:GetRegistry`—View registry configuration.
+  `agent-registry:CreateRegistryRecord`—Create new records.
+  `agent-registry:UpdateRegistryRecord`—Update existing records.
+  `agent-registry:UpdateRegistryRecordStatus`—Approve, reject, or deprecate records.
+  `agent-registry:DeleteRegistryRecord`—Delete records.
+  `agent-registry:GetRegistryRecord`—Read individual record details.
+  `agent-registry:ListRegistryRecords`—List all records.
+  `agent-registry:SubmitRegistryRecordForApproval`—Submit records for curator review.
+  `agent-registry:SearchDiscoverableRegistryRecords`—Search approved records.
+  `agent-registry:GetDiscoverableRegistryRecord`—Get full details of an approved record.
+  `agent-registry:ListDiscoverableRegistryRecords`—List approved records.
+  `agent-registry:InvokeRegistryMcp`—Invoke the registry’s MCP endpoint.
+  `agent-registry:ListTagsForResource`—List the tags attached to the registry or a record. Read-only; it does not grant the ability to add or remove tags.

### AWSRAMPermissionAgentDiscoveryForPublisher
<a name="registry-cross-account-permission-discovery-publisher"></a>

This is the default and only managed permission for the `agent-registry:Publisher` resource type. When you share a Publisher without specifying a permission, AWS RAM attaches this permission automatically. It lets an account that you share with view the Publisher and associate its own registry records with it. For details, see [Sharing Publishers with AWS Resource Access Manager](#registry-cross-account-publisher-sharing).

This permission grants the following actions to the account that you share with:
+  `agent-registry:GetPublisher`—View a summary of the shared Publisher.
+  `agent-registry:ListPublishers`—List the Publishers shared with the account.
+  `agent-registry:AssociatePublisher`—Associate the account’s own registry records with the Publisher.
+  `agent-registry:DisassociatePublisher`—Disassociate the account’s own registry records from the Publisher.
+  `agent-registry:ListPublisherAssociations`—List the account’s own associations with the Publisher.

### Choosing a managed permission
<a name="registry-cross-account-choosing-permission"></a>


| If you want the consumer to…​ | Choose this permission | 
| --- | --- | 
| Browse and search the catalog (read-only, no MCP invoke) |  `AWSRAMDefaultPermissionAgentRegistryReadOnly`  | 
| Discover tools and invoke the MCP endpoint |  `AWSRAMPermissionAgentRegistryForConsumer`  | 
| Publish and manage records \+ discover tools |  `AWSRAMPermissionAgentRegistryForPublisher`  | 
| Full record lifecycle (publish \+ approve/reject/deprecate) |  `AWSRAMPermissionAgentRegistryForAdmin`  | 

**Tip**  
We recommend the **Consumer** permission for typical sharing scenarios where the consumer account’s agents need to discover and invoke tools.

A record visibility configuration doesn’t filter `GetRegistryRecord` or `ListRegistryRecords`. The **ReadOnly**, **Publisher**, and **Admin** permissions grant these reads, so they expose records regardless of what the record visibility configuration allows. If a record visibility configuration restricts what a shared account discovers, share with the **Consumer** permission. For more information, see [Restrict the read paths that a record visibility configuration doesn’t filter](registry-record-visibility-security.md#registry-record-visibility-security-paths).

**Note**  
If the consumer account manages records with AWS CloudFormation (`AWS::AgentRegistry::Registry` or `AWS::AgentRegistry::RegistryRecord`), use the **Publisher** or **Admin** permission. The CloudFormation handlers call `agent-registry:ListTagsForResource` on their create, read, update, and delete paths, and the **Consumer** permission does not grant that action.

### Creating a customer-managed permission
<a name="registry-cross-account-customer-managed-permission"></a>

For advanced use cases—such as restricting access to only records created by a specific account using condition keys—you can create a customer-managed RAM permission. Customer-managed permissions let you define custom `Condition` blocks that reference AWS Agent Registry condition keys.

For more information about creating customer-managed permissions, see [Shareable resources](https://docs.aws.amazon.com/ram/latest/userguide/shareable.html) in the * AWS RAM User Guide*.

For the condition keys available for AWS Agent Registry, see [Condition keys for fine-grained record access](#registry-cross-account-condition-keys).

## Share a registry with another account
<a name="registry-cross-account-share-registry"></a>

Only the registry owner can initiate sharing.

### Console
<a name="registry-cross-account-share-console"></a>

1. Open the [AWS Agent Registry console](https://console.aws.amazon.com/agent-registry/home?region=us-east-1#/registries).

1. Choose the registry you want to share.

1. On the registry details page, scroll down to the **Registry sharing** section.

1. Choose **Share registry**.

1. In the **Share registry** panel, under ** AWS Resource Access Manager (RAM) share**, choose one of the following:
   +  ** AWS Organization-only RAM share**—The accounts you specify must be in your AWS Organization. Sharing with AWS Organizations must be enabled from the [AWS RAM Settings page](https://docs.aws.amazon.com/ram/latest/userguide/getting-started-sharing.html#getting-started-sharing-orgs).
   +  **External RAM share**—The accounts can be in your AWS Organization or outside of it.

1. Under ** AWS RAM share managed permission**, select a managed permission from the dropdown. This is required—you must select a permission before you can share.

   For help choosing a permission, see [Choosing a managed permission](#registry-cross-account-choosing-permission).

1. Under **Accounts**, enter the AWS account ID of each account you want to share with. Choose **Add another account** to add more.

1. Choose **Share**.

The **Registry sharing** table shows the association. For external shares, the **Association status** shows **Associating** until the consumer accepts the invitation.

### AWS CLI
<a name="registry-cross-account-share-cli"></a>

Use the `create-resource-share` command to create a RAM resource share with the registry ARN and the consumer account ID:

```bash
aws ram create-resource-share \
  --name "my-registry-share" \
  --resource-arns "arn:aws:agent-registry:us-east-1:111122223333:registry/MyRegistryId" \
  --principals "444455556666" \
  --permission-arns "arn:aws:ram::aws:permission/AWSRAMPermissionAgentRegistryForConsumer" \
  --allow-external-principals
```

Replace the following:
+  `my-registry-share`—A descriptive name for the resource share.
+ The registry ARN—The ARN of the registry you want to share.
+  `444455556666`—The AWS account ID of the consumer.
+ The permission ARN—The ARN of the managed permission to attach. Omit `--permission-arns` to use the default `AWSRAMDefaultPermissionAgentRegistryReadOnly`.
+  `--allow-external-principals`—Include this flag if the consumer account is outside your AWS Organization. Omit it for organization-internal sharing.

Verify the share is active:

```bash
aws ram get-resource-share-associations \
  --association-type RESOURCE \
  --resource-arns "arn:aws:agent-registry:us-east-1:111122223333:registry/MyRegistryId"
```

## Accept a sharing invitation
<a name="registry-cross-account-accept"></a>

When a registry is shared with an account outside the owner’s AWS Organization, the consumer account receives an invitation. The consumer must accept the invitation before they can access the shared registry.

**Note**  
If both accounts are in the same AWS Organization and AWS RAM sharing with Organizations is enabled, acceptance is automatic—no invitation is required and you can skip this step.

### Console
<a name="registry-cross-account-accept-console"></a>

1. Open the [AWS Agent Registry console](https://console.aws.amazon.com/agent-registry/home?region=us-east-1#/registries).

1. At the top of the **Registry** overview page, a blue banner shows pending share requests (up to 3 are displayed at a time):

    *"New registry share request—Account 111122223333 wants to share registry MyRegistryId with you on Aug 11, 2026."* 

1. Choose **Accept**.

After you accept, the shared registry appears in the consumer’s registry list. You can also choose **View invitation details** to see the share in the AWS RAM console.

### AWS CLI
<a name="registry-cross-account-accept-cli"></a>

Find the pending invitation:

```bash
aws ram get-resource-share-invitations \
  --query 'resourceShareInvitations[?status==`PENDING`]'
```

Accept the invitation using the invitation ARN from the response:

```bash
aws ram accept-resource-share-invitation \
  --resource-share-invitation-arn "arn:aws:ram:us-east-1:111122223333:resource-share-invitation/12345678-abcd-efgh-ijkl-123456789012"
```

## Reject a sharing invitation
<a name="registry-cross-account-reject"></a>

If you do not want to access a shared registry, you can reject the invitation. Rejecting an invitation means you will not have access to the shared registry.

### Console
<a name="registry-cross-account-reject-console"></a>

1. Open the [AWS Agent Registry console](https://console.aws.amazon.com/agent-registry/home?region=us-east-1#/registries).

1. At the top of the **Registry** overview page, locate the pending share request banner.

1. Choose **Reject**.

### AWS CLI
<a name="registry-cross-account-reject-cli"></a>

Find the pending invitation:

```bash
aws ram get-resource-share-invitations \
  --query 'resourceShareInvitations[?status==`PENDING`]'
```

Reject the invitation:

```bash
aws ram reject-resource-share-invitation \
  --resource-share-invitation-arn "arn:aws:ram:us-east-1:111122223333:resource-share-invitation/12345678-abcd-efgh-ijkl-123456789012"
```

**Note**  
After you accept a sharing invitation, permissions might take a short time to propagate.

## Access a shared registry
<a name="registry-cross-account-access"></a>

After the share is active (either through accepting an invitation or automatic organization-level acceptance), the consumer calls AWS Agent Registry APIs using their own credentials against the owner’s registry ARN. The specific operations available depend on the managed permission attached to the share. If the registry has a record visibility configuration, the discovery calls return only the approved records that the configuration allows for the consumer’s caller.

 **Example: Discover records as a consumer** 

```bash
# List approved records in the shared registry
aws agent-registry list-discoverable-registry-records \
  --registry-id "arn:aws:agent-registry:us-east-1:111122223333:registry/MyRegistryId"

# Search for tools
aws agent-registry search-discoverable-registry-records \
  --registry-ids "arn:aws:agent-registry:us-east-1:111122223333:registry/MyRegistryId" \
  --search-query "order management"

# Get full record details
aws agent-registry batch-get-discoverable-registry-record \
  --entries '[{"registryId":"arn:aws:agent-registry:us-east-1:111122223333:registry/MyRegistryId","recordIds":["arn:aws:agent-registry:us-east-1:111122223333:registry/MyRegistryId/record/MyRecordId"]}]'
```

 **Example: Publish a record as a publisher** 

```bash
aws agent-registry-control create-registry-record \
  --registry-id "arn:aws:agent-registry:us-east-1:111122223333:registry/MyRegistryId" \
  --name "my-mcp-server" \
  --display-name "Order Management MCP Server" \
  --record-type MCP \
  --descriptors '{"mcpServer": {"data": "{\"name\": \"order-mgmt\", \"description\": \"Order management tools\", \"version\": \"1.0.0\"}", "dataSchemaVersion": "2025-12-11"}}' \
  --record-version "1.0"
```

## Stop sharing with an account
<a name="registry-cross-account-stop-sharing"></a>

To revoke a consumer’s access to your shared registry, remove the consumer account from the resource share.

### Console
<a name="registry-cross-account-stop-sharing-console"></a>

1. Open the [AWS Agent Registry console](https://console.aws.amazon.com/agent-registry/home?region=us-east-1#/registries).

1. Choose the registry you are sharing.

1. On the registry details page, scroll down to the **Registry sharing** section.

1. Select the account you want to remove.

1. Choose **Stop sharing**.

The consumer immediately loses access to the registry. There might be a short propagation delay (up to 30 seconds) before access is fully revoked.

### AWS CLI
<a name="registry-cross-account-stop-sharing-cli"></a>

Use `disassociate-resource-share` to remove a consumer account from the share:

```bash
aws ram disassociate-resource-share \
  --resource-share-arn "arn:aws:ram:us-east-1:111122223333:resource-share/12345678-1234-1234-1234-123456789012" \
  --principals "444455556666"
```

Verify the principal is disassociated:

```bash
aws ram get-resource-share-associations \
  --association-type PRINCIPAL \
  --resource-share-arns "arn:aws:ram:us-east-1:111122223333:resource-share/12345678-1234-1234-1234-123456789012"
```

To delete the entire resource share (removing all consumer accounts at once):

```bash
aws ram delete-resource-share \
  --resource-share-arn "arn:aws:ram:us-east-1:111122223333:resource-share/12345678-1234-1234-1234-123456789012"
```

## Condition keys for fine-grained record access
<a name="registry-cross-account-condition-keys"></a>

 AWS Agent Registry provides two service-specific condition keys. You can use these keys in customer-managed RAM permissions, IAM identity policies, and SCPs to control access at the individual record level. They are especially useful when sharing a registry across accounts, where you want a consumer account to act only on the records it owns or that originate from its own account, even though another account owns the registry itself.

Both keys are resolved at authorization time from the stored record and cannot be set from request input, so a consumer cannot spoof them to gain access to records that belong to other accounts.

### Registry record condition keys
<a name="registry-cross-account-condition-keys-list"></a>

The following condition keys apply to the record-level operations listed in the **API operations** column.


| Condition key | Type | API operations | Description | 
| --- | --- | --- | --- | 
|  `agent-registry:RecordCreatorAccount`  | String |  `GetRegistryRecord`, `UpdateRegistryRecord`, `DeleteRegistryRecord`, `SubmitRegistryRecordForApproval`, `UpdateRegistryRecordStatus`, `GetDiscoverableRegistryRecord`  | Filters access by the AWS account ID of the principal that created the registry record. Resolved at authorization time from the stored record; cannot be set from request input. | 
|  `agent-registry:RecordSourceAccount`  | String |  `GetRegistryRecord`, `UpdateRegistryRecord`, `DeleteRegistryRecord`, `SubmitRegistryRecordForApproval`, `UpdateRegistryRecordStatus`, `GetDiscoverableRegistryRecord`  | Filters access by the AWS account ID of the source resource associated with a registry record—for example, the account where an auto-detected resource resides. Resolved at authorization time from the stored record; cannot be set from request input. | 

**Note**  
These condition keys are evaluated only on operations that reference a specific record. They are *not* evaluated on:
+  `CreateRegistryRecord`—the record does not exist yet at creation time, so there is no stored creator or source account to compare against.
+  `SearchDiscoverableRegistryRecords`, `ListRegistryRecords`, and `ListDiscoverableRegistryRecords`—these operations return summaries for all matching records regardless of condition-key restrictions. The keys apply to individual record-read and record-write operations, not to search or list enumeration.

If you need to keep records from other accounts entirely out of a consumer’s view, do not grant the search and list actions in the shared permission. To vary which approved records a shared account discovers, use a record visibility configuration that tests the caller’s account ID. For an example, see [Allow specific accounts, including a shared account](registry-record-visibility-examples.md#registry-record-visibility-examples-account).

### Example: Restrict access to records the consumer created
<a name="registry-cross-account-condition-keys-example-creator"></a>

The following customer-managed RAM permission allows a consumer to read, update, and delete only records where the creator account matches the consumer’s own account:

```json
{
  "Effect": "Allow",
  "Action": [
    "agent-registry:GetDiscoverableRegistryRecord",
    "agent-registry:GetRegistryRecord",
    "agent-registry:UpdateRegistryRecord",
    "agent-registry:DeleteRegistryRecord"
  ],
  "Condition": {
    "StringEquals": {
      "agent-registry:RecordCreatorAccount": "${aws:PrincipalAccount}"
    }
  }
}
```

The `${aws:PrincipalAccount}` policy variable resolves dynamically at evaluation time—each consumer can only access records they themselves created, even within a shared registry.

### Example: Restrict access to records that originate from the consumer’s account
<a name="registry-cross-account-condition-keys-example-source"></a>

The following customer-managed RAM permission allows a consumer to read only records whose source resource resides in the consumer’s own account—useful when records are auto-detected from resources owned by the consumer:

```json
{
  "Effect": "Allow",
  "Action": [
    "agent-registry:GetDiscoverableRegistryRecord",
    "agent-registry:GetRegistryRecord"
  ],
  "Condition": {
    "StringEquals": {
      "agent-registry:RecordSourceAccount": "${aws:PrincipalAccount}"
    }
  }
}
```

For instructions on creating a customer-managed RAM permission, see [Creating a customer-managed permission](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-create-permission.html) in the * AWS RAM User Guide*.

## Sharing Publishers with AWS Resource Access Manager
<a name="registry-cross-account-publisher-sharing"></a>

You can share a Publisher that you own with other AWS accounts by using AWS Resource Access Manager (AWS RAM). An account that you share with can view the Publisher and associate its own registry records with it. You keep ownership and full control of the Publisher.

**Important**  
Publishers are global resources. You can create a Publisher from any AWS Region. However, you must create and manage Publisher resource shares in the US East (N. Virginia) Region (`us-east-1`).

### How sharing works
<a name="registry-cross-account-publisher-sharing-how"></a>

To share a Publisher, you create a resource share in AWS RAM, attach a managed permission, and invite the accounts you want to share with. Complete the following steps as the Publisher owner.

1. Open AWS RAM in the US East (N. Virginia) Region (`us-east-1`). Create a resource share, add your Publisher, and choose the accounts to share it with.

1. Attach the AWS managed permission `AWSRAMPermissionAgentDiscoveryForPublisher`. This permission grants each account that you share with the following actions on the Publisher:
   +  `agent-registry:GetPublisher` 
   +  `agent-registry:ListPublishers` 
   +  `agent-registry:AssociatePublisher` 
   +  `agent-registry:DisassociatePublisher` 
   +  `agent-registry:ListPublisherAssociations` 

     For more information about registry sharing permissions, see [RAM managed permissions for AWS Agent Registry](#registry-cross-account-managed-permissions).

1. Ask each account that you share with to accept the invitation in `us-east-1`.

1. After the share is active, those accounts can use the Publisher in any AWS Region.

### What accounts you share with can do
<a name="registry-cross-account-publisher-sharing-consumer"></a>

An account that you share with can view your Publisher and associate its own registry records with it. It cannot see other accounts' associations or your Publisher’s tags. The following table describes how each action behaves for an account that you share with.


| Action | Behavior for an account you share with | 
| --- | --- | 
|  `ListPublishers`  | Returns the Publishers that the account owns first, and then the active Publishers shared with it. | 
|  `GetPublisher`  | Returns a summary of the shared Publisher. | 
|  `AssociatePublisher` / `DisassociatePublisher`  | Associates or disassociates the account’s own registry records with the shared Publisher. | 
|  `ListPublisherAssociations`  | With a Publisher ARN, returns only the account’s own associations with the shared Publisher. Associations that other accounts make are never visible. | 
|  `ListTagsForResource`  | Not available. A Publisher’s tags are visible only to its owner, because tags can contain sensitive information. | 

### What the Publisher owner sees
<a name="registry-cross-account-publisher-sharing-owner"></a>

As the Publisher owner, you can see every association with your Publisher, but not the content of the records that other accounts associate. The following points describe what you can and cannot access:
+  `ListPublisherAssociations` on your Publisher returns every association, including the associations that accounts you share with make. Each association includes the record’s ARN and its status.
+ You cannot read the content of a record that another account associates with your Publisher, because that record stays in the other account’s registry. A call such as `GetRegistryRecord` on that record returns `AccessDeniedException`.
+ To give you read access, the other account can share its registry with you through AWS RAM. This share exposes every record in that registry, not only the records associated with your Publisher.

### Stop sharing a Publisher
<a name="registry-cross-account-publisher-sharing-stop"></a>

When you remove an account from the resource share, or delete the share, that account loses access to the Publisher. AWS RAM also removes the account’s associations with the Publisher. You manage the share in the US East (N. Virginia) Region (`us-east-1`).

## Troubleshooting
<a name="registry-cross-account-troubleshooting"></a>


| Symptom | Likely cause | Resolution | 
| --- | --- | --- | 
| Consumer gets `AccessDeniedException` after accepting the invitation | The share is not yet fully active, or the consumer’s IAM role is missing `agent-registry:*` permissions. | Confirm the share status is `ACTIVE` using `aws ram get-resource-shares --resource-owner OTHER-ACCOUNTS`. Verify the consumer’s identity policy includes the actions granted by the managed permission. | 
| Resource association status shows `FAILED` after creating the share | The registry ARN was not accepted by RAM. | Confirm the ARN starts with `arn:aws:agent-registry:` and the registry is in `READY` status. | 
| Consumer cannot find a pending invitation | The accounts are in the same AWS Organization with RAM organization sharing enabled. | Acceptance is automatic for organization-internal shares. Verify the shared registry appears in `aws ram list-resources --resource-owner OTHER-ACCOUNTS --resource-type agent-registry:Registry`. | 
| Consumer can call `list-discoverable-registry-records` but `search` or `batch-get` returns 403 | A customer-managed RAM permission is attached that grants only `ListDiscoverableRegistryRecords` without `SearchDiscoverableRegistryRecords` or `GetDiscoverableRegistryRecord`. | Verify which permission is attached using `aws ram list-resource-share-permissions --resource-share-arn …​`. Switch to an AWS managed permission (all four include list, search, and get), or update the customer-managed permission to include the missing actions. | 
| After stopping sharing, the consumer can still access the registry briefly | Resource-based policy propagation has a short delay. | Wait approximately 30 seconds and retry. Access revocation is eventually consistent. | 
|  `ram:CreateResourceShare` returns `AccessDeniedException`  | The owner’s IAM role is missing RAM permissions. | Attach `ram:CreateResourceShare` and `agent-registry:PutResourcePolicy` to the owner’s IAM role. | 
| Consumer’s discovery calls succeed but return fewer records than expected, or none | The owner’s record visibility configuration doesn’t allow those records for the consumer’s caller. | Ask the registry owner to check the record visibility configuration against the caller’s account ID and attributes. See [Record visibility configurations](registry-troubleshooting.md#registry-troubleshooting-record-visibility) in Troubleshooting. | 