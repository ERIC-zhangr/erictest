---
title: "AudioResponseFormat"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AudioResponseFormat?hl=zh-cn
---

Configuration for audio-specific output formatting.

Fields

`delivery`

`enum (DeliveryMode)`

Optional. Delivery mode for the generated content.

`mimeType`

`enum (MimeType)`

Optional. The MIME type of the audio output.

`sampleRate`

`integer`

Optional. Sample rate for the generated audio in Hertz.

`bitRate`

`integer`

Optional. Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus).

| JSON representation |
| --- |
| ``` DeliveryMode ``` |
