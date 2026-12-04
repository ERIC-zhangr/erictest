---
title: "Method: entityTypes.writeFeatureValues"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/writeFeatureValues?hl=zh-cn
---

**Full name**: projects.locations.featurestores.entityTypes.writeFeatureValues

Writes feature values of one or more entities of an EntityType.

The feature values are merged into existing entities if any. The feature values to be written must have timestamp within the online storage retention.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{entityType}:writeFeatureValues`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`entityType`

`string`

Required. The resource name of the EntityType for the entities being written. value format: `projects/{project}/locations/{location}/featurestores/ {featurestore}/entityTypes/{entityType}`. For example, for a machine learning model predicting user clicks on a website, an EntityType id could be `user`.

### Request body

The request body contains data with the following structure:

Fields

`payloads[]`

`object (WriteFeatureValuesPayload)`

Required. The entities to be written. Up to 100,000 feature values can be written across all `payloads`.

### Response body

If successful, the response body is empty.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `entityType` resource:

- `aiplatform.entityTypes.writeFeatureValues`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).

## WriteFeatureValuesPayload

Contains feature values to be written for a specific entity.

Fields

`entityId`

`string`

Required. The id of the entity.

`featureValues`

`map (key: string, value: object (FeatureValue))`

Required. feature values to be written, mapping from feature id to value. Up to 100,000 `featureValues` entries may be written across all payloads. The feature generation time, aligned by days, must be no older than five years (1825 days) and no later than one year (366 days) in the future.

| JSON representation |
| --- |
| ``` FeatureValue ``` |
