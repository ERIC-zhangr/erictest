# Deploy and use MedImageParse Premium in Foundry - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/how-to/healthcare-ai/deploy-medimageparse-premium

Important

The healthcare AI models marked (preview) in this article are currently in *limited preview*. These models are intended and provided as-is for research and model development exploration. The healthcare AI models are not designed or intended to be deployed in clinical settings as-is. They are not intended for use in the diagnosis or treatment of any health or medical condition, and the individual models' performances for such purposes have not been established.

You bear sole responsibility and liability for any use of the healthcare AI models, including verification of outputs and incorporation into any product or service intended for a medical purpose or to inform clinical decision-making, compliance with applicable healthcare laws and regulations, and obtaining any necessary clearances or approvals.

In this article, you deploy MedImageParse Premium (preview) and send a test request to segment objects in a 2D medical image from text prompts.

MedImageParse Premium is a healthcare AI model for 2D medical image segmentation using simple text prompts, available as a serverless deployment in Microsoft Foundry. For more details about the model, see Learn more about the model.

The model does semantic segmentation. For each text prompt, it returns a segmentation mask, which can include multiple instances of objects. Each prompt also returns an edge map, which scores whether each pixel is on the object's edge, and an existence score, which predicts whether the object is in the image at all. All three are raw logits. A value above 0 is a positive prediction.

Note

Registration is required to use [MedImageParse Premium](https://aka.ms/MIPPremium). Microsoft grants access according to its eligibility criteria. To request access, submit [this form](https://aka.ms/microsoft/medimageparse-premium).

## Prerequisites

- An Azure subscription with access to Foundry. If you don't have one, [create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A Foundry project. If you don't have one, [create a project](../create-projects.md).
- Access to deploy MedImageParse Premium in the model catalog for your project. To request access, submit the [MedImageParse Premium access request form](https://aka.ms/microsoft/medimageparse-premium).
- Required role-based access control for model deployment and endpoint use. For details, see [Role-based access control in Foundry portal](../../concepts/rbac-foundry.md).
- A test 2D medical image saved as an 8-bit PNG or JPEG. The following examples use a chest X-ray named `chest-xray.png`.
- A client for test calls, such as REST tooling or an SDK-capable app environment.
- To run the Python sample, Python 3.10 or later and the `requests`, `numpy`, and `pillow` packages.

## Deploy MedImageParse Premium in Foundry

Deploy the model from the Foundry model catalog so that you can invoke it from your application or test client.

1. Sign in to [Microsoft Foundry](https://ai.azure.com/?cid=learnDocs). Make sure the **New Foundry** toggle is on. These steps refer to **Foundry (new)**.![](https://learn.microsoft.com/en-us/azure/foundry/media/version-banner/new-foundry.png)
2. Select your subscription and Foundry resource.
3. Go to **Build** &gt; **Catalog** &gt; **Model Catalog**.
4. Search for **MedImageParse Premium** and open the model card.
5. Select **Deploy**.
6. Review the available terms and deployment settings in your tenant.
7. Enter a deployment name and create the deployment.
8. Wait for deployment status to show **Succeeded**.
9. Copy the endpoint URL and deployment name. For authentication options, see [Authentication and authorization in Microsoft Foundry](../../concepts/authentication-authorization-foundry.md).

Note

If deployment fails, check [Known issues in Microsoft Foundry](../../reference/foundry-known-issues.md) for current limitations and workarounds. Common causes include missing role assignments, region mismatch, and offer access that isn't enabled for your tenant.

## Test the deployment

After deployment succeeds, you can validate the endpoint by sending a test request with a 2D image and one or more text prompts.

### Example usage

MedImageParse Premium exposes a `POST /providers/microsoft/v1/inference` endpoint. The `/providers/microsoft` path segment is required. The `data` object contains the encoded image and the prompt string. To segment more than one object in the same image, join up to 10 prompts with `[SEP]`. Replace `<deployment-name>` with the name you entered when you created the deployment.

Note

To get a binary mask, reshape `mask_logits` from 1 x 128 x 128 to 128 x 128, resize it to your image size, apply the sigmoid function, and keep values above 0.5. If `existence_logit` is 0 or less, the model predicts that the object isn't in the image. The `to_mask` function in the Python sample does these steps.

# [REST](#tab/rest)
```http
POST https://<your-endpoint>/providers/microsoft/v1/inference
Authorization: Bearer <access-token>
Content-Type: application/json

{
  "model": "<deployment-name>",
  "data": {
    "image": "data:image/png;base64,<base64-encoded-image>",
    "prompt": "left lung[SEP]right lung"
  }
}
```

# [Python](#tab/python)
```python
import base64
from pathlib import Path

import numpy as np
import requests
from PIL import Image

def image_data_uri(path: str) -> str:
    image_path = Path(path)
    media_type = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
    }.get(image_path.suffix.lower())
    if media_type is None:
        raise ValueError("Use a PNG or JPEG image")
    encoded = base64.b64encode(image_path.read_bytes()).decode("ascii")
    return f"data:{media_type};base64,{encoded}"

def to_mask(result: dict, size: tuple[int, int]) -> np.ndarray:
    if result["existence_logit"] <= 0:
        return np.zeros(size[::-1], dtype=bool)
    logits = np.array(result["mask_logits"][0], dtype=np.float32)
    resized = Image.fromarray(logits).resize(size, Image.Resampling.BICUBIC)
    # Logits above 0 match sigmoid probabilities above 0.5.
    return np.array(resized) > 0

image_path = "chest-xray.png"
base = "https://<your-endpoint>"
url = f"{base.rstrip('/')}/providers/microsoft/v1/inference"
headers = {
    "Authorization": "Bearer <access-token>",
    "Content-Type": "application/json",
}

prompts = ["left lung", "right lung"]

resp = requests.post(
    url,
    json={
        "model": "<deployment-name>",
        "data": {
            "image": image_data_uri(image_path),
            "prompt": "[SEP]".join(prompts),
        },
    },
    headers=headers,
    timeout=120,
)
resp.raise_for_status()

size = Image.open(image_path).size
data = resp.json()["data"]
results = data.get("results", [data])
for prompt, result in zip(prompts, results, strict=True):
    mask = to_mask(result, size)
    print(prompt, result["existence_logit"], int(mask.sum()))
```

---

The sample reads each prompt's result from `data` or `data.results`, as described in Response body. For each prompt, it prints the existence logit and the number of pixels in the binary mask.

## Reference for REST API

The following API reference shows the request payload, headers, response schema, and error codes for the MedImageParse Premium inference endpoint. Use it to send authenticated requests, confirm your deployment is reachable, and as a reference to build applications using the API.

### Request headers

- `Authorization: Bearer <access-token>`
- `Content-Type: application/json`

### Request body

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | Yes | Your deployment name. |
| `data` | object | Yes | Image and prompt for the request. |
| `data.image` | string | Yes | One 8-bit PNG or JPEG image as a base64 data URI (`data:image/png;base64,...` or `data:image/jpeg;base64,...`) or as bare base64. |
| `data.prompt` | string | Yes | One nonempty text prompt, or up to 10 prompts joined with `[SEP]`. |

- **One image per request.** Each request contains one independent 2D image. To segment several images, send one request per image.
- **Multiple prompts.** Join up to 10 prompts with the literal, case-sensitive separator `[SEP]`. Results follow the prompt order.
- **No empty prompts.** The endpoint rejects an empty prompt and any empty or whitespace-only part in a `[SEP]`-joined prompt.
- **Short English prompts.** Describe the target object with a short English phrase, such as `left lung`.
- **Supported image formats.** Use an 8-bit PNG or JPEG. The endpoint rejects 16-bit images. PNG avoids lossy compression.
- **Color handling.** The endpoint copies a grayscale image into three channels, keeps RGB channels, and removes an alpha channel.
- **Image resizing.** The endpoint stretches each image to 512 x 512 pixels.
- **Size limits.** The image file can be up to 10 MiB and up to 10,000,000 pixels.
- **Image preparation.** The endpoint accepts 2D PNG or JPEG images. For preparing DICOM files and 3D volumes, see the input formats in the [MedImageParse Premium model card](https://aka.ms/MIPPremium).

**Minimal request with one prompt**

```json
{
  "model": "<deployment-name>",
  "data": {
    "image": "data:image/png;base64,<base64-encoded-image>",
    "prompt": "left lung"
  }
}
```

**Request with multiple prompts**

```json
{
  "model": "<deployment-name>",
  "data": {
    "image": "data:image/png;base64,<base64-encoded-image>",
    "prompt": "left lung[SEP]right lung"
  }
}
```

### Response body

The endpoint returns raw logits. For every prompt, each `mask_logits` and `edge_logits` array has shape 1 x 128 x 128, whatever the size of the input image.

| Field | Type | Description |
| --- | --- | --- |
| `request_id` | string | Request identifier assigned by the endpoint. |
| `created_at` | integer | Unix timestamp for the response. |
| `data` | object | Model output for the request. |
| `data.request_id` | string | Repeats the top-level `request_id`. |
| `data.schema` | string | Output schema identifier. The value is `MIP_ENGINE_OUTPUT_V1`. |
| `data.mask_logits` | float array | Single prompt only. Foreground-mask logits with shape `[1, 128, 128]`. |
| `data.edge_logits` | float array | Single prompt only. Edge logits with shape `[1, 128, 128]`. |
| `data.existence_logit` | float | Single prompt only. Object-existence logit for the prompt. |
| `data.results` | array | Multiple prompts only. One object per prompt, in prompt order, each with `mask_logits`, `edge_logits`, and `existence_logit`. Match each result to its prompt by position. |

**Response for one prompt**

```json
{
  "request_id": "<request-id>",
  "created_at": 1785941112,
  "data": {
    "request_id": "<request-id>",
    "schema": "MIP_ENGINE_OUTPUT_V1",
    "mask_logits": [[[-7.36, ..., -11.51]]],
    "edge_logits": [[[-7.78, ..., -19.36]]],
    "existence_logit": 7.06
  }
}
```

**Response for multiple prompts**

```json
{
  "request_id": "<request-id>",
  "created_at": 1785941112,
  "data": {
    "request_id": "<request-id>",
    "schema": "MIP_ENGINE_OUTPUT_V1",
    "results": [
      {
        "mask_logits": [[[-7.36, ..., -11.51]]],
        "edge_logits": [[[-7.78, ..., -19.36]]],
        "existence_logit": 7.06
      },
      {
        "mask_logits": [[[-9.12, ..., -12.78]]],
        "edge_logits": [[[-10.47, ..., -28.22]]],
        "existence_logit": 8.91
      }
    ]
  }
}
```

### Response codes

| Status | Condition |
| --- | --- |
| `200` | Request succeeded. |
| `400` | Invalid or missing field, invalid base64, empty prompt, more than 10 prompts, unknown field in `data`, unsupported image (not an 8-bit PNG or JPEG), or an image over the byte or pixel limit. |
| `401` | Invalid or missing credentials. Confirm that they're for the same resource as the endpoint. |
| `403` | Insufficient access to the resource or deployment. |
| `404` | Deployment not found because `model` doesn't name a deployment on the resource, or the route is wrong. Confirm that the URL ends with `/providers/microsoft/v1/inference`. |
| `429` | Rate limited. Retry with backoff, and honor the `Retry-After` header when it's present. |
| `500`, `502`, `503`, or `504` | The model or platform couldn't complete the request. Retry with backoff. |

Error responses use one of two JSON shapes, and a `400` response can use either one. Check whether the body has a top-level `error` object before you read the message.

**Model validation error**

```json
{
  "object": "error",
  "message": "image is not valid base64",
  "type": "BadRequestError",
  "param": null,
  "code": 400
}
```

**Platform error for authentication, missing `model`, deployment lookup, rate limit, or route failures**

```json
{
  "error": {
    "code": "DeploymentNotFound",
    "message": "<description>"
  }
}
```

## Learn more about the model

The premium model is a closed-weight, [serverless](../../concepts/foundry-models-overview.md#serverless-deployments) offering. For more information about differences between legacy and Premium models, see [Legacy and Premium healthcare models](https://aka.ms/HLSPremiumModels).

For license, transparency, and intended-use details, see the [MedImageParse Premium model card](https://aka.ms/MIPPremium).

## Common use cases

Each of the following use cases assumes qualified human review as part of the workflow before any approval or action occurs.

- Research image annotation and dataset curation
- Draft segmentation labels from text prompts, for experts to correct
- Controlled comparison of segmentation behavior across imaging datasets
- Development and evaluation of assistive medical-image workflows

Tip

For runnable notebooks and code examples, see the [Healthcare AI Examples](https://aka.ms/HealthcareAIExamples) repository on GitHub.

## Known limitations

MedImageParse Premium is an assistive model service, not a standalone clinical application. All outputs require human review before clinical use.

- **Accuracy:** Masks can be incorrect, incomplete, or unrelated to the requested object.
- **Variability:** Performance can vary by modality, anatomy, device, site, population, image quality, and prompt wording.
- **Scope:** The model segments 2D images.

## Data, privacy, and security considerations

MedImageParse Premium might be used in workflows that involve sensitive healthcare data, including medical images and associated text prompts. You're responsible for configuring and operating your applications to meet privacy, security, compliance, retention, auditing, and access-control obligations.

Use of MedImageParse Premium is subject to the preview license and might also be subject to other terms and conditions.