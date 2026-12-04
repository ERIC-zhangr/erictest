# CertConfig

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-certconfig
- 更新时间：2026-08-22 18:43:42

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | HTTPS 证书的配置信息，包括证书名称、证书内容和私钥 |  |
| certName | string | 证书的名称。支持字母、数字、下划线（\_）和短划线（-），不能以数字和短划线（-）开头。长度范围为 1~128 个字符。 | my-cert |
| certificate | string | 证书，如果是证书链，则需要依次填写多个证书。 | -----BEGIN CERTIFICATE-----\nxxxxx\n-----END CERTIFICATE----- |
| privateKey | string | 私钥。 | -----BEGIN RSA PRIVATE KEY-----\nxxxxx\n-----END RSA PRIVATE KEY----- |
