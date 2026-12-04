---
title: "TimeSeriesForecastingPredictionResult"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSeriesForecastingPredictionResult?hl=zh-cn
---

Prediction output format for time Series Forecasting.

Fields

`value`

`number`

The regression value.

`quantileValues[]`

`number`

Quantile values.

`quantilePredictions[]`

`number`

Quantile predictions, in 1-1 correspondence with quantileValues.

`tftFeatureImportance`

`object (TftFeatureImportance)`

Only use these if TFt is enabled.

| JSON representation |
| --- |
| ``` TftFeatureImportance ``` |
