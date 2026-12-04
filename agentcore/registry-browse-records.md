

# Browse approved records

**Migration Now Open**  
 AWS Agent Registry has launched under the new `agent-registry` namespace. Support for the public preview `bedrock-agentcore` namespace will be discontinued on October 30, 2026. For migration instructions, see [Comprehensive registry migration guide](registry-faq.md).

As a consumer, you can browse the catalog of approved records in a registry using two data-plane APIs — `ListDiscoverableRegistryRecords` for paginated listing, and `BatchGetDiscoverableRegistryRecord` for bulk retrieval of full record content by record ID. Both APIs are only available under the `agent-registry` namespace. They return only records that have an approved revision, and each result shows that approved revision. A newer revision in **Draft**, **Pending approval**, or **Rejected** status doesn’t replace the approved one. Deprecated records and records without an approved revision aren’t returned. To search records with a natural-language query, use `SearchDiscoverableRegistryRecords` instead. See [Search for registry records](registry-search-records.md).

If the registry has a record visibility configuration, both APIs return only the approved records that the configuration allows for the caller. For more information, see [Entitlement-based discovery in AWS Agent Registry](registry-record-visibility.md).

**Note**  
 `ListDiscoverableRegistryRecords` and `BatchGetDiscoverableRegistryRecord` are only available under the `agent-registry` namespace. Registries created under the `bedrock-agentcore` namespace do not expose these APIs; use `SearchDiscoverableRegistryRecords`.

## List approved records
<a name="registry-browse-list"></a>

Use `ListDiscoverableRegistryRecords` to return paginated summaries of the approved records that you can discover in a registry. Without a record visibility configuration, that’s every approved record except quarantined records. Summaries do not include the record’s descriptors — use `BatchGetDiscoverableRegistryRecord` to fetch full descriptor content after identifying the records you need.

### Request parameters
<a name="registry-browse-list-parameters"></a>
+  **registryId** (required, path): ARN or ID of the registry to list from.
+  **maxResults** (optional): Maximum number of results per page. Valid range is 1–100.
+  **nextToken** (optional): Pagination token from a previous response. Omit for the first page.
+  **filters** (optional): A list of filter entries in the form `{"name": "<field>", "values": ["<value>"]}`. Supported filter names:
  +  `recordType` — Semantic type of the record. Valid values: `AGENT`, `MCP`, `SKILL`, `GATEWAY`, `CUSTOM`. Takes exactly one value.
  +  `descriptorType` — Primary descriptor key used by the record. Valid values: `a2aAgentCard`, `mcpServer`, `agentSkillsDefinition`, `custom`.

    Duplicate filter names are rejected. If you specify multiple values for `descriptorType`, the values are joined by **OR**. If you specify multiple filters, the filters are joined by **AND**.

Each summary in the response contains: `registryArn`, `recordArn`, `recordId`, `name`, `displayName`, `description`, `recordType`, `recordVersion`, `status`, `createdAt`, `updatedAt`. Summaries don’t include skill package download URLs. To get one, use `BatchGetDiscoverableRegistryRecord`.

### Response ordering and pagination
<a name="registry-browse-list-ordering"></a>

Results are sorted alphabetically by record name.

 `ListDiscoverableRegistryRecords` does not guarantee dense pages. Any individual response can contain fewer than `maxResults` records, or zero records, even when more matching records exist. Continue calling the API with the returned `nextToken` on each subsequent request until the response contains no `nextToken` (or `nextToken` is `null`) to retrieve every matching record.

Short and empty pages are more common under a record visibility configuration, because List omits the records that the configuration hides. An empty page that includes a `nextToken` doesn’t mean that the list is complete. When the configuration hides every record, the list ends with a successful, empty page that has no `nextToken`.

A `nextToken` continues only the list that it came from. Continue each list as the same caller. Send the token with the same `registryId` value and the same filters. Keep the filter entries, and the values within each entry, in their original order. A different `registryId` value, different filters, or a different order of filters or values fails with `ValidationException`. A token can expire. Adding, changing, or removing a record visibility configuration can also make a caller’s earlier tokens stop working. An invalid or expired token returns HTTP 400 (`ValidationException`) with the message `The pagination token is invalid or expired.` To continue, start the list again without a `nextToken`.

### Console
<a name="registry-browse-list-console"></a>

**Example**  

1. Open the [AWS Agent Registry console](https://console.aws.amazon.com/agent-registry/home?region=us-east-1#).

1. In the navigation pane, choose **Record directory**.

1. Choose the registry you want to browse. The page automatically calls `ListDiscoverableRegistryRecords` and displays the approved records in a paginated table.

1. (Optional) Use the **Properties** menu next to the search bar to filter by **Record type**.

1. Choose a record’s name to view its full descriptor content. For a Skills record with an approved skill package, you can download the package and view its checksum in the **Skill package** section, and browse its files under **Skill package files**. If you open the record from search results instead of the record list, the console doesn’t show the package.
Browsing the approved-record catalog with `ListDiscoverableRegistryRecords` is only available in the `agent-registry` namespace. The older Bedrock-AgentCore console does not have a **Record directory** page or a browse feature. To find records in a registry created under the `bedrock-agentcore` namespace, use the **Search records** tab on the registry detail page — see [Search for registry records](registry-search-records.md).

**Note**  
The **Record directory** page requires IAM-based inbound authorization on the selected registry. For JWT-authorized registries, call `ListDiscoverableRegistryRecords` directly with an HTTP client and a valid JWT bearer token.

### AWS CLI
<a name="registry-browse-list-cli"></a>

```bash
aws agent-registry list-discoverable-registry-records \
  --registry-id "<registryARN>" \
  --filters '[{"name": "recordType", "values": ["MCP"]}]' \
  --max-results 50 \
  --region us-east-1
```

To page through results, pass the `nextToken` value from the previous response, with the same filters:

```bash
aws agent-registry list-discoverable-registry-records \
  --registry-id "<registryARN>" \
  --filters '[{"name": "recordType", "values": ["MCP"]}]' \
  --next-token "<tokenFromPreviousResponse>" \
  --region us-east-1
```

### AWS SDK
<a name="registry-browse-list-sdk"></a>

```python
import boto3

client = boto3.client('agent-registry')

paginator = client.get_paginator('list_discoverable_registry_records')

for page in paginator.paginate(
    registryId='<registryARN>',
    filters=[{'name': 'recordType', 'values': ['MCP']}]
):
    for record in page['registryRecords']:
        print(f"{record['displayName']} ({record['name']}) - {record['recordType']} v{record['recordVersion']}")
```

### HTTP client
<a name="registry-browse-list-http"></a>

```bash
curl -X POST "https://agent-registry.<region>.api.aws/registries/<registryARN>/discoverable-records-list" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <accessToken>" \
  -d '{
    "filters": [{"name": "recordType", "values": ["MCP"]}],
    "maxResults": 50
  }'
```

## Batch retrieve approved records
<a name="registry-browse-batch-get"></a>

Use `BatchGetDiscoverableRegistryRecord` to retrieve the full descriptor content for up to 100 record IDs in a single call. Common use case: after browsing with `ListDiscoverableRegistryRecords` and identifying the records you want, fetch their descriptors in one call rather than making one `SearchDiscoverableRegistryRecords` call per record.

### Request parameters
<a name="registry-browse-batch-get-parameters"></a>
+  **entries** (required): A list of registry-scoped record groups. Provide exactly one entry, for a single registry per request.

  Each entry contains:
  +  **registryId** (required): ARN or ID of the registry.
  +  **recordIds** (required): List of 1–100 record ARNs or IDs to retrieve from the registry.

### Response
<a name="registry-browse-batch-get-response"></a>
+  **registryRecords**: Full record objects (with descriptors) for records that were successfully retrieved. For a SKILL record whose approved revision has a skill package, the record object also contains **artifact**:
  +  **downloadUrl**: A presigned URL that downloads the package. It’s valid for up to 5 minutes. To get a new URL, call `BatchGetDiscoverableRegistryRecord` again.
  +  **sha256**: The SHA-256 checksum of the package, as lowercase hexadecimal. Verify the downloaded package against it.

    The package is always the one from the approved revision. A new package that is still in review isn’t returned until it’s approved. `ListDiscoverableRegistryRecords` and `SearchDiscoverableRegistryRecords` don’t return **artifact**. For more information, see [Download a skill package](registry-skill-package-download.md).
+  **errors**: A per-record error list. Empty when every requested record was returned successfully.

The call returns HTTP 200 even on partial failure — records that could not be retrieved appear in the `errors` list rather than causing the whole call to fail. Each error entry echoes `registryId` and `recordId` from the request, plus an `errorCode`:
+  **RESOURCE\_NOT\_FOUND** — The record doesn’t exist or is deleted. It can also have no approved revision that can be discovered, or the record visibility configuration hides it from the caller. The API reports non-approved and hidden records with this code so that it doesn’t reveal that they exist. Don’t treat this code as proof that a record was deleted.
+  **ACCESS\_DENIED** — The caller is not authorized to read this specific record.
+  **INTERNAL\_ERROR** — A transient retrieval failure. Safe to retry the failed subset with exponential backoff.

Batch-level failures (the registry doesn’t exist, the caller has no access to the registry, unrecoverable service error) return through standard operation errors, not the per-record `errors` list.

When the record visibility configuration hides every requested record, an authorized batch that otherwise succeeds still returns HTTP 200. Each record that IAM allows the caller to read appears as a `RESOURCE_NOT_FOUND` entry. A record that IAM denies the caller keeps the `ACCESS_DENIED` code. If IAM denies every requested record, the request fails with HTTP 403 and the message `Caller is not authorized to read the requested records.` 

On a registry encrypted with a customer managed key, BatchGet can require that key. If AWS Key Management Service (AWS KMS) reports a problem with the key or its permissions, follow the KMS troubleshooting steps. For those steps, see [A KMS error on discovery after you add a record visibility configuration](registry-troubleshooting.md#registry-troubleshooting-record-visibility-kms).

An internal service failure can stop AWS Agent Registry from reading the data that it needs to evaluate the configuration. In that case, the whole request fails with HTTP 500 (`InternalServerException`). For recovery, see [An InternalServerException on Search, List, or BatchGet](registry-troubleshooting.md#registry-troubleshooting-record-visibility-internal-error).

 `BatchGetDiscoverableRegistryRecord` can reflect a new approval, and new custom metadata values, before `SearchDiscoverableRegistryRecords` does. For more information, see [Eventual consistency in AWS Agent Registry search](registry-search-records.md#registry-search-eventual-consistency).

### AWS CLI
<a name="registry-browse-batch-get-cli"></a>

```bash
aws agent-registry batch-get-discoverable-registry-record \
  --entries '[{"registryId": "<registryARN>", "recordIds": ["<recordId1>", "<recordId2>", "<recordId3>"]}]' \
  --region us-east-1
```

### AWS SDK
<a name="registry-browse-batch-get-sdk"></a>

```python
import boto3

client = boto3.client('agent-registry')

response = client.batch_get_discoverable_registry_record(
    entries=[
        {
            'registryId': '<registryARN>',
            'recordIds': ['<recordId1>', '<recordId2>', '<recordId3>']
        }
    ]
)

for record in response['registryRecords']:
    print(f"Retrieved: {record['displayName']} ({record['recordId']})")

for error in response['errors']:
    print(f"Failed: {error['recordId']} ({error['errorCode']}): {error.get('message', '')}")
```

### HTTP client
<a name="registry-browse-batch-get-http"></a>

```bash
curl -X POST "https://agent-registry.<region>.api.aws/discoverable-records-batch" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <accessToken>" \
  -d '{
    "entries": [
      {
        "registryId": "<registryARN>",
        "recordIds": ["<recordId1>", "<recordId2>", "<recordId3>"]
      }
    ]
  }'
```