# Known defects

SauceDemo seeds defects into some of its public training accounts. This log
records the ones this suite detects. They are training defects, not production
incidents, and are documented to show how defects are reported and tracked.

Each automated defect check asserts the correct behaviour, runs once as
`standard_user` as a control that must pass, and once as the defective account
marked `xfail(strict=True)`. If SauceDemo ever fixes a defect, the check
starts passing and the strict mark fails the build, so the log cannot drift
out of date. Last confirmed on 18 December 2026 in Chromium, Firefox and WebKit.

## Automated

| ID | Account | Area | Steps | Expected | Actual | Severity | Check |
|---|---|---|---|---|---|---|---|
| BUG-DEMO-001 | `problem_user` | Catalog | Log in and view the products | Each product shows its own image | All six products show the same image | Medium | `test_each_product_has_its_own_image` |
| BUG-DEMO-002 | `problem_user` | Catalog | Sort by *Price (low to high)* | Products are ordered by price | Order does not change | Medium | `test_sorting_by_price_reorders_products` |
| BUG-DEMO-003 | `problem_user` | Cart | Click *Add to cart* on all six products | Cart badge shows 6 | Some buttons do nothing; badge stops below 6 | High | `test_every_product_can_be_added_to_the_cart` |
| BUG-DEMO-004 | `problem_user` | Checkout | Type a first name, then a last name | Each field keeps what was typed | Typing in *Last Name* overwrites *First Name*; *Last Name* stays empty, so checkout cannot continue | Critical | `test_checkout_name_fields_keep_what_was_typed` |
| BUG-DEMO-005 | `error_user` | Checkout | Complete the details and click *Finish* | Order confirmation page opens | Page stays on the overview; no order is placed | Critical | `test_finish_completes_the_order` |

The full write-up for BUG-DEMO-001, with evidence, is in
[sample-bug-report.md](sample-bug-report.md).

## Observed, not yet automated

Seen during exploratory testing on 18 December 2026 in Chromium:

- `problem_user`: *Remove* on the product page does not remove the product;
  the cart badge keeps its count.
- `error_user`: the *Last Name* field does not accept input, yet checkout
  continues to the overview without a validation error.
- `visual_user`: product prices on the catalog differ from the prices shown to
  `standard_user`, so price sorting looks wrong.

## Accessibility findings below the blocking threshold

The accessibility checks fail only on `serious` or `critical` axe-core
violations. These lower-impact findings were reported on 18 December 2026:

| Page | Rule | Impact | Meaning |
|---|---|---|---|
| Login | `page-has-heading-one` | Moderate | The page has no level-one heading |
| Login | `region` | Moderate | Some content sits outside any landmark region |
| Products | `page-has-heading-one` | Moderate | The page has no level-one heading |
