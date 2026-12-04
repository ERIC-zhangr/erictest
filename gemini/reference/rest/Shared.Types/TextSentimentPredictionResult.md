---
title: "TextSentimentPredictionResult"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextSentimentPredictionResult?hl=zh-cn
---

Prediction output format for Text Sentiment

Fields

`sentiment`

`integer`

The integer sentiment labels between 0 (inclusive) and sentimentMax label (inclusive), while 0 maps to the least positive sentiment and sentimentMax maps to the most positive one. The higher the score is, the more positive the sentiment in the text snippet is. Note: sentimentMax is an integer value between 1 (inclusive) and 10 (inclusive).

| JSON representation |
| --- |
| ``` { "sentiment": integer } ``` |
