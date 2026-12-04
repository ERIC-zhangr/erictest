# Extend a video | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/video-generation-create-video-extend-multipart-video-generation-create-video-extend-json

Videos

# Extend a video

 `POST`  `/openai/v1/videos/extensions` 

Extends a video from the supplied request.

## Request Body

The multipart request body. The request body.

`Content-Type: multipart/form-data`

- `video` `OpenAI.VideoReferenceInputParam | any` required

  One of the following: 

  - `id` `string` required

    The identifier of the completed video.

  - `any`

- `prompt` `string` required

  Updated text prompt that directs the extension generation.

- `seconds` `OpenAI.CreateVideoExtendMultipartBody` required

  Length of the newly generated extension segment in seconds (allowed values: 4, 8, 12, 16, 20).

`Content-Type: application/json`

- `video` `OpenAI.VideoReferenceInputParam` required

  Reference to the completed video.

  - `id` `string` required

    The identifier of the completed video.

- `prompt` `string` required

  Updated text prompt that directs the extension generation.

- `seconds` `enum` required

  `4` `8` `12`

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `id` `string` required

  Unique identifier for the video job.

- `object` `enum` required

  The object type, which is always `video`.

  `video`

- `model` `string | enum` required

  Any of the following: 

  - `string`

  - `enum`

    `sora-2` `sora-2-pro` `sora-2-2025-10-06` `sora-2-pro-2025-10-06` `sora-2-2025-12-08`

- `status` `enum` required

  `queued` `in_progress` `completed` `failed`

- `progress` `integer` required

- `created_at` `integer` required

  Unix timestamp (seconds) for when the job was created.

- `completed_at` `integer | null` required

  Unix timestamp (seconds) for when the job completed, if finished.

- `expires_at` `integer | null` required

  Unix timestamp (seconds) for when the downloadable assets expire, if set.

- `prompt` `string | null` required

- `size` `enum` required

  `720x1280` `1280x720` `1024x1792` `1792x1024`

- `seconds` `string` required

  Duration of the generated clip in seconds. For extensions, this is the stitched total duration.

- `remixed_from_video_id` `string | null` required

- `error` `OpenAI.Error-2 | null` required

  An error that occurred while generating the response.

  - `code` `string` required

    A machine-readable error code that was returned.

  - `type` `string | null`

  - `param` `string | null`

  - `message` `string` required

    A human-readable description of the error that was returned.

  - `headers` `object`

    The Retry-After and Retry-After-Ms headers returned with the original error, if any.

    - `[key: string]` `string`

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource`

    - `review_target` `string | null`

    - `error_type` `string | enum`

      Any of the following: 

      - `string`

      - `enum`

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string`

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer`

      - `message` `string` required

        The public continuation instruction.

Client error

### Body

`Content-Type: application/json`

- `error` `OpenAI.Error` required

  - `code` `string | null` required

  - `message` `string` required

  - `param` `string | null`

  - `type` `string`

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource`

    - `review_target` `string | null`

    - `error_type` `string | enum`

      Any of the following: 

      - `string`

      - `enum`

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string`

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer`

      - `message` `string` required

        The public continuation instruction.

  - `details` `OpenAI.Error[]`

    Additional errors that contributed to this failure.

  - `additionalInfo` `object`

    Additional structured information about the failure.

  - `debugInfo` `object`

    Diagnostic information supplied by the service for troubleshooting.

Server error

### Body

`Content-Type: application/json`

- `error` `OpenAI.Error` required

  - `code` `string | null` required

  - `message` `string` required

  - `param` `string | null`

  - `type` `string`

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource`

    - `review_target` `string | null`

    - `error_type` `string | enum`

      Any of the following: 

      - `string`

      - `enum`

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string`

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer`

      - `message` `string` required

        The public continuation instruction.

  - `details` `OpenAI.Error[]`

    Additional errors that contributed to this failure.

  - `additionalInfo` `object`

    Additional structured information about the failure.

  - `debugInfo` `object`

    Diagnostic information supplied by the service for troubleshooting.

## Request

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const video = await client.videos.extend({
  prompt: 'x',
  seconds: '4',
  video: fs.createReadStream('path/to/file'),
});

console.log(video.id);
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
video = client.videos.extend(
    prompt="x",
    seconds="4",
    video=b"Example data",
)
print(video.id)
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
    video, err := client.Videos.Extend(context.TODO(), openai.VideoExtendParams{
        Prompt:  "x",
        Seconds: openai.VideoSeconds4,
        Video: openai.VideoExtendParamsVideoUnion{
            OfFile: io.Reader(bytes.NewBuffer([]byte("Example data"))),
        },
    })
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", video.ID)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.videos.Video;
import com.openai.models.videos.VideoExtendParams;
import com.openai.models.videos.VideoSeconds;
import java.io.ByteArrayInputStream;
import java.io.InputStream;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        VideoExtendParams params = VideoExtendParams.builder()
            .prompt("x")
            .seconds(VideoSeconds._4)
            .video(new ByteArrayInputStream("Example data".getBytes()))
            .build();
        Video video = client.videos().extend(params);
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

video = openai.videos.extend_(prompt: "x", seconds: :"4", video: StringIO.new("Example data"))

puts(video)
```