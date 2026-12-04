---
title: "API errors"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/api-errors?hl=zh-cn
---

This guide provides a list of errors that you might encounter from using
generative AI components of the Agent Platform API. The errors follow
the [error model](https://docs.cloud.google.com/apis/design/errors) of the Google Cloud API, which recommends
that we provide guidance on the causes and the solutions specific to the
generative AI models.

## API errors

This table provides API error codes and descriptions.

| HTTP error code | Canonical error code | Cause | Example | Solution |
| --- | --- | --- | --- | --- |
| 400 | `INVALID_ARGUMENT / FAILED_PRECONDITION` | Request fails API validation, or you tried to access a model that requires allowlisting or is disallowed by the organization's policy. | Request exceeds the model's input token limit. | Review the model-specific limits. See [Google models](../../models/google-models.md). |
| 401 | `UNAUTHENTICATED` | Request isn't authenticated due to a missing, invalid, or expired OAuth token. | Request has invalid authentication credentials. | Verify that the Authorization header contains a valid access token. If you're using the Google Cloud CLI, run `gcloud auth print-access-token` to generate a valid token. |
| 403 | `PERMISSION_DENIED` | Client doesn't have sufficient permission to call the API. | Service account doesn't have permission to access the Cloud Storage bucket hosting image or video resources. | 1. Verify that all necessary APIs are enabled, and the service account has the right permission to access the selected Agent Platform service. See [Access control](../../models/access-control.md). 2. Agent Platform per-product, per-project service account (P4SA) is granted the necessary permission to access resources referenced in the input. |
| 404 | `NOT_FOUND` | No valid object is found from the designated URL. | Image file not found in the storage URL. | Check and fix the file location. |
| 429 | `RESOURCE_EXHAUSTED` | Depending on the error message, the error could be caused by the following: 1. API quota over the limit. 2. Server overload due to shared server capacity. 3. You've reached the daily limit for requests using `logprobs`. | Gemini API exceeds request per minute limit. | 1. Check [Generative AI on Agent Platform quota limits](../../models/quotas.md). If needed, apply for a higher quota. 2. Retry after a few seconds. If the error persists after a prolonged period of time (hours), contact [Agent Platform support](../../machine-learning/support/getting-support.md). 3. Consider purchasing [Provisioned Throughput](../../models/deploy/error-code-429.md). |
| 499 | `CANCELLED` | Request is cancelled by the client. |  |  |
| 500 | `UNKNOWN / INTERNAL` | Server error due to overload or dependency failure. | Request is throttled, because the service is temporarily overloaded. | Retry after a few seconds. If the error persists after a prolonged period of time (hours), contact [Agent Platform support](../../machine-learning/support/getting-support.md). |
| 503 | `UNAVAILABLE` | Service is temporarily unavailable. | Server isn't responding to the incoming requests. | The unavailable status might be temporary. However, if the error persists, contact [Agent Platform support](../../machine-learning/support/getting-support.md). |
| 504 | `DEADLINE_EXCEEDED` | The request didn't finish within the deadline. If the client sets a deadline shorter than the server's default deadline, it might cause 504 errors. | Client sets a deadline of 10 seconds, which is too short for the requests to finish. | Remove the deadline setting to use the server default, or set a longer deadline. |

## Handle errors

Avoid spikes in traffic. Spikes are sudden and significant increases in the
number of requests within a very short period of time. Sometimes, spikes in
traffic might cause issues for quota enforcement and might increase the chance
of server overloading.

Be careful about retrying an event. We recommend retrying no more than two
times. The minimum delay is one second with subsequent requests backing up
exponentially. For more information, see
[Retry strategy](../../models/retry-strategy.md).

## What's next

- Generative AI on Gemini Enterprise Agent Platform has some limitations. To learn more, see
  [Model limitations](../../models/responsible-ai.md#limitations).
- Try a quickstart tutorial using
  [Vertex AI Studio](../../agent-studio/quickstart.md)
  or the [Agent Platform API](../../models/start.md).
- Explore pretrained models in [Model Garden](../../models/model-garden/explore-models.md).
- Learn about [quotas and limits](../../machine-learning/quotas.md).
- Learn about [pricing](../../generative-ai/pricing.md).
