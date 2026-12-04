客户调用OpenAPI接口，是通过向指定服务地址发送请求，并需满足签名信息和具体接口的业务信息来完成的。OpenAPI的请求结构组织如下，以**DeleteAgentKitRuntime**为例：

```JSON
POST https://agentkit.cn-beijing.volcengineapi.com?Action=DeleteRuntime&Version=2025-10-30 HTTP/1.1
Content-Type: application/json
{
    "RuntimeId": "r-ye6hflyl1c598vs****"
}
```

* `POST`表示API的请求方式。

* `https://agentkit.cn-beijing.volcengineapi.com`即为服务接入地址，为获得低延迟，建议您根据资源所在的地域选择对应的[服务接入地址](https://www.volcengine.com/docs/86681/1913772)（Endpoint）。

* `Action=DeleteRuntime`指定了要调用的API。

* `"RuntimeId": "r-ye6hflyl1c598vs****"`是DeleteAgentKitRuntime接口规定的参数。

### 通信协议

支持通过 HTTP 或 HTTPS 两种方式进行请求通信，推荐使用安全性更高的 HTTPS 方式发送请求。

### 请求方法

请求方法详见各个接口具体的需求。AgentKit的OpenAPI仅支持POST请求。

### 请求参数

OpenAPI请求包含两类参数：公共请求参数和接口请求参数。其中，公共请求参数是每一个接口需要包含的，具体可参见公共参数小节。接口请求参数是各个接口特有的，详见各个接口描述。

### 字符编码

请求及返回结果使用UTF\-8的字符集进行编码。
