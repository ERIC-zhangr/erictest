# OSSMountPoint

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-ossmountpoint
- 更新时间：2026-08-22 18:53:22

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | OSS 挂载点配置 |  |
| bucketName | string | 挂载的 OSS Bucket。 | my-bucket |
| bucketPath | string | 挂载的 OSS Bucket 路径。 | /my-dir |
| endpoint | string | OSS 访问地址。 | http://oss-cn-shanghai.aliyuncs.com |
| mountDir | string | 挂载目录。 | /mnt/dir |
| readOnly | boolean | 是否只读。 | true |
