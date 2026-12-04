---
title: "图片调优"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/image_tune?hl=zh-cn
---

本页面提供了使用监督学习对 Gemini 模型进行图片数据微调的先决条件和详细说明。

> **注意**：本页面介绍了如何针对**图片理解和分析**（使用图片数据作为输入）微调 Gemini 模型。
> 不支持对图片生成模型进行微调。如需引导生成的图片采用特定的视觉风格或主题，请参阅[使用 Gemini 生成图片](../capabilities/image-generation.md)或[使用 Gemini 修改图片](../capabilities/gemini-edit-images.md)。

## 使用场景

借助微调，您可以调整基础 Gemini 模型，使其适合专门任务。以下是一些图片用例：

- **商品清单增强功能**：从图片中提取关键属性（例如品牌、颜色、尺寸），以自动构建和丰富您的商品清单。
- **图片审核**：微调模型以检测图片中的不当或有害内容并对其进行标记，确保更安全的上网体验。
- **视觉检测**：训练模型以识别图片中的特定对象或缺陷，自动执行质量控制或检查流程。
- **图片分类**：提高特定领域（例如医学成像或卫星图像分析）的图片分类准确率。
- **基于图片的推荐**：分析图片以提供个性化推荐，例如建议类似产品或互补商品。
- **表格内容提取**：从图片中的表格中提取数据，并将其转换为结构化格式，例如电子表格或数据库。

## 限制

- 每个样本的图片数量上限：30
- 图片文件大小上限：20MB

如需详细了解图片示例要求，请参阅[图片理解](../capabilities/image-understanding.md#image-requirements)页面。

## 数据集格式

数据集的 `fileUri` 可以是 Cloud Storage 存储桶中文件的 URI，也可以是可公开访问的 HTTP 或 HTTPS 网址。

[`GenerationConfig` 对象的 `mediaResolution` 字段](../../reference/rest/v1/projects.locations.tuningJobs.md#MediaResolution)用于控制为调优而发送的媒体文件的质量与用于表示媒体的 token 数量之间的权衡。分辨率越高，模型感知到的细节就越多，这有助于更细致地调优模型行为，但也会使用更多 token。这不会影响发送给模型的图片尺寸。如果未指定，则默认分辨率为 `MEDIA_RESOLUTION_HIGH`。

### `mediaResolution`（适用于 Gemini 3 及更早版本）

以下是 Gemini 3 及更早版本中用于微调图片数据的受支持 `mediaResolution` 值：

- `MEDIA_RESOLUTION_LOW`：64 个 token
- `MEDIA_RESOLUTION_MEDIUM`：256 个 token
- `MEDIA_RESOLUTION_HIGH`：256 个 token +（256 个 token * 平移和扫描图片的数量）

如需查看通用格式示例，请参阅[适用于 Gemini 的数据集示例](../tuning/supervised-tuning/prepare-data.md#dataset-example)。

以下是图片数据集示例：

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "fileData": {
            "mimeType": "image/jpeg",
            "fileUri": "gs://cloud-samples-data/ai-platform/generative_ai/gemini-2_0/image/longcap100/100.jpeg"
            }
        },
        {
          "text": "Describe this image in detail that captures the essence of it."
        }
      ]
    },
    {
      "role": "model",
      "parts": [
        {
          "text": "A man stands on a road, wearing a blue denim jacket, tan pants, and white sneakers. He has his hands in his pockets and is wearing a white t-shirt under his jacket. The man's pants are cuffed, and his shoes are white. The road is dark grey, and the leaves are green. The man is standing in the shade, and the light is shining on the ground."
        }
      ]
    }
  ],
  "generationConfig": {
    "mediaResolution": "MEDIA_RESOLUTION_LOW"
  }
}
```

### `mediaResolution`（适用于 Gemini 3 及更高版本）

对于 Gemini 3 及更高版本的模型，您还可以[为每个媒体 `Part` 设置媒体分辨率](../start/get-started-with-gemini-3.md#media-resolution-by-part)。
这样，您就可以在数据集中混合使用不同的分辨率（例如，为一个项设置 `MEDIA_RESOLUTION_HIGH`，为另一个项设置 `MEDIA_RESOLUTION_LOW`）。如需详细了解部分级分辨率及其对应的 token 数量，请参阅[媒体分辨率](../start/get-started-with-gemini-3.md#media-resolution)。

`Part`级媒体分辨率设置优先于全局设置。

以下是一个示例数据集，其中在 `Part` 级别和全局级别都设置了媒体分辨率：

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "fileData": {
            "mimeType": "image/jpeg",
            "fileUri": "gs://image.jpeg"
          }
        },
        {
          "fileData": {
            "mimeType": "image/jpeg",
            "fileUri": "gs://ultra_high_res_image.jpeg"
          },
          "mediaResolution": {
            "level": "MEDIA_RESOLUTION_HIGH"
          }
        },
        {
          "text": "Describe these images in detail."
        }
      ]
    },
    {
      "role": "model",
      "parts": [
        {
          "text": "Image 1 is low resolution while image 2 is sharp and clear"
        }
      ]
    }
  ],
  "generationConfig": {
    "mediaResolution": "MEDIA_RESOLUTION_LOW"
  }
}
```

### 示例数据集

您可以使用以下示例数据集来了解如何对 Gemini 模型进行调优。如需使用这些数据集，请在创建文本模型监督式微调作业时，在适用的参数中指定相应的 URI。

如需使用示例调优数据集，请按如下方式指定其位置：

```json
"training_dataset_uri": "gs://cloud-samples-data/ai-platform/generative_ai/gemini-2_0/image/sft_train_data.jsonl",
```

如需使用示例验证数据集，请按如下方式指定其位置：

```json
"validation_dataset_uri": "gs://cloud-samples-data/ai-platform/generative_ai/gemini-2_0/image/sft_validation_data.jsonl",
```

## 后续步骤

- 如需详细了解 Gemini 的图片理解功能，请参阅我们的[图片理解](../capabilities/image-understanding.md)文档。
- 如需了解如何生成和编辑图片，请参阅[使用 Gemini 生成图片](../capabilities/image-generation.md)和[使用 Gemini 编辑图片](../capabilities/gemini-edit-images.md)。
- 如需开始调优，请参阅[使用监督式微调来调优 Gemini 模型](../tuning/supervised-tuning/use.md)
