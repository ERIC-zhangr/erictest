

# IAM roles for AgentCore payments

## Role summary
<a name="payments-iam-role-summary"></a>

AgentCore payments uses a five-role IAM model that separates administrative, management, agent execution, service operations, and AWS Marketplace subscription (Coinbase only). Payment service provider connectors add two example roles for payment intents. Set up IAM permissions based on the persona that matches your role.


| Role | Purpose | 
| --- | --- | 
| Administrator (ControlPlaneRole) | Manages payment managers, connectors, and credential providers. For Coinbase, this role also requires the AWS managed policy `AWSMarketplaceManageSubscriptions` to subscribe in AWS Marketplace | 
| Agent developer (ManagementRole) | Manages payment instruments and sessions, cannot execute payments | 
| Payment execution (ProcessPaymentRole) | Executes payment transactions on behalf of agents | 
| Service role (ResourceRetrievalRole) | Assumed by AgentCore payments at runtime to retrieve credentials | 
| Agentic commerce roles (AgentCheckoutRole, CheckoutBackendRole) | For payment service provider connectors only. Your agent’s tools create, read, and cancel payment intents. Your merchant backend, which the agent never calls, creates the approval URL, starts checkout, authorizes, and captures. For more information, see [Agentic commerce payment permissions](#payments-iam-checkout). | 
| Marketplace subscription (`AWSMarketplaceManageSubscriptions` on the Administrator) | For Coinbase, subscribes the account to the **Coinbase Wallets for AgentCore payments** listing in AWS Marketplace. This is an AWS managed policy attached to the Administrator identity, not a separate assumable role. | 

**Tip**  
You can automate the steps on this page with the AgentCore payments skill in the AWS agent toolkit. The skill is part of the **aws-agents** plugin and lets an AI coding agent create your Payment Manager, connector, and credential provider with the AgentCore CLI, create a payment instrument and session using the AgentCore SDK, and add a process payment tool to your agent. For details, see the [quickstart](payments-getting-started.md) and the [AWS agent toolkit on GitHub](https://github.com/aws/agent-toolkit-for-aws/tree/main).

## Why role separation matters
<a name="payments-iam-why-separation"></a>

Separating payment management from payment execution prevents a single compromised identity from both creating sessions with unlimited budgets and executing payments against those sessions. The explicit `Deny` on `ProcessPayment` in the management role enforces this boundary. This also ensures that audit trails clearly distinguish who configured payment resources from who executed transactions.

## Administrator permissions (ControlPlaneRole)
<a name="payments-iam-admin"></a>

For administrators who manage payment managers, connectors, and credential providers:

**Note**  
To use Coinbase as a wallet provider, the administrator must also subscribe the account to the **Coinbase Wallets for AgentCore payments** listing in AWS Marketplace. This requires the AWS managed policy [AWSMarketplaceManageSubscriptions](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSMarketplaceManageSubscriptions.html). With this subscription, your Coinbase wallet usage charges are consolidated into your monthly AWS bill based on Coinbase’s [pricing](https://docs.cdp.coinbase.com/wallets/pricing) on the Coinbase website. There are no additional charges or obligations for the subscription. For more information, see [Subscribe to Coinbase Wallets for AgentCore payments in AWS Marketplace](payments-marketplace-subscription.md).

```json
{
    "Version": "2012-10-17",		 	 	 
    "Statement": [
        {
            "Sid": "AllowPaymentManagerOperations",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:CreatePaymentManager",
                "bedrock-agentcore:GetPaymentManager",
                "bedrock-agentcore:ListPaymentManagers",
                "bedrock-agentcore:DeletePaymentManager",
                "bedrock-agentcore:UpdatePaymentManager"
            ],
            "Resource": [
                "arn:aws:bedrock-agentcore:*:111122223333:payment-manager/*"
            ]
        },
        {
            "Sid": "AllowPaymentConnectorOperations",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:CreatePaymentConnector",
                "bedrock-agentcore:GetPaymentConnector",
                "bedrock-agentcore:ListPaymentConnectors",
                "bedrock-agentcore:DeletePaymentConnector",
                "bedrock-agentcore:UpdatePaymentConnector"
            ],
            "Resource": [
                "arn:aws:bedrock-agentcore:*:111122223333:payment-manager/*/connector/*"
            ]
        },
        {
            "Sid": "AllowCredentialProviderOperations",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:CreatePaymentCredentialProvider",
                "bedrock-agentcore:GetPaymentCredentialProvider",
                "bedrock-agentcore:ListPaymentCredentialProviders",
                "bedrock-agentcore:DeletePaymentCredentialProvider",
                "bedrock-agentcore:UpdatePaymentCredentialProvider"
            ],
            "Resource": [
                "arn:aws:bedrock-agentcore:*:111122223333:token-vault/*/paymentcredentialprovider/*"
            ]
        },
        {
            "Sid": "AllowVendedLogDelivery",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:AllowVendedLogDeliveryForResource"
            ],
            "Resource": [
                "arn:aws:bedrock-agentcore:*:111122223333:payment-manager/*"
            ]
        },
        {
            "Sid": "AllowCreateAwsBillingServiceLinkedRole",
            "Effect": "Allow",
            "Action": "iam:CreateServiceLinkedRole",
            "Resource": "arn:aws:iam::111122223333:role/aws-service-role/agentcore-payments.marketplace.amazonaws.com/AWSServiceRoleForMarketplaceAgenticCommerce",
            "Condition": {
                "StringEquals": {
                    "iam:AWSServiceName": "agentcore-payments.marketplace.amazonaws.com"
                }
            }
        },
        {
            "Sid": "AllowGetAwsBillingServiceLinkedRole",
            "Effect": "Allow",
            "Action": "iam:GetRole",
            "Resource": [
                "arn:aws:iam::111122223333:role/aws-service-role/agentcore-payments.marketplace.amazonaws.com/AWSServiceRoleForMarketplaceAgenticCommerce",
                "arn:aws:iam::111122223333:role/AWSServiceRoleForMarketplaceAgenticCommerce"
            ]
        },
        {
            "Sid": "AllowPassResourceRetrievalRole",
            "Effect": "Allow",
            "Action": "iam:PassRole",
            "Resource": "arn:aws:iam::111122223333:role/AgentCorePaymentsResourceRetrievalRole",
            "Condition": {
                "StringEquals": {
                    "iam:PassedToService": "bedrock-agentcore.amazonaws.com"
                }
            }
        }
    ]
}
```

The `AllowCreateAwsBillingServiceLinkedRole` and `AllowGetAwsBillingServiceLinkedRole` statements are required only if you use AWS Billing. `iam:CreateServiceLinkedRole` lets the administrator create the AWS Marketplace service-linked role, and `iam:GetRole` lets `CreatePaymentConnector` confirm that the role exists. Without `iam:GetRole`, creating an AWS Billing connector fails with an `AccessDeniedException`. The `GetRole` statement lists the role’s ARN both with and without its path. IAM evaluates a request for a role that doesn’t exist yet against the ARN without the path. Because the statement includes both ARNs, a request for a missing role returns an error that explains how to create the role, instead of an access-denied error.

To subscribe to the **Coinbase Wallets for AgentCore payments** listing in AWS Marketplace, the administrator identity also needs the AWS managed policy [AWSMarketplaceManageSubscriptions](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSMarketplaceManageSubscriptions.html). Attach it to the administrator’s IAM role (or user). For example, with the AWS CLI:

```bash
aws iam attach-role-policy \
  --role-name <administrator-role-name> \
  --policy-arn <AWSMarketplaceManageSubscriptions-policy-arn>
```

## Agent developer permissions (ManagementRole)
<a name="payments-iam-developer"></a>

For deterministic/human-in-the-loop (HITL) code that manages payment instruments and sessions but does not execute payments directly:

```json
{
    "Version": "2012-10-17",		 	 	 
    "Statement": [
        {
            "Sid": "AllowPaymentManagement",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:CreatePaymentInstrument",
                "bedrock-agentcore:GetPaymentInstrument",
                "bedrock-agentcore:ListPaymentInstruments",
                "bedrock-agentcore:DeletePaymentInstrument",
                "bedrock-agentcore:CreatePaymentSession",
                "bedrock-agentcore:GetPaymentSession",
                "bedrock-agentcore:ListPaymentSessions",
                "bedrock-agentcore:DeletePaymentSession"
            ],
            "Resource": [
                "arn:aws:bedrock-agentcore:*:111122223333:payment-manager/*"
            ]
        },
        {
            "Sid": "DenyProcessPayment",
            "Effect": "Deny",
            "Action": "bedrock-agentcore:ProcessPayment",
            "Resource": "*"
        }
    ]
}
```

**Note**  
This policy explicitly denies `ProcessPayment` to enforce separation of duties between management operations and payment execution. This ensures only deterministic code paths can set control plane operations, while agentic execution is only able to process payment without overriding budgets or creating payment instruments to work around this.

## Payment execution permissions (ProcessPaymentRole)
<a name="payments-iam-execution"></a>

For deterministic code paths that execute payment transactions on behalf of agents:

```json
{
    "Version": "2012-10-17",		 	 	 
    "Statement": [
        {
            "Sid": "AllowProcessPayment",
            "Effect": "Allow",
            "Action": "bedrock-agentcore:ProcessPayment",
            "Resource": [
                "arn:aws:bedrock-agentcore:*:111122223333:payment-manager/*"
            ]
        },
        {
            "Sid": "AllowPaymentReadOperations",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:GetPaymentInstrument",
                "bedrock-agentcore:GetPaymentInstrumentBalance",
                "bedrock-agentcore:GetPaymentSession"
            ],
            "Resource": [
                "arn:aws:bedrock-agentcore:*:111122223333:payment-manager/*"
            ]
        }
    ]
}
```

**Important**  
Do not include PaymentSession *write* permissions (for example, `CreatePaymentSession`) and `ProcessPayment` in the same role, or the caller can bypass payment limits by creating new sessions with elevated budgets.

## Agentic commerce payment permissions
<a name="payments-iam-checkout"></a>

Payment service provider connectors (Amazon Pay, Stripe, and PayPal) use the payment intent operations. Like `ProcessPayment`, each operation is authorized as `bedrock-agentcore:<OperationName>` on the Payment Manager ARN.

We recommend that you split these operations between two roles:
+ Your agent’s tools get the operations that set up a purchase and report on it. The agent calls a tool, and the tool code calls AgentCore payments. Run the tools in your own code, for example an AWS Lambda function behind AgentCore Gateway. Don’t give the agent runtime role any payment permissions.
+ Your merchant backend gets the operations that get buyer approval, start checkout, and move money. The agent never calls the backend. It hands the buyer off to your checkout page with the payment intent ID, and your checkout page calls the backend.

**Important**  
The role split works only when the Payment Manager uses the `AWS_IAM` authorizer type. With `CUSTOM_JWT`, AgentCore payments authorizes each call with the bearer token, not with IAM policies. Any caller with a valid token for the Payment Manager can call every operation, including `InitiatePaymentIntent`, `AuthorizePaymentIntent`, and `CapturePaymentIntent`, and IAM `Deny` statements have no effect. You can’t mix authorizer types in one Payment Manager, and every operation on a payment intent uses the Payment Manager that created it. To separate your agent from the operations that move money, use an `AWS_IAM` Payment Manager.


| Example role | Operations | Purpose | 
| --- | --- | --- | 
| Agent tools (AgentCheckoutRole) |  `CreatePaymentIntent`, `GetPaymentIntent`, and `CancelPaymentIntent`  | Builds the payment intent from your catalog, reports the status, and cancels a purchase that the buyer abandons. | 
| Merchant backend (CheckoutBackendRole) |  `CreateBuyerApprovalUrl`, `InitiatePaymentIntent`, `AuthorizePaymentIntent`, `CapturePaymentIntent`, and `GetPaymentIntent`  | Creates the approval URL for your checkout page, starts checkout with the payment service provider, returns the data that your UI renders, and authorizes and captures the payment. | 

The buyer approval widget calls other AgentCore payments operations for the buyer, through the Buyer Approval SDK. You don’t call these operations, and you don’t grant them to either role.

### Agent tool permissions (AgentCheckoutRole)
<a name="payments-iam-checkout-agent"></a>

Attach the following policy to the role that your agent’s tool code runs as. The explicit `Deny` statements block buyer approval, checkout, and money movement. They also block all Payment Manager, connector, and payment auth operations. A `Deny` overrides broader policies attached to the same role:

```json
{
    "Version": "2012-10-17",		 	 	 
    "Statement": [
        {
            "Sid": "AllowAgentPaymentIntentOperations",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:CreatePaymentIntent",
                "bedrock-agentcore:GetPaymentIntent",
                "bedrock-agentcore:CancelPaymentIntent"
            ],
            "Resource": [
                "arn:aws:bedrock-agentcore:*:111122223333:payment-manager/*"
            ]
        },
        {
            "Sid": "DenyApprovalCheckoutAndMoneyMovement",
            "Effect": "Deny",
            "Action": [
                "bedrock-agentcore:CreateBuyerApprovalUrl",
                "bedrock-agentcore:InitiatePaymentIntent",
                "bedrock-agentcore:AuthorizePaymentIntent",
                "bedrock-agentcore:CapturePaymentIntent"
            ],
            "Resource": "*"
        },
        {
            "Sid": "DenyControlPlane",
            "Effect": "Deny",
            "Action": [
                "bedrock-agentcore:*PaymentManager*",
                "bedrock-agentcore:*PaymentConnector*",
                "bedrock-agentcore:*PaymentCredentialProvider*"
            ],
            "Resource": "*"
        }
    ]
}
```

Scope each agent session to one buyer. IAM can’t restrict the user ID, the Payment Manager, or the connector in a call, so your tool code must set them. Set the `X-Amzn-Bedrock-AgentCore-Payments-User-Id` header in your tool code from the signed-in buyer’s session, not from model output. AgentCore payments then rejects a call for a payment intent that another user ID created. For more information, see [Set the UserId header correctly](payments-security-best-practices.md#payments-security-userid-header).

**Important**  
Don’t give your agent `CreateBuyerApprovalUrl`. The approval URL contains a bearer credential, and any client that has it can confirm the approval. A caller that can create the URL can therefore confirm an approval without the buyer. Also block approval URLs in your agent’s browser and HTTP tools. For more information, see [What buyer approval covers](payments-buyer-approval.md#payments-buyer-approval-trust).

### Merchant backend permissions (CheckoutBackendRole)
<a name="payments-iam-checkout-backend"></a>

Attach the following policy to your merchant backend, such as an AWS Lambda function that your checkout page calls. Your agent never calls this backend. The backend returns `partnerIntentData` as structured JSON for your UI to render, and the agent never receives payment service provider secrets such as the Stripe `clientSecret`:

```json
{
    "Version": "2012-10-17",		 	 	 
    "Statement": [
        {
            "Sid": "AllowCheckoutOperations",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:CreateBuyerApprovalUrl",
                "bedrock-agentcore:InitiatePaymentIntent",
                "bedrock-agentcore:AuthorizePaymentIntent",
                "bedrock-agentcore:CapturePaymentIntent",
                "bedrock-agentcore:GetPaymentIntent"
            ],
            "Resource": [
                "arn:aws:bedrock-agentcore:*:111122223333:payment-manager/*"
            ]
        }
    ]
}
```

This policy doesn’t include `CancelPaymentIntent`, because the agent cancels a payment intent before the buyer pays. If your backend also cancels, for example to release a `FUTURE` hold that you don’t capture, add `bedrock-agentcore:CancelPaymentIntent` to this policy.

Follow these practices for the backend:
+ Check that the payment intent belongs to the signed-in buyer before you call `CreateBuyerApprovalUrl` or `InitiatePaymentIntent`.
+ Send the approval URL only to your checkout page. Don’t return it to the agent.
+ Call `AuthorizePaymentIntent` only after your page receives the payment service provider’s confirmation.
+ Call `CapturePaymentIntent` only after you fulfill the order. To limit capture further, move `CapturePaymentIntent` to a separate fulfillment role.
+ For a Stripe `SETUP` payment intent, `CapturePaymentIntent` charges the saved payment method without the buyer present. Grant it only to code that charges for fulfilled orders.

## Service role permissions (ResourceRetrievalRole)
<a name="payments-iam-service-role"></a>

The following service role is assumed by AgentCore payments at runtime to retrieve credentials and manage workload identities. It is not assigned to human users.

### Trust policy
<a name="payments-iam-service-role-trust"></a>

The service role must trust the `bedrock-agentcore.amazonaws.com` service principal. The following trust policy scopes access to a specific account and Payment Manager:

```json
{
    "Version": "2012-10-17",		 	 	 
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Service": "bedrock-agentcore.amazonaws.com"
            },
            "Action": "sts:AssumeRole",
            "Condition": {
                "StringEquals": {
                    "aws:SourceAccount": "<account>"
                },
                "ArnLike": {
                    "aws:SourceArn": "arn:aws:bedrock-agentcore:<region>:<account>:payment-manager/<payment-manager-name>-*"
                }
            }
        }
    ]
}
```

### Base permissions (attached on Payment Manager creation)
<a name="payments-iam-service-role-base"></a>

When a Payment Manager is created, the following permissions are attached to the service role. These grant the Payment Manager access to workload identity and payment token operations:

```json
{
    "Version": "2012-10-17",		 	 	 
    "Statement": [
        {
            "Sid": "WorkloadIdentityManagement",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:CreateWorkloadIdentity",
                "bedrock-agentcore:DeleteWorkloadIdentity"
            ],
            "Resource": [
                "arn:aws:bedrock-agentcore:<region>:<account>:workload-identity-directory/default",
                "arn:aws:bedrock-agentcore:<region>:<account>:workload-identity-directory/default/workload-identity/*"
            ]
        },
        {
            "Sid": "WorkloadIdentityAccess",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:GetWorkloadAccessToken"
            ],
            "Resource": [
                "arn:aws:bedrock-agentcore:<region>:<account>:workload-identity-directory/default",
                "arn:aws:bedrock-agentcore:<region>:<account>:workload-identity-directory/default/workload-identity/<payment-manager-name>-*"
            ]
        },
        {
            "Sid": "PaymentTokenBaseAccess",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:GetResourcePaymentToken"
            ],
            "Resource": [
                "arn:aws:bedrock-agentcore:<region>:<account>:token-vault/default",
                "arn:aws:bedrock-agentcore:<region>:<account>:workload-identity-directory/default",
                "arn:aws:bedrock-agentcore:<region>:<account>:workload-identity-directory/default/workload-identity/<payment-manager-name>-*"
            ]
        },
        {
            "Sid": "PaymentCredentialProviderProvisioning",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:CreatePaymentCredentialProvider",
                "bedrock-agentcore:GetPaymentCredentialProvider",
                "bedrock-agentcore:TagResource"
            ],
            "Resource": [
                "arn:aws:bedrock-agentcore:<region>:<account>:token-vault/<token-vault-id>",
                "arn:aws:bedrock-agentcore:<region>:<account>:token-vault/<token-vault-id>/paymentcredentialprovider/*"
            ]
        }
    ]
}
```

### KMS permissions
<a name="payments-iam-service-role-kms"></a>

If you configure a customer-managed AWS KMS key on your Payment Manager, add the following permissions to the service role:

```json
{
    "Version": "2012-10-17",		 	 	 
    "Statement": [
        {
            "Sid": "KMSPermissions",
            "Effect": "Allow",
            "Action": [
                "kms:Decrypt",
                "kms:GenerateDataKey"
            ],
            "Resource": [
                "arn:aws:kms:<region>:<account>:key/<key-id>"
            ],
            "Condition": {
                "StringEquals": {
                    "aws:ResourceAccount": "<account>"
                },
                "StringLike": {
                    "kms:EncryptionContext:aws:payments-manager:arn": "arn:aws:bedrock-agentcore:<region>:<account>:payment-manager/*"
                }
            }
        }
    ]
}
```

### Per-connector permissions
<a name="payments-iam-service-role-connector"></a>

Each time a payment connector is added to the Payment Manager, the following permissions are appended to the service role. These grant access to the specific payment credential provider and its backing secrets. A credential provider can reference a secret that you own (`EXTERNAL`), such as a Stripe restricted key or an Amazon Pay MWS authorization token. If you use an existing service role, add that secret’s ARN to `<secret-arns>`:

```json
{
    "Version": "2012-10-17",		 	 	 
    "Statement": [
        {
            "Sid": "PaymentTokenAccess",
            "Effect": "Allow",
            "Action": [
                "bedrock-agentcore:GetResourcePaymentToken"
            ],
            "Resource": [
                "<payment-credential-provider-arn>"
            ]
        },
        {
            "Sid": "SecretsManagerAccess",
            "Effect": "Allow",
            "Action": [
                "secretsmanager:GetSecretValue"
            ],
            "Resource": [
                "<secret-arns>"
            ],
            "Condition": {
                "StringEquals": {
                    "aws:ResourceAccount": "<account>"
                }
            }
        }
    ]
}
```

## Using an existing role
<a name="payments-iam-existing-role"></a>

If you choose to use an existing service role instead of creating a new one, ensure that the role has:

1. The trust policy shown above, with `bedrock-agentcore.amazonaws.com` as the trusted principal.

1. The base permissions for workload identity and payment token access.

1. Per-connector permissions for each payment credential provider that the Payment Manager’s connectors reference.

**Note**  
The Administrator, Agent developer, and Payment execution roles use a standard account trust policy allowing `arn:aws:iam::111122223333:root` to assume them.

For example IAM policies, see [Identity and access management for Amazon Bedrock AgentCore](security-iam.md).