---
title: "Method: entityTypes.exportFeatureValues"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/exportFeatureValues?hl=zh-cn
---

**Full name**: projects.locations.featurestores.entityTypes.exportFeatureValues

Exports feature values from all the entities of a target EntityType.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{entityType}:exportFeatureValues`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`entityType`

`string`

Required. The resource name of the EntityType from which to export feature values. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`

### Request body

The request body contains data with the following structure:

Fields

`destination`

`object (FeatureValueDestination)`

Required. Specifies destination location and format.

`featureSelector`

`object (FeatureSelector)`

Required. Selects Features to export values of.

`settings[]`

`object (DestinationFeatureSetting)`

Per-feature export settings.

`mode`

`Union type`

Required. The mode in which Feature values are exported. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`snapshotExport`

`object (SnapshotExport)`

Exports the latest feature values of all entities of the EntityType within a time range.

`fullExport`

`object (FullExport)`

Exports all historical values of all entities of the EntityType within a time range

End of mutually exclusive fields.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `entityType` resource:

- `aiplatform.entityTypes.exportFeatureValues`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).

## SnapshotExport

Describes exporting the latest feature values of all entities of the EntityType between [startTime, snapshotTime].

Fields

`snapshotTime`

`string (Timestamp format)`

Exports feature values as of this timestamp. If not set, retrieve values as of now. timestamp, if present, must not have higher than millisecond precision.

Uses RFC 3339, where generated output will always be Z-normalized and use 0, 3, 6 or 9 fractional digits. Offsets other than "Z" are also accepted. Examples: `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.

`startTime`

`string (Timestamp format)`

Excludes feature values with feature generation timestamp before this timestamp. If not set, retrieve oldest values kept in feature Store. timestamp, if present, must not have higher than millisecond precision.

Uses RFC 3339, where generated output will always be Z-normalized and use 0, 3, 6 or 9 fractional digits. Offsets other than "Z" are also accepted. Examples: `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.

| JSON representation |
| --- |
| ``` { "snapshotTime": string, "startTime": string } ``` |

## FullExport

Describes exporting all historical feature values of all entities of the EntityType between [startTime, endTime].

Fields

`startTime`

`string (Timestamp format)`

Excludes feature values with feature generation timestamp before this timestamp. If not set, retrieve oldest values kept in feature Store. timestamp, if present, must not have higher than millisecond precision.

Uses RFC 3339, where generated output will always be Z-normalized and use 0, 3, 6 or 9 fractional digits. Offsets other than "Z" are also accepted. Examples: `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.

`endTime`

`string (Timestamp format)`

Exports feature values as of this timestamp. If not set, retrieve values as of now. timestamp, if present, must not have higher than millisecond precision.

Uses RFC 3339, where generated output will always be Z-normalized and use 0, 3, 6 or 9 fractional digits. Offsets other than "Z" are also accepted. Examples: `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.

| JSON representation |
| --- |
| ``` { "startTime": string, "endTime": string } ``` |
