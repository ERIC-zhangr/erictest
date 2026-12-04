# Create an image variation | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/images-create-image-variation

Images

# Create an image variation

 `POST`  `/openai/v1/images/variations` Deprecated

Creates an image variation from the supplied request.

## Request Body

The multipart request body.

`Content-Type: multipart/form-data`

- `image` `OpenAI.CreateImageVariationRequest` requiredDeprecated

  The image to use as the basis for the variation(s). Must be a valid PNG file, less than 4MB, and square.

- `model` `string | enum | null` Deprecated

  The legacy model used by the retired image variations endpoint. This endpoint no longer accepts requests.

   Any of the following: 

  - `string` Deprecated

  - `enum` Deprecated

    `dall-e-2`

- `n` `integer | null` Deprecated

  The number of images to generate. Must be between 1 and 10.

- `response_format` `enum` Deprecated

  The format in which the generated images are returned. Must be one of `url` or `b64_json`. URLs are only valid for 60 minutes after the image has been generated.

  `url` `b64_json`

- `size` `enum` Deprecated

  The size of the generated images. Must be one of `256x256`, `512x512`, or `1024x1024`.

  `256x256` `512x512` `1024x1024`

- `user` `string` Deprecated

  A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](https://developers.openai.com/api/docs/guides/safety-best-practices#implement-safety-identifiers).

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `safety_identifier` `string | null` Deprecated

  The effective safety identifier used for safety monitoring and abuse detection. This is the non-empty `safety_identifier` from the request, or the deprecated `user` value when `safety_identifier` is omitted, null, or empty.

- `created` `integer` requiredDeprecated

  The Unix timestamp (in seconds) of when the image was created.

- `data` `OpenAI.Image[]` Deprecated

  The list of generated images.

- `background` `enum` Deprecated

  The background parameter used for the image generation. Either `transparent` or `opaque`.

  `transparent` `opaque`

- `output_format` `enum` Deprecated

  `png` `webp` `jpeg` `gif` `svg`

- `size` `string | enum` Deprecated

  The image dimensions as a `WIDTHxHEIGHT` string, for example `1536x864`.

   Any of the following: 

  - `string` Deprecated

  - `enum` Deprecated

    `1024x1024` `1024x1536` `1536x1024`

- `quality` `enum` Deprecated

  The quality of the image generated. One of `low`, `medium`, `high`, `xhigh`, or `max`.

  `low` `medium` `high` `xhigh` `max`

- `usage` `OpenAI.ImageGenUsage` Deprecated

  Token usage information for image generation with GPT Image models.

  - `input_tokens` `integer` requiredDeprecated

  - `total_tokens` `integer` requiredDeprecated

  - `output_tokens` `integer` requiredDeprecated

  - `output_tokens_details` `OpenAI.ImageGenOutputTokensDetails` Deprecated

    The output token details for the image generation.

    - `image_tokens` `integer` requiredDeprecated

    - `text_tokens` `integer` requiredDeprecated

  - `input_tokens_details` `OpenAI.ImageGenInputUsageDetails` requiredDeprecated

    The input tokens detailed information for the image generation.

    - `text_tokens` `integer` requiredDeprecated

    - `image_tokens` `integer` requiredDeprecated

- `svg_usage` `OpenAI.SvgUsage` Deprecated

  - `model` `string` requiredDeprecated

  - `input_tokens` `integer` requiredDeprecated

  - `output_tokens` `integer` requiredDeprecated

  - `total_tokens` `integer` requiredDeprecated

  - `reasoning_tokens` `integer` requiredDeprecated

Client error

### Body

`Content-Type: application/json`

- `error` `OpenAI.Error` requiredDeprecated

  - `code` `string | null` requiredDeprecated

  - `message` `string` requiredDeprecated

  - `param` `string | null` Deprecated

  - `type` `string` Deprecated

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource` Deprecated

    - `review_target` `string | null` Deprecated

    - `error_type` `string | enum` Deprecated

      Any of the following: 

      - `string` Deprecated

      - `enum` Deprecated

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string` Deprecated

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer` Deprecated

      - `message` `string` requiredDeprecated

        The public continuation instruction.

  - `details` `OpenAI.Error[]` Deprecated

    Additional errors that contributed to this failure.

  - `additionalInfo` `object` Deprecated

    Additional structured information about the failure.

  - `debugInfo` `object` Deprecated

    Diagnostic information supplied by the service for troubleshooting.

Server error

### Body

`Content-Type: application/json`

- `error` `OpenAI.Error` requiredDeprecated

  - `code` `string | null` requiredDeprecated

  - `message` `string` requiredDeprecated

  - `param` `string | null` Deprecated

  - `type` `string` Deprecated

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource` Deprecated

    - `review_target` `string | null` Deprecated

    - `error_type` `string | enum` Deprecated

      Any of the following: 

      - `string` Deprecated

      - `enum` Deprecated

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string` Deprecated

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer` Deprecated

      - `message` `string` requiredDeprecated

        The public continuation instruction.

  - `details` `OpenAI.Error[]` Deprecated

    Additional errors that contributed to this failure.

  - `additionalInfo` `object` Deprecated

    Additional structured information about the failure.

  - `debugInfo` `object` Deprecated

    Diagnostic information supplied by the service for troubleshooting.

## Request

```curl
curl https://api.openai.com/v1/images/variations \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -F image="@otter.png" \
  -F n=2 \
  -F size="1024x1024"
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
images_response = client.images.create_variation(
    image=b"Example data",
)
print(images_response.created)
```

```javascript
import fs from "fs";
import OpenAI from "openai";

const openai = new OpenAI();

async function main() {
  const image = await openai.images.createVariation({
    image: fs.createReadStream("otter.png"),
  });

  console.log(image.data);
}
main();
```

```csharp
using System;

using OpenAI.Images;

ImageClient client = new(
    model: "dall-e-2",
    apiKey: Environment.GetEnvironmentVariable("OPENAI_API_KEY")
);

GeneratedImage image = client.GenerateImageVariation(imageFilePath: "otter.png");

Console.WriteLine(image.ImageUri);
```

```nodejs
import fs from 'fs';
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const imagesResponse = await client.images.createVariation({
  image: fs.createReadStream('otter.png'),
});

console.log(imagesResponse.created);
```

```go
package main

import (
    "bytes"
    "context"
    "fmt"
    "io"

    "github.com/openai/openai-go"
    "github.com/openai/openai-go/option"
)

func main() {
    client := openai.NewClient(
        option.WithAPIKey("My API Key"),
    )
    imagesResponse, err := client.Images.NewVariation(context.TODO(), openai.ImageNewVariationParams{
        Image: io.Reader(bytes.NewBuffer([]byte("Example data"))),
    })
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", imagesResponse.Created)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.images.ImageCreateVariationParams;
import com.openai.models.images.ImagesResponse;
import java.io.ByteArrayInputStream;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        ImageCreateVariationParams params = ImageCreateVariationParams.builder()
            .image(new ByteArrayInputStream("Example data".getBytes()))
            .build();
        ImagesResponse imagesResponse = client.images().createVariation(params);
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

images_response = openai.images.create_variation(image: StringIO.new("Example data"))

puts(images_response)
```

## Response

```json
{
  "created": 1589478378,
  "data": [
    {
      "url": "https://..."
    },
    {
      "url": "https://..."
    }
  ]
}
```