AgentKit专用日志存储在`apmplus-server`项目下的`apmplus-server-log`日志主题中。对应的日志字段说明如下表所示。

|字段名称 |示例 |说明 |
|---|---|---|
|attribute |`{"exception.message":"helloworld","exception.type":"*errors.fundamental","foo":"bar","span_id":"698e4273e1a06c01"}` |日志对应的其他属性，JSON格式。 |
|file_line |`uptracezap_demo.go:10` |日志对应的文件行数。 |
|file_name |`uptracezap_demo.go` |日志对应的文件名。 |
|hostname |`test-log-demo-778b86****-jm8t5` |主机名，对应打印日志的容器或者虚拟机。 |
|log_level |`INFO` |日志等级，取值如下：<br><br><br>* **DEBUG**：调试日志<br><br>* **INFO**：普通日志<br><br>* **WARN**：告警日志<br><br>* **ERROR**：错误日志<br><br>*  **???** ：默认值，未设置日志等级时呈现为`???` |
|message |`this is uptrace zap error log demo` |日志原文，对应打印的日志内容。 |
|resource |`{"host.arch":"arm64","host.type":"vm_demo","service.version":"1.0.0"}` |日志对应的资源属性，JSON格式。包含但不限于下面的字段：container_id、instance_id、host.arch、service.version等。 |
|service |`test-log-demo` |服务名。 |
|source |`otl-collector` |上报来源，表示不同的上报方式。 |
|trace_id |`3e0022a380c4bc0c10feb18da17a****` |TraceId，定位唯一的请求。 |

##
