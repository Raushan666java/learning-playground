# Billing and Plans

Acme Cloud bills monthly in advance for seat licences and monthly in arrears for
usage. The two components appear as separate line items on every invoice.

## Plan tiers

Starter includes three seats, 50 GB of storage and 100,000 API calls per month.
Growth includes ten seats, 500 GB of storage and 2 million API calls per month.
Enterprise is quoted individually and includes a dedicated support engineer.

## Overage pricing

Calls beyond the plan allowance are billed at 0.40 USD per thousand requests on
Starter and 0.25 USD per thousand on Growth. Storage beyond the allowance is billed
at 0.10 USD per GB per month. Overage never blocks traffic unless the account has
explicitly enabled a hard spend cap.

## Spend caps

Account owners can set a monthly hard spend cap under Billing, then Limits. When the
cap is reached, API requests return HTTP 402 until the cap is raised or the billing
period resets. Caps apply to usage only and never to seat licences.

## Invoices and tax

Invoices are generated on the first day of each billing period and are available as
PDF from the Billing page. Indian customers are charged 18 percent GST; the GSTIN can
be added under Billing, then Tax details, and applies from the next invoice onward.
Invoices older than twelve months are archived and must be requested from support.

## Failed payments

A failed payment triggers three retries over seven days. On the third failure the
account enters a read-only state: data is preserved but writes and API calls are
blocked. Accounts remain read-only for 30 days before suspension.
