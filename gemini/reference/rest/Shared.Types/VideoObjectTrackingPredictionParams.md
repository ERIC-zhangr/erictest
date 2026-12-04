---
title: "VideoObjectTrackingPredictionParams"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoObjectTrackingPredictionParams?hl=zh-cn
---

Prediction model parameters for Video Object Tracking.

Fields

`confidenceThreshold`

`number`

The Model only returns predictions with at least this confidence score. Default value is 0.0

`maxPredictions`

`integer`

The model only returns up to that many top, by confidence score, predictions per frame of the video. If this number is very high, the Model may return fewer predictions per frame. Default value is 50.

`minBoundingBoxSize`

`number`

Only bounding boxes with shortest edge at least that long as a relative value of video frame size are returned. Default value is 0.0.

| JSON representation |
| --- |
| ``` { "confidenceThreshold": number, "maxPredictions": integer, "minBoundingBoxSize": number } ``` |
