---
title: "REST Resource: projects.locations.nasJobs.nasTrialDetails"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails?hl=zh-cn
---

## Resource: NasTrialDetail

Represents a NasTrial details along with its parameters. If there is a corresponding train NasTrial, the train NasTrial is also returned.

Fields

`name`

`string`

Output only. Resource name of the NasTrialDetail.

`parameters`

`string`

The parameters for the NasJob NasTrial.

`searchTrial`

`object (NasTrial)`

The requested search NasTrial.

`trainTrial`

`object (NasTrial)`

The train NasTrial corresponding to `searchTrial`. Only populated if `searchTrial` is used for training.

| JSON representation |
| --- |
| ``` NasTrial ``` |

| ## Methods |  |
| --- | --- |
| ### `get` | Gets a NasTrialDetail. |
| ### `list` | List top NasTrialDetails of a NasJob. |
