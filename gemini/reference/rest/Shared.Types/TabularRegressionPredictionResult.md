---
title: "TabularRegressionPredictionResult"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TabularRegressionPredictionResult?hl=zh-cn
---

Prediction output format for Tabular Regression.

Fields

`value`

`number`

The regression value.

`lowerBound`

`number`

The lower bound of the prediction interval.

`upperBound`

`number`

The upper bound of the prediction interval.

`quantileValues[]`

`number`

Quantile values.

`quantilePredictions[]`

`number`

Quantile predictions, in 1-1 correspondence with quantileValues.

| JSON representation |
| --- |
| ``` { "value": number, "lowerBound": number, "upperBound": number, "quantileValues": [ number ], "quantilePredictions": [ number ] } ``` |
