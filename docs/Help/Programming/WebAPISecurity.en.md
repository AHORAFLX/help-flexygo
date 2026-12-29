# WebAPI security: what the role can't do, the API can't either <span class="fh-version-tag" title="Available since version 10">10.0+</span>

Since version 10, **the web API applies the security of the token's role just like the user interface**: what a role cannot see or run on screen, it cannot request through the API either, and the response says so with its own HTTP status and a sentence explaining the reason. The application's OpenAPI (`GET /webapi`) is also trimmed by role: an integration only sees advertised what it can actually use.

This page is for those who integrate with the application (n8n, an ERP, a script) and for those who administer it. AI assistants use the same mechanism: see [AI assistants (MCP)](../AIAssistants/2Reference.md).

---

## 1. Who gets into the API

It is configured in the **WebAPI** tool of the **Security** area of the [control panel](../Administration/ControlPanel.md) (in flexy2022, *Admin Work Area › Security › WebAPI*):

<figure markdown="span">
  ![The WebAPI screen: general switch, authorized data and authorized people](../../docs_assets/images/WebAPISecurity/configuracion.png)
  <figcaption>At the top, the general switch and the timeouts; on the left, what is exposed; on the right, who gets in</figcaption>
</figure>

| Where | What it decides |
|---|---|
| **Enable WebAPI** (`WebAPI_Enabled`) | The whole API, on or off. |
| **Authorized Data** | Which objects, views and processes are published and what can be done with each object (view, list, create, edit, delete, print). What is not published does not exist for the API. |
| **Authorized People**, eye column | Which roles or users can use the API (`WebAPI_Roles`, `WebAPI_Users`; the user overrides their role). |
| **Authorized People**, robot column | The **AI assistants (MCP)** permission, separate from the API one: a role can have one without the other. |

And underneath all that, **the role's usual security**: object permissions (view the record view, view the list), row filters and the permissions of each process. Publishing an object in the API does not bypass any of that.

### Only the defined properties

The API serves **only the object's defined properties** and its keys: in lists, in records, in the insert and edit schemas and in the OpenAPI. A table column that is not a property of the object does not come out, even if it is in the view. The same goes for AI assistants (MCP). It is decided by the **`WebAPI_OnlyDefinedProperties`** setting, which comes **on** and is taken as on when it is missing.

| `WebAPI_OnlyDefinedProperties` | What the API serves |
|---|---|
| `true` (default) | The object's defined properties and its keys |
| `false` | Every column of the object's table, property or not, as before version 10 |

To hide from the API a property that is defined, **WebApiHidden** on the property is still the way.

!!! warning "If an integration reads columns that are not properties"
    Before version 10 the API returned every column of the table. If an integration reads one that is not a property of the object, **define it as a property**. Setting the option to `false` also returns it, but returns every other column of the table along with it.

The token is requested with `POST /token` (`grant_type=password`, `username`, `password`) and travels in `Authorization: Bearer …`.

---

### Origins and call diagnostics <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> { #origins-101 }

In **Security → WebAPI**, review the allowed origins. Separate entries with commas or semicolons. IP addresses, wildcard subdomains and offline application origins are supported. Review any warnings when saving. Matching ignores case and a trailing slash. Sending the `Origin` header alone does not grant access.

- For **400**, check the parameters and the process object. Use the object the process is defined for and omit it for a process without an object. The caller’s identity comes from the server.
- For **403**, check the role and the origin shown in the response. Visibility filters apply even when opening a record by key. Saving also checks edit permissions.
- The log records the actual response status, including **500** for unhandled errors. Requests rejected before reaching the API have no entry. Successful calls do not store the submitted body and errors mask sensitive data.

Open **Scalar** for the interactive documentation. The former Swagger UI route is no longer available.

## 2. Refusals: one status per reason, plus the sentence

Each refusal carries its HTTP status and a sentence in the body saying **what** was refused and **why**. Real responses:

**403: the role cannot see that list.**

```http
GET /webapi/list/sysUser
Authorization: Bearer <token of a user with role users>

HTTP/1.1 403 Forbidden
{"Content":{"Title":"Internal server error","Message":"Unauthorized collection sysUsers for role users","StackTrace":"","InnerMessage":null,"Msgtype":1},"Type":"Ajax"}
```

**400: an object process requested without its object.**

```http
POST /webapi/exec/SyncData

HTTP/1.1 400 Bad Request
{"Content":{"Title":"Bad request","Message":"Process SyncData is defined on sysOfflineSync: send the object and the record (id or filter) to run it on","StackTrace":"","InnerMessage":"","Msgtype":0},"Type":"Ajax"}
```

**404: the record the process is requested on does not exist.**

```http
POST /webapi/exec/SyncData/sysOfflineSync/999999

HTTP/1.1 404 Not Found
{"Content":{"Title":"Not found","Message":"sysOfflineSync record not found: [Offline_Sync].[SyncId]='999999'","StackTrace":"","InnerMessage":"","Msgtype":0},"Type":"Ajax"}
```

The full table:

| Status | When | Sentence |
|---|---|---|
| **401** | Missing, expired or invalid token. | — |
| **403** | The role cannot see the object's list. | `Unauthorized collection {Collection} for role {Role}` |
| **403** | The role cannot see that record (object permission or row filter). | `Unauthorized object {Object} for role {Role}` |
| **403** | The insert or the edit writes a field the role cannot see or change ([details](#fields-not-allowed)). <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> | `Unauthorized properties of {Object} for role {Role}: {Property} (hidden), {Property} (read-only)` |
| **403** | The role cannot run the process on that object. | `Unauthorized process {Process} on {Object} for role {Role}` |
| **400** | Process defined on an object, requested without the object. | `Process {Process} is defined on {Object}: send the object and the record (id or filter) to run it on` |
| **400** | Process requested on an object it is not defined on. <span class="fh-version-tag" title="Available since version 10.0.0.40">10.0.0.40+</span> | `Process {Process} is not defined on {Object}: run it on {Objects}` |
| **400** | Process not defined on any object, requested with an object. <span class="fh-version-tag" title="Available since version 10.0.0.40">10.0.0.40+</span> | `Process {Process} is not defined on any object: run it without one` |
| **400** | Collection process without `filter`: it would run on **all** records. | `Please send filter to select the {Object} records to run {Process} on` |
| **404** | The process's record does not exist (or the role's row filter hides it). | `{Object} record not found: {where}` |
| **409** | The record exists, but its state does not allow the process (*EnabledValues*, *DisabledValues*, *SQLEnabled*). | `Process {Process} is not available for this {Object} record ({where}): its state does not allow it` |

!!! note "The 403 title"
    In the 403, the envelope's `Title` field still says *Internal server error*. The status and the `Message` are what count.

!!! info "Reading a record that does not exist"
    `GET /webapi/object/{Object}/{id}` with an id that does not exist responds **200 with an empty record** (fields without values), as before. The 404 belongs to process execution.

### Fields the role cannot write <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> { #fields-not-allowed }

When a record is created or changed, the API applies the same [property permissions](../Administration/RolesAndPermissions/3Rules.md#properties-fields-that-are-not-seen-or-not-touched) as the record's form: **Visible** and **Editable**. If the call carries a field the role cannot write, it answers **403** and **saves nothing**, not even the other fields.

**Why.** In 10.0 the call answered `200` and left those fields out without saying so: the integration believed it had saved a value that was not there. Now it knows, and the permissions work the same on the screen and in the API.

**How it looks.** The message names **every** field that should not be there and the reason for each one: `Unauthorized properties of Order for role users: Discount (read-only), Margin (hidden)`. The whole call and response:

```http
PUT /webapi/object/Order/1024
{"Notes":"Deliver in the afternoon","Discount":15,"Margin":0.3}

HTTP/1.1 403 Forbidden
{"Content":{"Title":"Internal server error","Message":"Unauthorized properties of Order for role users: Discount (read-only), Margin (hidden)","StackTrace":"","InnerMessage":null,"Msgtype":1},"Type":"Ajax"}
```

| The field, for the role | What happens if you send it |
|---|---|
| Hidden, `(hidden)` | Always 403, whatever the value |
| Read-only, `(read-only)`, when changing a record | 403 if the value differs from the saved one. With the same value, the call goes ahead |
| Read-only, `(read-only)`, when creating a record | 403 if it has a value. Empty, the call goes ahead |

**How to fix it:**

1. **Send only what you want to change.** Remove from the call the fields named in the message and repeat it whole: the previous one saved nothing.
2. **If the integration has to write that field**, give its role permission: in [security](../Administration/RolesAndPermissions/3Rules.md#properties-fields-that-are-not-seen-or-not-touched), **Properties** family, tick **Visible** and **Editable**. If other people share that role, create one for the integration.
3. **Test with the integration's user.** An administrator does not have these limits, so you will not see the error with one.

The record's keys do not count: they can always be sent. A property with **WebApiHidden** is a different thing: it is hidden from every caller and, if you send it, it is ignored without an error.

---

## 3. Processes: always through their object

Rules for running processes:

- **A process defined on an object only runs through that object**: `POST /webapi/exec/{Process}/{Object}/{id}` or, for the collection, `POST /webapi/exec/{Process}/{Collection}?filter=…`. Without the object, 400. A process not bound to any object still runs as always, without an object.
- **Only on the objects it is defined on** <span class="fh-version-tag" title="Available since version 10.0.0.40">10.0.0.40+</span>. Requested on another object, or a process with no object requested with one, it answers 400 and says how to call it. Both securities are still required: the process's and the process's on that object.
- **A parameter that is a field of the record cannot be overridden from the body.** If a parameter's default value is exactly `{{Field}}` and that field belongs to the object, it is taken from the record in the path and whatever arrives in the body is ignored. That way, the state check and the process look at **the same** record. The other parameters (`{{currentDate}}`, those the user fills in…) are still sent.
- **The caller's identity is set by the server** <span class="fh-version-tag" title="Available since version 10.0.0.40">10.0.0.40+</span>. A parameter whose default value is, whole, an identity variable (`{{currentUserId}}`, `{{currentRoleId}}`…) always takes the server's value, even when the call sends another one. Screens do the same with **hidden or locked** parameters; a visible, editable one (an "assign to" that proposes the current user) keeps what is chosen.

---

## 4. The OpenAPI, trimmed by role

`GET /webapi` returns the application's OpenAPI **for the token requesting it** (with `Authorization: Bearer …`; without a token, the one for everything published):

| What the role cannot do | What happens in the OpenAPI |
|---|---|
| Neither view the record view nor view the list of an object | The object disappears: no paths and no schemas. |
| Run a process | That process's `/exec` path is not advertised. |

And what is advertised is described better:

- Each **view** carries its description (the one from *Data views*), not just its name.
- Each **process** says which one it is and what it does ("Run *Process* (*description*) on a *Object* record by ID").
- A process's **hidden parameters** appear as `readOnly`, outside the required ones and with the note "Hidden: filled by the process…, do not send it".

!!! warning "Record view yes, list no"
    If a role can see an object's record view but not its list, the whole object is advertised and the `/list/…` path responds 403 when requested. To keep an integration from seeing it, also remove the record view permission or do not publish the object.

---

## 5. IP lockout, with scope

The application has a list of blocked addresses (**IP Lockouts**, in the **Security** area of the control panel; `Security_IP_Lockout` table). In version 10 **it blocks again**: a blocked address receives `401 Unauthorized` on everything that goes through the Backend, login included.

Each lockout has a **scope** (`Scope`):

| Scope | What it closes |
|---|---|
| `All` | The whole application for that address. It is the scope of lockouts added by hand. |
| `MCP` | Only the MCP server paths (`/mcp` and its registration and tokens); the rest of the application stays open for that address. |

Lockouts are also **created automatically**: suspicious requests (Sentinel's blacklist and greylist, and in the MCP, client registrations, failed token exchanges and calls without a session) are counted per address, and when `SentinelMaxBlackRequests` or `SentinelMaxGreyRequests` is exceeded in a short time, the address is blocked with the scope of whatever caused it.

### Failed attempts to get a token

**50 failed `POST /token` attempts in 60 seconds** from the same address lock it out, with scope `All` (**the whole application**, sign-in page included) and **with no end date**: it stays locked until an administrator removes the row in **IP Lockouts**.

- **Wrong credentials count**: a user that does not exist, a wrong password, an LDAP refusal and an invalid `refresh_token`. The right password of a locked user, or of one without API permission, does not.
- **Every failed attempt** is written to the WebAPI log (`WebAPI_Logs`, type `TOKEN`) with the user name tried and the addresses the request came through, even if the WebAPI log is off. That is how a lockout is traced back to its origin.
- **Local** (loopback) addresses are never locked out.
- The count is kept in memory: each Backend instance counts on its own, and a restart starts over.

| Setting | Default | With `0` |
|---|---|---|
| `WebAPI_MaxFailedTokenAttempts` | `50` attempts | No lockout |
| `WebAPI_FailedTokenInterval` | `60` seconds | No lockout |

!!! danger "Behind a proxy, one lockout shuts everyone out"
    If the address the Backend sees is a proxy's or the Frontend's, a single integration with an expired password locks out that address and, with it, **everyone who comes in through it**. Configure the proxy as explained below.

### The client's address

The address that is checked and recorded in the log is **the client's**, not the Frontend's: the Frontend passes it to the Backend. Behind a reverse proxy, configure `ForwardedHeaders` as described in [Reverse proxy](../../1Deployment/6ReverseProxy/index.md), or all requests will appear to come from the proxy.

---

## 6. If you already have an integration

| Before | Now | What to check |
|---|---|---|
| List denied by role → `200 []` | `403` with the sentence | A client that treated the empty list as "no data" now receives an error: that is correct. |
| Record view denied → `500` | `403` | |
| Denial by role → `401` | `403` (401 is reserved for the token) | A client that renewed the token on seeing a 401 will no longer do so on role denials. |
| Process denied, nonexistent record or state that does not allow it → `500` | `403`, `404`, `409` | |
| Collection process without `filter` → ran on all records | `400` | Always send the `filter`. |
| Object process without object → ran | `400` | Use the path with object and record. |
| `{{Field}}` parameter sent in the body → was used | Ignored | Choose the record through the path. |
| Field hidden or read-only for the role in an insert or an edit → `200` and it was ignored <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> | `403` and nothing is saved | Send only the fields you change, or give the role permission ([see 2](#fields-not-allowed)). |
| Every column of the table was served | Only the defined properties and the keys (`WebAPI_OnlyDefinedProperties`) | Define as a property whatever the integration reads (see 1). |
| Failed token attempts without limit | 50 in 60 s lock the address out of the whole application | Check the integrations' credentials and the proxy (see 5). |
