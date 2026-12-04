---
title: "VideoClassificationAnnotation"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoClassificationAnnotation?hl=zh-cn
---

Annotation details specific to video classification.

Fields

`timeSegment`

`object (TimeSegment)`

This Annotation applies to the time period represented by the TimeSegment. If it's not set, the Annotation applies to the whole video.

`annotationSpecId`

`string`

The resource id of the AnnotationSpec that this Annotation pertains to.

`displayName`

`string`

The display name of the AnnotationSpec that this Annotation pertains to.

| JSON representation |
| --- |
| ``` TimeSegment ``` |
