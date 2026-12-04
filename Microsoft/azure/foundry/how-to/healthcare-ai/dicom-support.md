# Healthcare AI model DICOM support (experimental) - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/how-to/healthcare-ai/dicom-support

Important

The healthcare AI models marked (preview) in this article are currently in *limited preview*. These models are intended and provided as-is for research and model development exploration. The healthcare AI models are not designed or intended to be deployed in clinical settings as-is. They are not intended for use in the diagnosis or treatment of any health or medical condition, and the individual models' performances for such purposes have not been established.

You bear sole responsibility and liability for any use of the healthcare AI models, including verification of outputs and incorporation into any product or service intended for a medical purpose or to inform clinical decision-making, compliance with applicable healthcare laws and regulations, and obtaining any necessary clearances or approvals.

Some healthcare AI models in Microsoft Foundry accept DICOM files as input. This article describes which models support DICOM input, which files they accept, and the request fields that control the conversion.

DICOM input is an experimental preview feature. Supported files, fields, and behavior might change in future versions. You must explicitly opt in for each request.

## Supported models

The following models accept DICOM input. Each model's article lists the request fields that accept DICOM files and any model-specific limits.

- [CxrReportGen Premium (preview)](deploy-cxrreportgen-premium.md#dicom-input)

## How DICOM input works

Send each DICOM file as a base64-encoded string in an image field. When a request opts in, the service detects DICOM files from their content and converts each one to an 8-bit PNG before the model runs.

A request can mix DICOM files with PNG and JPEG images. The service passes PNG and JPEG images to the model unchanged.

## Supported DICOM files

DICOM input supports files with the following properties. Each model can restrict them further, for example by modality.

| Property | Supported values |
| --- | --- |
| Frames | One frame |
| Pixel data | Grayscale, one sample per pixel |
| Bit depth | Up to 16 bits allocated |
| File size | Up to 128 MiB for each DICOM file |

### Supported transfer syntaxes

| Encoding | Transfer syntax UIDs |
| --- | --- |
| Uncompressed | `1.2.840.10008.1.2`, `1.2.840.10008.1.2.1`, `1.2.840.10008.1.2.1.99`, `1.2.840.10008.1.2.2` |
| JPEG | `1.2.840.10008.1.2.4.50`, `1.2.840.10008.1.2.4.51`, `1.2.840.10008.1.2.4.70` |
| JPEG-LS | `1.2.840.10008.1.2.4.80`, `1.2.840.10008.1.2.4.81` |
| JPEG 2000 | `1.2.840.10008.1.2.4.90`, `1.2.840.10008.1.2.4.91` |
| RLE | `1.2.840.10008.1.2.5` |

Other transfer syntaxes might return unexpected results.

### Unsupported transfer syntaxes

Requests with these transfer syntaxes return `422` with `DICOM_UNSUPPORTED_TRANSFER_SYNTAX`:

| Encoding | Transfer syntax UIDs |
| --- | --- |
| MPEG-2 | `1.2.840.10008.1.2.4.100`, `1.2.840.10008.1.2.4.101` |
| MPEG-4 AVC/H.264 | `1.2.840.10008.1.2.4.102`, `1.2.840.10008.1.2.4.103` |

## DICOM request fields

Add these optional fields to the request body of a supported model. The service removes them before the model runs.

| Field | Type | Description |
| --- | --- | --- |
| `enable_experimental_dicom_support` | boolean | Set to `true` to convert DICOM files in the request. The default is `false`. |
| `dicom_window` | array of two numbers | Normalize with the window `[center, width]`, in stored pixel values. |
| `dicom_percentiles` | array of two numbers | Normalize by clipping to the `[low, high]` percentiles, as fractions from 0 to 1, for example `[0.05, 0.95]`. `low` must be less than `high`. |
| `dicom_min_max` | array of two numbers | Normalize by clipping to the pixel values `[min, max]`. `min` must be less than `max`. |
| `include_dicom_metadata` | boolean | Set to `true` to return identifiers from each converted DICOM file. The default is `false`. |

## Image normalization

Normalization maps the pixel values of each DICOM file to the 8-bit range of the PNG image that the model receives. Each model sets a default normalization, which its article lists.

To override the default, set one of `dicom_window`, `dicom_percentiles`, or `dicom_min_max`. A request can set only one override, and the override applies to every DICOM file in the request.

For files with a photometric interpretation of `MONOCHROME1`, the service inverts the image after normalization. The result has the same polarity as a `MONOCHROME2` image.

## Return DICOM identifiers

Set `include_dicom_metadata` to `true` to return selected identifiers from each converted DICOM file. Use these identifiers to match the response to the source study.

The response includes a `dicom_metadata` object alongside the model's other response fields. Its keys are the image field names. Each entry includes the following values when the file has them: `modality`, `study_instance_uid`, `series_instance_uid`, and `accession_number`.

For example, for a CxrReportGen Premium request:

```json
{
  "dicom_metadata": {
    "current_image": {
      "modality": "DX",
      "study_instance_uid": "1.2.3",
      "series_instance_uid": "1.2.3.4",
      "accession_number": "A123"
    }
  }
}
```

## Errors and troubleshooting

When the service can't convert a DICOM file, it returns `422`. The message starts with a reason code, then the image field when it's known, and then a description. For example, CxrReportGen Premium returns:

```json
{
  "object": "error",
  "message": "DICOM_UNSUPPORTED_MODALITY: current_image: The DICOM modality is not a projection radiograph. Submit a CR or DX chest X-ray.",
  "type": "UnprocessableEntityError",
  "param": null,
  "code": 422
}
```

| Reason code | Cause |
| --- | --- |
| `DICOM_UNSUPPORTED_MODALITY` | The model doesn't support the file's modality. |
| `DICOM_MULTI_FRAME` | The file has more than one frame. |
| `DICOM_COLOR_IMAGE` | The file has more than one sample per pixel. |
| `DICOM_UNSUPPORTED_BIT_DEPTH` | The file has more than 16 bits allocated. |
| `DICOM_UNSUPPORTED_TRANSFER_SYNTAX` | The file uses a video transfer syntax. |
| `DICOM_INPUT_TOO_LARGE` | The file is larger than 128 MiB. |
| `DICOM_WORKING_SET_TOO_LARGE` | The image dimensions are too large to decode. |
| `DICOM_TRUNCATED_PIXEL_DATA` | The pixel data is shorter than the header declares. |
| `DICOM_MALFORMED_METADATA` | The service can't read the DICOM header. |
| `DICOM_PIXEL_DECODE_FAILED` | The service can't decode the pixel data. |
| `DICOM_NOT_2D` | The file doesn't contain a single 2D image. |
| `DICOM_INVALID_NORMALIZATION` | A normalization override is malformed, or the request sets more than one. |

Other responses for DICOM input:

| Status | Cause |
| --- | --- |
| `400` | The request contains a DICOM file but doesn't set `enable_experimental_dicom_support` to `true`. The message is `Failed to process image(s)`. |
| `503` | The conversion is temporarily unavailable. Retry the request later. |
| `504` | The conversion took too long and the service stopped it. |

Tip

Some DICOM formats aren't supported. For production workloads, preprocess DICOM files into PNG or JPEG images before sending them. Preprocessing tailors normalization to the specific workload, keeps image handling consistent, and can reduce request size. For reference preprocessing utilities, see the [Healthcare AI Examples](https://aka.ms/HealthcareAIExamples) repository.

## Data, privacy, and security

The service receives the whole DICOM file, including the header, which can contain patient identifiers. To send only image data, preprocess DICOM files into PNG or JPEG images before sending them.

The `include_dicom_metadata` field returns study identifiers and the accession number in the response. Set it only when your workflow needs them.

For how Foundry processes and stores data, see [Data, privacy, and security for Foundry Models sold by Azure](../../responsible-ai/openai/data-privacy.md).