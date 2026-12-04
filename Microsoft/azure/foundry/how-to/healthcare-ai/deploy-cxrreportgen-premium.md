# Deploy and use CxrReportGen Premium in Foundry - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/how-to/healthcare-ai/deploy-cxrreportgen-premium

Important

The healthcare AI models marked (preview) in this article are currently in *limited preview*. These models are intended and provided as-is for research and model development exploration. The healthcare AI models are not designed or intended to be deployed in clinical settings as-is. They are not intended for use in the diagnosis or treatment of any health or medical condition, and the individual models' performances for such purposes have not been established.

You bear sole responsibility and liability for any use of the healthcare AI models, including verification of outputs and incorporation into any product or service intended for a medical purpose or to inform clinical decision-making, compliance with applicable healthcare laws and regulations, and obtaining any necessary clearances or approvals.

In this article, you deploy CxrReportGen Premium (preview) and send a test request to generate draft chest X-ray findings for qualified human review.

CxrReportGen Premium is an AI model checkpoint for building systems that draft structured radiology reports from chest X-ray inputs. The model provides assistive draft output. For more details about this model, see Learn more about the model.

Note

Registration is required to use [CxrReportGen Premium](https://aka.ms/CXRRGV2Premium). Microsoft grants access according to its eligibility criteria. To request access, submit [this form](https://aka.ms/microsoft/cxrreportgen-premium).

## Prerequisites

- An Azure subscription with access to Microsoft Foundry. If you don't have one, [create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A Foundry project. If you don't have one, [create a project](../create-projects.md).
- Access to deploy CxrReportGen Premium in the model catalog for your project. To request access, submit the [CxrReportGen Premium access request form](https://aka.ms/microsoft/cxrreportgen-premium).
- Required role-based access control for model deployment and endpoint use. For details, see [Role-based access control in Foundry portal](../../concepts/rbac-foundry.md).
- A test chest X-ray study and allowed metadata for evaluation.
- A client for test calls, such as REST tooling or an SDK-capable app environment.

## Deploy CxrReportGen Premium in Foundry

Deploy the model from the Foundry model catalog so that you can invoke it from your application or test client.

1. Sign in to [Microsoft Foundry](https://ai.azure.com/?cid=learnDocs). Make sure the **New Foundry** toggle is on. These steps refer to **Foundry (new)**.![](https://learn.microsoft.com/en-us/azure/foundry/media/version-banner/new-foundry.png)
2. Select your subscription and Foundry resource.
3. Go to **Build** &gt; **Catalog** &gt; **Model Catalog**.
4. Search for **CxrReportGen Premium** and open the model card.
5. Select **Deploy**.
6. Review the available terms and deployment settings in your tenant.
7. Enter a deployment name and create the deployment.
8. Wait for deployment status to show **Succeeded**.
9. Copy the endpoint URL and deployment name. For authentication options, see [Authentication and authorization in Microsoft Foundry](../../concepts/authentication-authorization-foundry.md).

Note

If deployment fails, check [Known issues in Microsoft Foundry](../../reference/foundry-known-issues.md) for current limitations and workarounds. Common causes include missing role assignments, region mismatch, and offer access that isn't enabled for your tenant.

## Test the deployment

After deployment succeeds, you can validate the endpoint by sending a test request with a chest X-ray image to generate draft findings.

### Example usage

CxrReportGen Premium exposes a `POST /providers/microsoft/v1/inference` endpoint that accepts a JSON body. Replace `<deployment-name>` with the name you entered when you created the deployment.

# [REST](#tab/rest)
```http
POST https://<your-endpoint>/providers/microsoft/v1/inference
Authorization: Bearer <access-token>
Content-Type: application/json

{
  "model": "<deployment-name>",
  "current_image": "<base64-encoded-image>"
}
```

# [Python](#tab/python)
```python
import base64
from pathlib import Path
import requests

base = "https://<your-endpoint>"
url = f"{base.rstrip('/')}/providers/microsoft/v1/inference"
headers = {
    "Authorization": "Bearer <access-token>",
    "Content-Type": "application/json",
}

current_image_b64 = base64.b64encode(Path("current.png").read_bytes()).decode()

resp = requests.post(
    url,
    json={
        "model": "<deployment-name>",
        "current_image": current_image_b64,
    },
    headers=headers,
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["findings"])
```

---

To send a DICOM file, encode it in base64 and set `enable_experimental_dicom_support` to `true`:

# [REST](#tab/rest)
```http
POST https://<your-endpoint>/providers/microsoft/v1/inference
Authorization: Bearer <access-token>
Content-Type: application/json

{
  "model": "<deployment-name>",
  "current_image": "<base64-encoded-dicom-file>",
  "enable_experimental_dicom_support": true
}
```

# [Python](#tab/python)
```python
import base64
from pathlib import Path
import requests

base = "https://<your-endpoint>"
url = f"{base.rstrip('/')}/providers/microsoft/v1/inference"
headers = {
    "Authorization": "Bearer <access-token>",
    "Content-Type": "application/json",
}

current_image_b64 = base64.b64encode(Path("current.dcm").read_bytes()).decode()

resp = requests.post(
    url,
    json={
        "model": "<deployment-name>",
        "current_image": current_image_b64,
        "enable_experimental_dicom_support": True,
    },
    headers=headers,
    timeout=120,
)
resp.raise_for_status()
print(resp.json()["findings"])
```

---

For the DICOM details specific to CxrReportGen Premium, see DICOM input. For supported files, request fields, and errors, see [Healthcare AI model DICOM support](dicom-support.md).

## Reference for REST API

The following API reference shows the request payload, headers, response schema, and error codes for the CxrReportGen Premium inference endpoint. Use it to send authenticated requests, confirm your deployment is reachable, and as a reference to build applications using the API.

### Request headers

- `Authorization: Bearer <access-token>`
- `Content-Type: application/json`

### Request body

| Field | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `model` | string | Yes | — | Your deployment name. |
| `current_image` | base64 string | Yes | — | Frontal chest X-ray image (AP or PA view). |
| `prior_image` | base64 string | No | — | Prior frontal chest X-ray (AP or PA view). |
| `prior_report` | string | No | — | Prior radiology report text. |
| `indication` | string | No | — | Clinical indication. |
| `technique` | string | No | — | Imaging technique. |
| `comparison` | string | No | — | Comparison statement. |
| `max_tokens` | integer | No | `450` | Maximum tokens to generate. |
| `temperature` | float | No | `0.0` | Sampling temperature. `0.0` selects greedy decoding. |
| `text_normalize_unicode` | string | No | `both` | Apply Unicode NFKC normalization to the listed scope. Allowed values: `both`, `current`, `prior`, `none`. |
| `text_normalize_whitespace` | string | No | `both` | Collapse runs of whitespace to a single space in the listed scope. Allowed values: `both`, `current`, `prior`, `none`. |
| `text_normalize_strip` | string | No | `both` | Strip leading/trailing whitespace in the listed scope. Allowed values: `both`, `current`, `prior`, `none`. |

- **Supported image formats:** PNG and JPEG. DICOM is available as an experimental feature. For details, see DICOM input.
- **Prior context is paired.**`prior_image` and `prior_report` must both be present and non-empty. If only one is sent, both are ignored by the model. Send each image once; don't duplicate.
- **Pass bare values** for `indication`, `technique`, and `comparison`. Don't include the field name in the value. For example, send `"indication": "Cough"`, not `"indication": "Indication: Cough"`.
- **Omit fields you don't have.** Send `null` or leave the key out. Don't send an empty string (`""`), which adds a labeled-but-empty field to the prompt.
- **Text normalization scope.**`current` covers `indication`, `technique`, `comparison`; `prior` covers `prior_report`; `both` covers all; `none` disables normalization.

**Minimal image-only request**

```json
{
  "model": "<deployment-name>",
  "current_image": "<base64-encoded-image>"
}
```

**Full request with context and prior study**

```json
{
  "model": "<deployment-name>",
  "current_image": "<base64-encoded-current-image>",
  "indication": "Shortness of breath",
  "technique": "Single frontal view",
  "comparison": "Comparison is made to prior study dated 2024-01-01.",
  "prior_image": "<base64-encoded-prior-image>",
  "prior_report": "Lungs are clear. No pleural effusion.",
  "max_tokens": 512,
  "temperature": 0.0
}
```

### DICOM input

CxrReportGen Premium accepts DICOM files in `current_image` and `prior_image` as an experimental feature. Encode each DICOM file in base64 and set `enable_experimental_dicom_support` to `true`.

- **Modalities:**`CR`, `DX`, `RG`, and `DR`.
- **Default normalization:** The window center and width recorded in the file. If the file doesn't record them, the image's minimum and maximum pixel values.

For production workloads, preprocess each DICOM file into a single PNG or JPEG, including standard windowing, before encoding. For reference DICOM preprocessing utilities, see the [Healthcare AI Examples](https://aka.ms/HealthcareAIExamples) repository.

For supported files, normalization overrides, returned identifiers, and errors, see [Healthcare AI model DICOM support](dicom-support.md).

### Response body

| Field | Type | Description |
| --- | --- | --- |
| `findings` | string | Generated draft findings text. |
| `model` | string | Identifier of the served model on the deployment. This value is the internal served-model name and won't match the deployment name you sent in the request. |
| `usage` | object | Token counts: `prompt_tokens`, `completion_tokens`, `total_tokens`. |
| `dicom_metadata` | object | Returned only when `include_dicom_metadata` is `true` and the request contains a DICOM file. For details, see [Return DICOM identifiers](dicom-support.md#return-dicom-identifiers). |

```json
{
  "findings": "Findings: ... Impression: ...",
  "model": "...",
  "usage": {
    "prompt_tokens": 1024,
    "completion_tokens": 87,
    "total_tokens": 1111
  }
}
```

### Response codes

| Status | Condition |
| --- | --- |
| `200` | Request succeeded. |
| `400` | Missing or invalid request field or image. Confirm that `model` and `current_image` are present and that each image is a valid base64-encoded PNG or JPEG. To send a DICOM file, set `enable_experimental_dicom_support` to `true`. |
| `401` or `403` | Confirm that your credentials are for the same resource as the endpoint. |
| `404` | Confirm that the endpoint starts with `https://` and matches the endpoint shown for your deployment. |
| `422` | The service can't convert a DICOM file. The message starts with a reason code. For details, see [Errors and troubleshooting](dicom-support.md#errors-and-troubleshooting). |
| `503` | DICOM conversion is temporarily unavailable. Retry the request later. |
| `504` | DICOM conversion took too long. |

## Learn more about the model

CxrReportGen Premium integrates clinical context such as indication, technique, comparison study, and prior reports. It's purpose-built to fit into existing radiology workflows as a first-pass draft that a qualified clinician reviews, corrects, and finalizes. The model isn't a medical device and isn't intended to deliver autonomous reports or to inform clinical decision-making on its own.

[![Animated diagram that shows generations of findings from a chest x-ray.](https://learn.microsoft.com/en-us/azure/foundry/media/how-to/healthcare-ai/cxrreportgen-capabilities.gif)](https://learn.microsoft.com/en-us/azure/foundry/media/how-to/healthcare-ai/cxrreportgen-capabilities.gif#lightbox)

The Premium model is a closed-weight, [serverless](../../concepts/foundry-models-overview.md#serverless-deployments) offering with improved draft quality and expanded capabilities. For more information about differences between legacy and Premium models, see [Legacy and Premium healthcare models](https://aka.ms/HLSPremiumModels).

For license, transparency, and intended-use details, see the [CxrReportGen Premium model card](https://aka.ms/CXRRGV2Premium).

## Common use cases

Each of the following use cases assumes qualified human review as part of the workflow before any approval or action occurs.

- First-pass chest X-ray draft reports for a radiologist to edit and approve
- Structured findings extraction for downstream coding and reimbursement
- Triage and prioritization signals in high-volume reading rooms
- Resident and trainee feedback and quality review under attending supervision
- Embedding inside ISV radiology products that surface CxrReportGen drafts

## Known limitations

CxrReportGen Premium is an assistive model service, not a standalone clinical application. All outputs require human review before clinical use.

- **Accuracy:** Generated findings can contain errors or omissions.
- **Draft output:** The model generates draft findings, not final radiology reports.

## Data, privacy, and security considerations

CxrReportGen Premium might be used in workflows that involve sensitive healthcare data, including medical images and associated text. You are responsible for configuring and operating your applications to meet privacy, security, compliance, and data governance obligations.

Use of CxrReportGen Premium is subject to the preview license and might also be subject to other terms and conditions.