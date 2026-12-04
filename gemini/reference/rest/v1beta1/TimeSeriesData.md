---
title: "TimeSeriesData"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesData?hl=zh-cn
---

All the data stored in a TensorboardTimeSeries.

Fields

`tensorboardTimeSeriesId`

`string`

Required. The id of the TensorboardTimeSeries, which will become the final component of the TensorboardTimeSeries' resource name

`valueType`

`enum (ValueType)`

Required. Immutable. The value type of this time series. All the values in this time series data must match this value type.

`values[]`

`object (TimeSeriesDataPoint)`

Required. data points in this time series.

| JSON representation |
| --- |
| ``` ValueType ``` |
