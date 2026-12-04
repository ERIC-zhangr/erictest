将 DeliveryAI 与禅道连接，用于读取禅道空间信息、筛选器与任务数据。企业管理员集成禅道后，空间管理员可以选择禅道作为需求来源，空间成员完成个人禅道授权后，Agent 将按个人在禅道中的权限执行相关操作。

## 前提条件

* 已开通 DeliveryAI 服务，具体操作请参见 [开通服务](https://docs.volcengine.com/docs/86681/2624343)。

* 已准备可访问禅道实例的管理员账号，并确认该账号可以读取需要接入的需求。

* 已获取禅道实例根地址。地址应为 HTTP/HTTPS 根地址，可包含部署子路径，但不应填写 `/api.php/v2`，也不应包含 URL 凭据、查询参数或片段。

## 配置企业集成

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“企业集成”页签。

3. 在企业集成页签中单击“禅道”卡片右下角的“配置”按钮。

   ![图片](https://p9-arcosite.byteimg.com/tos-cn-i-goo7wpa0wc/58598152b0744fe3a841c5261fdeae29~tplv-goo7wpa0wc-topic.webp)

4. 参考下表，配置参数。

   |**参数** |**说明** |
   |---|---|
   |实例地址 |禅道实例的 HTTP/HTTPS 根地址，可包含部署子路径，不包含 `/api.php/v2`，且不含 URL 凭据、且不含 URL 凭据、query 或 fragment。 |
   |集成账号 |用于后台读取禅道产品和需求的账号，请填写具备相应产品访问权限的管理员账号。 |
   |密码 |集成账号的密码。 |
   |实例时区 |填写禅道实例所在时区，例如 `Asia/Shanghai`，用于解析需求时间。 |
   |后台同步配置 |按需开启。开启后，DeliveryAI 会按页面显示的同步间隔只读同步已绑定产品的需求，不会回写禅道，也不会自动发起交付。 |

5. 单击“确定”按钮保存配置，单击禅道卡片右上角的开关，启用此配置。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c088c6ecfdd055fd5de7f889b8b2d6eb.png)

6. 单击禅道卡片下方的“测试”按钮进行连通性测试。待页面提示成功后，表明连接测试通过。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0c27adb38736f2ad538064fda28c0f9c.png)
