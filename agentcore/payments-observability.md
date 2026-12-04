

# Observability with Amazon CloudWatch

AgentCore payments supports observability through Amazon CloudWatch, so you can monitor and troubleshoot your payment integration.
+  **Amazon CloudWatch** is the AWS monitoring and observability service. It collects and tracks metrics, logs, and traces from your AWS resources, giving you visibility into application performance.
+  **Vended logs** are logs that AWS services publish on your behalf directly to your CloudWatch log group. Unlike application logs that you instrument yourself, vended logs are generated automatically by the service. You configure where to deliver them.
+  **Spans** represent units of work within a request (for example, an API call and its downstream operations). Use spans to trace the flow of a request through the system and identify latency bottlenecks or failures.

After you complete the following setup procedures, data plane API calls (for example, `CreatePaymentInstrument` or `CreatePaymentIntent`) produce logs in your configured CloudWatch log group. Calls that are part of a sampled trace also produce spans.

## Prerequisites
<a name="payments-observability-prerequisites"></a>
+ A **CloudWatch log group** as the delivery destination (for example, `/bedrock-agentcore/payments/my-logs`). If you do not have one, create one using the console or CLI.
+ The **resource ARN** of your PaymentManager.
+ To receive spans, turn on CloudWatch Transaction Search in each AWS Region where you use AgentCore payments. Transaction Search stores spans in the `aws/spans` log group. You turn it on once for each account and Region. For more information, see [Transaction Search](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Transaction-Search.html) in the *Amazon CloudWatch User Guide*.

Create a log group:

**Example**  
Open the CloudWatch console, go to **Logs > Log groups**, and choose **Create log group**. Enter a name like `/bedrock-agentcore/payments/my-logs` and select your preferred retention period.

```bash
aws logs create-log-group --log-group-name /bedrock-agentcore/payments/my-logs
```

## IAM permissions
<a name="payments-observability-iam"></a>

Your IAM user or role must have the following permissions to create log and span delivery resources:

```json
{
    "Version": "2012-10-17",		 	 	 
    "Statement": [
        {
            "Sid": "CloudWatchLogsVendedDelivery",
            "Effect": "Allow",
            "Action": [
                "logs:CreateDelivery",
                "logs:CreateLogGroup",
                "logs:CreateLogStream",
                "logs:DeleteDelivery",
                "logs:DeleteDeliveryDestination",
                "logs:DeleteDeliverySource",
                "logs:DeleteLogGroup",
                "logs:DeleteResourcePolicy",
                "logs:DescribeLogGroups",
                "logs:DescribeResourcePolicies",
                "logs:GetDelivery",
                "logs:GetDeliveryDestination",
                "logs:GetDeliverySource",
                "logs:PutDeliveryDestination",
                "logs:PutDeliverySource",
                "logs:PutLogEvents",
                "logs:PutResourcePolicy",
                "logs:PutRetentionPolicy"
            ],
            "Resource": "*"
        },
        {
            "Sid": "XRayApplicationSignalsCloudTrail",
            "Effect": "Allow",
            "Action": [
                "xray:GetTraceSegmentDestination",
                "xray:ListResourcePolicies",
                "xray:PutResourcePolicy",
                "xray:PutTelemetryRecords",
                "xray:PutTraceSegments",
                "xray:UpdateTraceSegmentDestination",
                "application-signals:StartDiscovery",
                "cloudtrail:CreateServiceLinkedChannel"
            ],
            "Resource": "*"
        },
        {
            "Sid": "CreateServiceLinkedRoleForAppSignals",
            "Effect": "Allow",
            "Action": "iam:CreateServiceLinkedRole",
            "Resource": "arn:*:iam::*:role/aws-service-role/application-signals.cloudwatch.amazonaws.com/AWSServiceRoleForCloudWatchApplicationSignals"
        },
        {
            "Sid": "BedrockAgentCoreVendedLogDelivery",
            "Effect": "Allow",
            "Action": "bedrock-agentcore:AllowVendedLogDeliveryForResource",
            "Resource": "*"
        }
    ]
}
```

## Vended logs
<a name="payments-observability-vended-logs"></a>

Vended logs appear as application logs in your configured log group. These are generated automatically by the AgentCore payments service for every data plane API call.

### Payment intent status logs
<a name="payments-observability-agentic-commerce-logs"></a>

For payment service provider connectors, AgentCore payments also writes one log event each time a payment intent or a buyer approval changes status. The payment service provider connectors are Amazon Pay, Stripe, and PayPal. Use these events to follow one payment intent, or to count how many payment intents reach each step.

Each event sets `aws.resource.type` to `AWS::BedrockAgentCore::PaymentIntent`. To filter on resource type, use this type, not the Payment Manager type. The `body.log` field contains the change as key-value pairs:

```
Payment intent state changed. operation=AuthorizePaymentIntent paymentIntentId=payment-intent-a1b2c3 paymentConnectorId=myconnector-a1b2c3 captureStrategy=FUTURE paymentIntentStatus=AUTHORIZED
```

The keys are `operation`, `paymentIntentId`, `paymentConnectorId`, `captureStrategy`, and either `paymentIntentStatus` or `buyerApprovalStatus`. A key with no value is left out. The `operation` key names the call that changed the status. This can be a payment intent operation, `GetPaymentIntent` when it refreshes a pending capture, or a call from the buyer approval widget, such as `AcceptBuyerApproval`.

The following CloudWatch Logs Insights query counts the payment intents that reached each status:

```
filter @message like "Payment intent state changed"
| parse @message /paymentIntentId=(?<intent>\S+)/
| parse @message /(paymentIntentStatus|buyerApprovalStatus)=(?<status>\S+)/
| stats count_distinct(intent) as intents by status
```

## Vended spans
<a name="payments-observability-vended-spans"></a>

Vended spans are trace records for individual requests. Use them to visualize request flow in AWS X-Ray. Each span represents a unit of work (for example, an API call and its downstream operations), enabling you to identify latency bottlenecks or failures.

### Span names
<a name="_span_names"></a>

AgentCore payments emits one span for each data plane API call that is part of a sampled trace. Span names follow the pattern `Bedrock.AgentCore.Payments.<Operation>`:


| Span Name | Description | 
| --- | --- | 
|  `Bedrock.AgentCore.Payments.ProcessPayment`  | Process a payment transaction | 
|  `Bedrock.AgentCore.Payments.CreatePaymentInstrument`  | Create a payment instrument | 
|  `Bedrock.AgentCore.Payments.GetPaymentInstrument`  | Retrieve a payment instrument | 
|  `Bedrock.AgentCore.Payments.ListPaymentInstruments`  | List payment instruments | 
|  `Bedrock.AgentCore.Payments.DeletePaymentInstrument`  | Delete a payment instrument | 
|  `Bedrock.AgentCore.Payments.GetPaymentInstrumentBalance`  | Get instrument balance | 
|  `Bedrock.AgentCore.Payments.CreatePaymentSession`  | Create a payment session | 
|  `Bedrock.AgentCore.Payments.GetPaymentSession`  | Retrieve a payment session | 
|  `Bedrock.AgentCore.Payments.ListPaymentSessions`  | List payment sessions | 
|  `Bedrock.AgentCore.Payments.DeletePaymentSession`  | Delete a payment session | 

Payment service provider connectors add spans for the payment intent operations:


| Span Name | Description | 
| --- | --- | 
|  `Bedrock.AgentCore.Payments.CreatePaymentIntent`  | Create a payment intent | 
|  `Bedrock.AgentCore.Payments.CreateBuyerApprovalUrl`  | Create a buyer approval URL | 
|  `Bedrock.AgentCore.Payments.InitiatePaymentIntent`  | Start checkout with the payment service provider | 
|  `Bedrock.AgentCore.Payments.AuthorizePaymentIntent`  | Confirm the payment with the payment service provider | 
|  `Bedrock.AgentCore.Payments.CapturePaymentIntent`  | Capture funds, or charge a saved payment method | 
|  `Bedrock.AgentCore.Payments.CancelPaymentIntent`  | Cancel a payment intent | 
|  `Bedrock.AgentCore.Payments.GetPaymentIntent`  | Get a payment intent, and refresh a pending capture | 

The calls that the buyer approval widget makes don’t produce spans.

AgentCore payments creates a span only for a request that is part of a sampled trace. The request must include an `X-Amzn-Trace-Id` header with `Sampled=1`. An agent that you instrument with AWS Distro for OpenTelemetry (ADOT) sends this header for sampled requests. Calls without tracing, for example from the AWS CLI, don’t produce spans. Spans can take up to 10 minutes to appear.

### Span attributes
<a name="_span_attributes"></a>

Each span includes the following attributes for filtering and analysis in AWS X-Ray:


| Attribute | Description | 
| --- | --- | 
|  `aws.payments.payment_manager_id`  | The Payment Manager ID for this request | 
|  `aws.payments.payment_connector_id`  | The Payment Connector ID (when applicable) | 
|  `aws.payments.payment_instrument_id`  | The Payment Instrument ID (when applicable) | 
|  `aws.payments.payment_session_id`  | The Payment Session ID (when applicable) | 
|  `aws.payments.payment_intent_id`  | The payment intent ID (payment intent operations, except `CreateBuyerApprovalUrl`) | 
|  `aws.payments.spend_amount`  | The payment amount (`ProcessPayment`, and payment intent calls that move money) | 
|  `aws.payments.spend_currency`  | The payment currency (`ProcessPayment`, and payment intent calls that move money) | 
|  `aws.payments.session_remaining_budget`  | Remaining session budget after payment (ProcessPayment only) | 
|  `aws.payments.total_budget_amount`  | Total session budget (ProcessPayment only) | 
|  `aws.payments.merchant`  | The merchant address (payTo) for the transaction (ProcessPayment only) | 
|  `aws.payments.payment_agent_name`  | The agent name, if provided via the `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` header | 
|  `aws.payments.token_fetch_latency_ms`  | Latency of credential token retrieval from AgentCore Identity (ProcessPayment only) | 

Spans for payment intent operations that change a status also include the following attributes:


| Attribute | Description | 
| --- | --- | 
|  `aws.payments.connector_type`  | The connector type, for example `Stripe`  | 
|  `aws.payments.payment_intent_status`  | The payment intent status after the call | 
|  `aws.payments.buyer_approval_status`  | The buyer approval status after the call | 
|  `aws.payments.capture_strategy`  | The capture strategy: `INSTANT`, `FUTURE`, or `SETUP`  | 

On `CreatePaymentIntent`, and on `CancelPaymentIntent` before checkout starts, the connector type is `Unspecified`. To group spans or metrics by connector, use the payment connector ID.

For an `INSTANT` payment intent, money moves on `AuthorizePaymentIntent`. For `FUTURE` and `SETUP`, money moves on `CapturePaymentIntent`.

Standard AWS attributes are also included on every span:
+  `aws.region` — The AWS Region
+  `aws.account.id` — The caller’s account ID
+  `aws.resource.arn` — The PaymentManager ARN
+  `aws.request_id` — The request ID
+  `http.response.status_code` — The HTTP response status code

## Vended metrics
<a name="payments-observability-metrics"></a>

AgentCore payments publishes the following metrics to your Amazon CloudWatch namespace. Use these to build dashboards, set alarms, and monitor payment health.


| Metric | Unit | Description | 
| --- | --- | --- | 
|  `OperationSuccess`  | Count | Number of successful API calls | 
|  `OperationFailure`  | Count | Number of failed API calls | 
|  `OperationLatency`  | Milliseconds | End-to-end latency per API call | 
|  `SpendAmount`  | None | Payment amount processed, by `Currency`. Includes `ProcessPayment` and payment intent calls that move money. | 
|  `TransactionCount`  | Count | Number of payments that moved money. Includes `ProcessPayment` and payment intent calls that move money. | 
|  `Throttles`  | Count | Number of throttled requests | 
|  `UserErrors`  | Count | Number of client-side validation errors | 
|  `ActiveSessions`  | Count | Number of active payment sessions | 
|  `PaymentRequestCount`  | Count | Total payment requests | 
|  `PaymentSuccessCount`  | Count | Successful payment transactions | 
|  `PaymentFailureCount`  | Count | Failed payment transactions | 
|  `PaymentLatency`  | Milliseconds | Payment processing latency | 

Payment service provider connectors also publish the following metrics:


| Metric | Unit | Description | 
| --- | --- | --- | 
|  `PaymentIntentCount`  | Count | Number of payment intent status changes | 
|  `BuyerApprovalCount`  | Count | Number of buyer approval status changes | 

A declined authorization usually doesn’t change the payment intent status, so it doesn’t add to `PaymentIntentCount`. `OperationFailure` with `Operation` set to `AuthorizePaymentIntent` counts every failed authorization call, including declines. A declined `SETUP` charge on `CapturePaymentIntent` sets the status to `PAYMENT_DECLINED` or `REAUTH_REQUIRED`, and `PaymentIntentCount` counts it.

### Metric dimensions
<a name="_metric_dimensions"></a>

Metrics are published with the following dimensions for filtering:
+  **Operation** — The API operation name (always present)
+  **PaymentManagerId** — The Payment Manager ID (when available)
+  **PaymentConnectorId** — The Payment Connector ID (when available)
+  **AgentName** — The agent name from the `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` header. If the request has no agent name, the value is `Unspecified`. This dimension is always present.
+  **Currency** — The payment currency (for SpendAmount metric)
+  **ConnectorType** — The connector type, for example `Stripe` (`TransactionCount` and `PaymentIntentCount`)
+  **CaptureStrategy** — `INSTANT`, `FUTURE`, or `SETUP` (payment intent metrics)
+  **PaymentIntentStatus** — The new payment intent status (`PaymentIntentCount`)
+  **BuyerApprovalStatus** — The new buyer approval status (`BuyerApprovalCount`)

CloudWatch returns data only for a query that names every dimension of a metric. The following table lists the full dimension set for each payment service provider metric:


| Metric | Dimensions | 
| --- | --- | 
|  `PaymentIntentCount`  |  `Operation`, `PaymentManagerId`, `PaymentConnectorId`, `AgentName`, `PaymentIntentStatus`, `CaptureStrategy`, and `ConnectorType`  | 
|  `BuyerApprovalCount`  |  `Operation`, `PaymentManagerId`, `PaymentConnectorId`, `AgentName`, `BuyerApprovalStatus`, and `CaptureStrategy`  | 
|  `TransactionCount` (payment intents) |  `Operation`, `PaymentManagerId`, `PaymentConnectorId`, `AgentName`, `CaptureStrategy`, and `ConnectorType`  | 
|  `TransactionCount` (`ProcessPayment`) |  `Operation`, `PaymentManagerId`, `PaymentConnectorId`, `AgentName`, and `ConnectorType`  | 

On `CreatePaymentIntent`, and on `CancelPaymentIntent` before checkout starts, `ConnectorType` is `Unspecified`. To count a full payment funnel for one connector, filter on `PaymentConnectorId` instead of `ConnectorType`.

## Enable observability
<a name="payments-observability-enable"></a>

**Example**  
From the Payment Manager details page in the Amazon Bedrock AgentCore console:  

1. Navigate to the **Log deliveries and tracing** section.

1. Configure log delivery to your CloudWatch log group.

1. Enable traces to view spans in AWS X-Ray.
The **Observability** section on the Payment Manager details page provides real-time metrics including session counts, API invocations, transaction success rates, and error rates.

```bash
# Step 1: Allow vended log delivery for your Payment Manager
aws bedrock-agentcore allow-vended-log-delivery-for-resource \
    --resource-arn "arn:aws:bedrock-agentcore:us-west-2:123456789012:payment-manager/my-manager"

# Step 2: Create a delivery source
aws logs put-delivery-source \
    --name "payments-logs" \
    --resource-arn "arn:aws:bedrock-agentcore:us-west-2:123456789012:payment-manager/my-manager" \
    --log-type "APPLICATION_LOGS"

# Step 3: Create a delivery destination
aws logs put-delivery-destination \
    --name "payments-log-destination" \
    --delivery-destination-configuration '{"destinationResourceArn": "arn:aws:logs:us-west-2:123456789012:log-group:/bedrock-agentcore/payments/my-logs"}'

# Step 4: Create the delivery
aws logs create-delivery \
    --delivery-source-name "payments-logs" \
    --delivery-destination-arn "arn:aws:logs:us-west-2:123456789012:delivery-destination:payments-log-destination"

# Step 5: Create a trace delivery source
aws logs put-delivery-source \
    --name "payments-traces" \
    --resource-arn "arn:aws:bedrock-agentcore:us-west-2:123456789012:payment-manager/my-manager" \
    --log-type "TRACES"

# Step 6: Create an X-Ray delivery destination
aws logs put-delivery-destination \
    --name "payments-trace-destination" \
    --delivery-destination-type "XRAY"

# Step 7: Create the trace delivery
aws logs create-delivery \
    --delivery-source-name "payments-traces" \
    --delivery-destination-arn "arn:aws:logs:us-west-2:123456789012:delivery-destination:payments-trace-destination"
```

```python
import boto3

# Allow vended log delivery for your Payment Manager
agentcore_client = boto3.client("bedrock-agentcore-control", region_name="us-west-2")
agentcore_client.allow_vended_log_delivery_for_resource(
    resourceArn="arn:aws:bedrock-agentcore:us-west-2:123456789012:payment-manager/my-manager"
)

# Configure CloudWatch Logs delivery
logs_client = boto3.client("logs", region_name="us-west-2")

# Create delivery source
logs_client.put_delivery_source(
    name="payments-logs",
    resourceArn="arn:aws:bedrock-agentcore:us-west-2:123456789012:payment-manager/my-manager",
    logType="APPLICATION_LOGS"
)

# Create delivery destination
logs_client.put_delivery_destination(
    name="payments-log-destination",
    deliveryDestinationConfiguration={
        "destinationResourceArn": "arn:aws:logs:us-west-2:123456789012:log-group:/bedrock-agentcore/payments/my-logs"
    }
)

# Create the delivery
logs_client.create_delivery(
    deliverySourceName="payments-logs",
    deliveryDestinationArn="arn:aws:logs:us-west-2:123456789012:delivery-destination:payments-log-destination"
)

# Create a trace delivery source
logs_client.put_delivery_source(
    name="payments-traces",
    resourceArn="arn:aws:bedrock-agentcore:us-west-2:123456789012:payment-manager/my-manager",
    logType="TRACES"
)

# Create an X-Ray delivery destination
trace_destination = logs_client.put_delivery_destination(
    name="payments-trace-destination",
    deliveryDestinationType="XRAY"
)

# Create the trace delivery
logs_client.create_delivery(
    deliverySourceName="payments-traces",
    deliveryDestinationArn=trace_destination["deliveryDestination"]["arn"]
)
```

For more information on AgentCore observability, see [AgentCore Observability](observability.md). For gateway-specific metrics and spans, see [AgentCore generated gateway observability data](observability-gateway-metrics.md).