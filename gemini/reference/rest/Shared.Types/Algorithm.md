---
title: "Algorithm"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Algorithm?hl=zh-cn
---

The available search algorithms for the Study.

| Enums |  |
| --- | --- |
| `ALGORITHM_UNSPECIFIED` | The default algorithm used by Agent Platform for [hyperparameter tuning](https://cloud.google.com/vertex-ai/docs/training/hyperparameter-tuning-overview) and [Agent Platform Vizier](https://cloud.google.com/vertex-ai/docs/vizier). |
| `GRID_SEARCH` | Simple grid search within the feasible space. To use grid search, all parameters must be `INTEGER`, `CATEGORICAL`, or `DISCRETE`. |
| `RANDOM_SEARCH` | Simple random search within the feasible space. |
