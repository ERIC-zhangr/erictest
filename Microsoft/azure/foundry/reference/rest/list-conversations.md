# List conversations | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/list-conversations

microsoft-foundry.rest.security.o-auth2-auth 

Conversations

# List conversations

GET/openai/v1/conversations

Returns the conversations available in the current project.

## Query parameters

limitinteger

A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

orderenum

Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and`desc` for descending order.

ascdesc

afterstring

A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj\_foo, your subsequent call can include after=obj\_foo in order to fetch the next page of the list.

beforestring

A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj\_foo, your subsequent call can include before=obj\_foo in order to fetch the previous page of the list.

agent\_namestring

Filter by agent name. If provided, only items associated with the specified agent will be returned.

agent\_idstring

Filter by agent ID in the format `name:version`. If provided, only items associated with the specified agent ID will be returned.

## Header parameters

x-ms-user-identitystring

Opaque per-user identity string used to scope endpoint-scoped data to a specific end user. The caller must have the `agents/endpoints/UserIdentityImpersonation/action` RBAC permission.

## Responses

The request has succeeded.

### Body

Content-Type: application/json

dataOpenAI.ConversationResource[]required

The requested list of items.

first\_idstring

The first ID represented in this list.

last\_idstring

The last ID represented in this list.

has\_morebooleanrequired

A value indicating whether there are additional values available not captured in this list.

Client error

### Body

Content-Type: application/json

errorOpenAI.Errorrequired

codestring | nullrequired

messagestringrequired

paramstring | null

typestring

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

detailsOpenAI.Error[]

Additional errors that contributed to this failure.

additionalInfoobject

Additional structured information about the failure.

debugInfoobject

Diagnostic information supplied by the service for troubleshooting.

Server error

### Body

Content-Type: application/json

errorOpenAI.Errorrequired

codestring | nullrequired

messagestringrequired

paramstring | null

typestring

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

detailsOpenAI.Error[]

Additional errors that contributed to this failure.

additionalInfoobject

Additional structured information about the failure.

debugInfoobject

Diagnostic information supplied by the service for troubleshooting.

## Request

```
GET /openai/v1/conversations HTTP/1.1
```

## Response

```
Status: 200
Content-Type: application/json
```

```
Status: 4XX
Content-Type: application/json
```

```
Status: 5XX
Content-Type: application/json
```