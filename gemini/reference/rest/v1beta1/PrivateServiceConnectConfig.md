---
title: "PrivateServiceConnectConfig"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig?hl=zh-cn
---

Represents configuration for private service connect.

Fields

`enablePrivateServiceConnect`

`boolean`

Required. If true, expose the IndexEndpoint via private service connect.

`projectAllowlist[]`

`string`

A list of Projects from which the forwarding rule will target the service attachment.

`pscAutomationConfigs[]`

`object (PSCAutomationConfig)`

Optional. List of projects and networks where the PSC endpoints will be created. This field is used by Online Inference(Prediction) only.

`enableSecurePrivateServiceConnect`

`boolean`

Optional. If set to true, enable secure private service connect with IAM authorization. Otherwise, private service connect will be done without authorization. Note latency will be slightly increased if authorization is enabled.

`serviceAttachment`

`string`

Output only. The name of the generated service attachment resource. This is only populated if the endpoint is deployed with PrivateServiceConnect.

| JSON representation |
| --- |
| ``` PSCAutomationConfig ``` |
