# Did you know Flexygo has webhooks?

Flexygo can receive events from external services regardless of their transmission protocol.

This feature enables secure integration with third-party services. For example, it can be used to securely receive notification of when a user completes a payment and start shipping an order.

![](../../docs_assets/images/DidYouKnow/Webhooks/1.png)

Flexygo can also **notify outwards** when a record changes (outbound webhooks) and open decisions to people or roles: [Approvals, human tasks and outbound webhooks](../../Help/Programming/ApprovalsAndWebhooks.md).

## Check a signed request <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> { #signed-101 }

Use the original request data when validating a signature in the receiving process. Flexygo preserves the body and uploaded files. Check the process result and any warnings or errors in the response. Guest users do not see stack traces or internal server paths.
