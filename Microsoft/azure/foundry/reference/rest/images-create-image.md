# Create an image | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/images-create-image

microsoft-foundry.rest.security.o-auth2-auth 

Images

# Create an image

POST/openai/v1/images/generations

Creates an image from the supplied request.

## Request Body

The request body.

Content-Type: application/json

frame\_countinteger | null

Number of frames for GIF output. Accepts integers from 2 through 16. Defaults to 9 when omitted. Only supported with output\_format=gif. The requested size must satisfy the selected model's GIF size limits. GIF output does not support streaming, partial images, masks, or custom output compression. Requires access to the GIF preview for the selected model.

frame\_duration\_msinteger | null

Requested delay per GIF frame, in milliseconds. Defaults to 200 when omitted. GIF output rounds to the nearest 10 ms and caps the encoded delay at 655,350 ms per frame. Only supported with output\_format=gif.

complexityenum

Computation spent planning the image, independently of rendering quality. Uses the image model's configured default when omitted. For SVG output, controls the reference image, independently of the SVG author's reasoning.

lowmediumhigh

svgOpenAI.svg | null

Selects the model and reasoning effort used to author SVG output. Requires output\_format=svg and access to SVG model selection. When model selection is enabled, supply svg.model. When model selection is disabled, omit this object. The top-level model selects the image model that creates the reference image. SVG generation requires n=1 and does not support streaming, partial images, prompt\_rewriter, or output\_compression.

modelstringrequired

reasoningOpenAI.Reasoning | null

Configuration options for [reasoning models](https://developers.openai.com/api/docs/guides/reasoning).

modestring | enum

 Any of the following: 

string

enum

standardpro

effortstring | enum | null

Constrains effort on reasoning for reasoning models. Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max`. Reducing reasoning effort can result in faster responses and fewer tokens used on reasoning in a response. Not all reasoning models support every value. See the [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) for model-specific support.

 Any of the following: 

string

enum

noneminimallowmediumhighxhighmax

summaryenum

autoconcisedetailed

contextenum

autocurrent\_turnall\_turns

generate\_summaryenum

autoconcisedetailed

promptstringrequired

A text description of the desired image(s). The maximum length is 32000 characters.

modelstring | enumrequired

The GPT image model to use for image generation. Specify a model explicitly. Supported models include `gpt-image-1-mini`, `gpt-image-1.5`, `gpt-image-2`, `gpt-image-2-2026-04-21`, `gpt-image-2.5-sunburst`, `gpt-image-2.5-sunburst-2026-09-08`, `gpt-image-2.5-flare`, `gpt-image-2.5-flare-2026-09-08`, `gpt-image-2.6-sunburst`, `gpt-image-2.6-flare`, and `chatgpt-image-latest`. `gpt-image-1` was shut down on October 23, 2026. Use `gpt-image-2.5-sunburst` or `gpt-image-2.5-flare` instead.

 Any of the following: 

string

enum

gpt-image-1.5gpt-image-2gpt-image-2-2026-04-21gpt-image-2.5-sunburstgpt-image-2.5-sunburst-2026-09-08gpt-image-2.5-flaregpt-image-2.5-flare-2026-09-08gpt-image-2.6-sunburstgpt-image-2.6-flaregpt-image-1gpt-image-1-minichatgpt-image-latestdall-e-2dall-e-3

ninteger | null

The number of images to generate. Must be between 1 and 10.

qualityenum

The quality of the image that will be generated. - `auto` (default value) will automatically select the best quality for the given model. - `high`, `medium` and `low` are supported for the GPT image models. - `gpt-image-2.5-sunburst` and `gpt-image-2.5-flare`, including their `2026-09-08` snapshots, also support `xhigh` and `max`.

lowmediumhighxhighmaxautostandardhd

response\_formatenum

Legacy response format parameter for retired image models. Unsupported for GPT image models, which always return base64-encoded images.

urlb64\_json

output\_formatenum

The format in which the generated images are returned. This parameter is only supported for the GPT image models.

pngwebpjpeggifsvg

output\_compressioninteger | null

The compression level (0-100%) for the generated images. This parameter is only supported for the GPT image models with the `webp` or `jpeg` output formats, and defaults to 100.

streamboolean | null

Generate the image in streaming mode. Defaults to `false`. See the [Image generation guide](https://developers.openai.com/api/docs/guides/image-generation) for more information. This parameter is only supported for the GPT image models.

partial\_imagesinteger | null

The number of partial images to generate. This parameter is used for streaming responses that return partial images. Value must be between 0 and 3. When set to 0, the response will be a single image sent in one streaming event. Note that the final image may be sent before the full number of partial images are generated if the full image is generated more quickly.

sizestring | enum | null

The size of the generated images. For `gpt-image-2`, `gpt-image-2-2026-04-21`, `gpt-image-2.5-sunburst`, `gpt-image-2.5-sunburst-2026-09-08`, `gpt-image-2.5-flare`, and `gpt-image-2.5-flare-2026-09-08`, arbitrary resolutions are supported as `WIDTHxHEIGHT` strings, for example `1536x864`. Width and height must both be divisible by 16 and the requested aspect ratio must be between 1:3 and 3:1. Resolutions above `2560x1440` are experimental, and the maximum supported resolution is `3840x2160`. The requested size must also satisfy the model's current pixel and edge limits. The standard sizes `1024x1024`, `1536x1024`, and `1024x1536` are supported by the GPT image models; `auto` is supported for models that allow automatic sizing.

 Any of the following: 

string

enum

auto1024x10241536x10241024x1536256x256512x5121792x10241024x1792

moderationenum

Control the content-moderation level for images generated by the GPT image models. Must be either `low` for less restrictive filtering or `auto` (default value).

lowauto

backgroundenum

Set the background of the generated image(s). This parameter is only supported for the GPT image models. Must be one of `transparent`, `opaque`, or `auto` (default value). When `auto` is used, the model will automatically determine the best background for the image. `gpt-image-2.5-sunburst` and `gpt-image-2.5-flare`, including their `2026-09-08` snapshots, support `opaque` and `transparent` backgrounds. Transparent backgrounds are available for supported GPT Image models. For `gpt-image-2` and `gpt-image-2-2026-04-21`, this support is in preview. When using `transparent`, set the output format to `png` or `webp`.

transparentopaqueauto

styleenum

Legacy style parameter for retired image models. Unsupported for GPT image models; describe the desired style in the prompt instead.

vividnatural

safety\_identifierstring | null

A stable identifier for an end user in your organization, used for safety monitoring and abuse detection. Hash a username or email address to avoid sending identifying information. A non-empty value takes precedence over the deprecated `user` parameter. If omitted, null, or empty, the API uses `user` when available. [Learn more](https://developers.openai.com/api/docs/guides/safety-best-practices#implement-safety-identifiers).

userstring

Deprecated: use `safety_identifier` instead. This parameter remains accepted for backward compatibility and is used when `safety_identifier` is omitted, null, or empty. [Learn more](https://developers.openai.com/api/docs/guides/safety-best-practices#implement-safety-identifiers).

## Responses

The request has succeeded.

### Body

Content-Type: application/json

safety\_identifierstring | null

The effective safety identifier used for safety monitoring and abuse detection. This is the non-empty `safety_identifier` from the request, or the deprecated `user` value when `safety_identifier` is omitted, null, or empty.

createdintegerrequired

The Unix timestamp (in seconds) of when the image was created.

dataOpenAI.Image[]

The list of generated images.

backgroundenum

The background parameter used for the image generation. Either `transparent` or `opaque`.

transparentopaque

output\_formatenum

pngwebpjpeggifsvg

sizestring | enum

The image dimensions as a `WIDTHxHEIGHT` string, for example `1536x864`.

 Any of the following: 

string

enum

1024x10241024x15361536x1024

qualityenum

The quality of the image generated. One of `low`, `medium`, `high`, `xhigh`, or `max`.

lowmediumhighxhighmax

usageOpenAI.ImageGenUsage

Token usage information for image generation with GPT Image models.

input\_tokensintegerrequired

total\_tokensintegerrequired

output\_tokensintegerrequired

output\_tokens\_detailsOpenAI.ImageGenOutputTokensDetails

The output token details for the image generation.

image\_tokensintegerrequired

text\_tokensintegerrequired

input\_tokens\_detailsOpenAI.ImageGenInputUsageDetailsrequired

The input tokens detailed information for the image generation.

text\_tokensintegerrequired

image\_tokensintegerrequired

svg\_usageOpenAI.SvgUsage

modelstringrequired

input\_tokensintegerrequired

output\_tokensintegerrequired

total\_tokensintegerrequired

reasoning\_tokensintegerrequired

Client error

### Body

Content-Type: application/json

errorOpenAI.Errorrequired

codestring | nullrequired

messagestringrequired

paramstring | null

typestring

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

detailsOpenAI.Error[]

Additional errors that contributed to this failure.

additionalInfoobject

Additional structured information about the failure.

debugInfoobject

Diagnostic information supplied by the service for troubleshooting.

Server error

### Body

Content-Type: application/json

errorOpenAI.Errorrequired

codestring | nullrequired

messagestringrequired

paramstring | null

typestring

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

detailsOpenAI.Error[]

Additional errors that contributed to this failure.

additionalInfoobject

Additional structured information about the failure.

debugInfoobject

Diagnostic information supplied by the service for troubleshooting.

## Request

```curl
curl https://api.openai.com/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
    "model": "gpt-image-1.5",
    "prompt": "A cute baby sea otter",
    "n": 1,
    "size": "1024x1024"
  }'
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
for image in client.images.generate(
    prompt="A cute baby sea otter",
):
  print(image)
```

```javascript
import OpenAI from "openai";
import { writeFile } from "fs/promises";

const client = new OpenAI();

const img = await client.images.generate({
  model: "gpt-image-1.5",
  prompt: "A cute baby sea otter",
  n: 1,
  size: "1024x1024"
});

const imageBuffer = Buffer.from(img.data[0].b64_json, "base64");
await writeFile("output.png", imageBuffer);
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const imagesResponse = await client.images.generate({ prompt: 'A cute baby sea otter' });

console.log(imagesResponse);
```

```go
package main

import (
    "context"
    "fmt"

    "github.com/openai/openai-go"
    "github.com/openai/openai-go/option"
)

func main() {
    client := openai.NewClient(
        option.WithAPIKey("My API Key"),
    )
    imagesResponse, err := client.Images.Generate(context.TODO(), openai.ImageGenerateParams{
        Prompt: "A cute baby sea otter",
    })
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", imagesResponse)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.images.ImageGenerateParams;
import com.openai.models.images.ImagesResponse;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        ImageGenerateParams params = ImageGenerateParams.builder()
            .prompt("A cute baby sea otter")
            .build();
        ImagesResponse imagesResponse = client.images().generate(params);
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

images_response = openai.images.generate(prompt: "A cute baby sea otter")

puts(images_response)
```

## Response

```json
{
  "created": 1713833628,
  "data": [
    {
      "b64_json": "..."
    }
  ],
  "usage": {
    "total_tokens": 100,
    "input_tokens": 50,
    "output_tokens": 50,
    "input_tokens_details": {
      "text_tokens": 10,
      "image_tokens": 40
    }
  }
}
```

## Request

```curl
curl https://api.openai.com/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
    "model": "gpt-image-1.5",
    "prompt": "A cute baby sea otter",
    "n": 1,
    "size": "1024x1024",
    "stream": true
  }' \
  --no-buffer
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
for image in client.images.generate(
    prompt="A cute baby sea otter",
):
  print(image)
```

```javascript
import OpenAI from "openai";

const client = new OpenAI();

const stream = await client.images.generate({
  model: "gpt-image-1.5",
  prompt: "A cute baby sea otter",
  n: 1,
  size: "1024x1024",
  stream: true,
});

for await (const event of stream) {
  console.log(event);
}
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const imagesResponse = await client.images.generate({ prompt: 'A cute baby sea otter' });

console.log(imagesResponse);
```

```go
package main

import (
    "context"
    "fmt"

    "github.com/openai/openai-go"
    "github.com/openai/openai-go/option"
)

func main() {
    client := openai.NewClient(
        option.WithAPIKey("My API Key"),
    )
    imagesResponse, err := client.Images.Generate(context.TODO(), openai.ImageGenerateParams{
        Prompt: "A cute baby sea otter",
    })
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", imagesResponse)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.images.ImageGenerateParams;
import com.openai.models.images.ImagesResponse;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        ImageGenerateParams params = ImageGenerateParams.builder()
            .prompt("A cute baby sea otter")
            .build();
        ImagesResponse imagesResponse = client.images().generate(params);
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

images_response = openai.images.generate(prompt: "A cute baby sea otter")

puts(images_response)
```

## Response

```sse
event: image_generation.partial_image
data: {"type":"image_generation.partial_image","b64_json":"...","partial_image_index":0}

event: image_generation.completed
data: {"type":"image_generation.completed","b64_json":"...","usage":{"total_tokens":100,"input_tokens":50,"output_tokens":50,"input_tokens_details":{"text_tokens":10,"image_tokens":40}}}
```