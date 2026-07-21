# Test Plan

## Objective

Validate the critical shopping journey on the SauceDemo training website and
provide repeatable evidence for authentication, inventory, cart, and checkout
behavior.

## In scope

- Positive and negative login scenarios
- Required-field validation
- Product catalog visibility and sorting
- Add/remove cart behavior
- Cart persistence between pages
- Checkout validation, totals, and completion
- Chromium, Firefox, and WebKit execution

## Out of scope

- Real payments or personal information
- Load, security, and penetration testing
- SauceDemo backend/API validation
- Testing on production commerce websites

## Environments

| Environment | Value |
|---|---|
| Target | `https://www.saucedemo.com` |
| Desktop viewport | 1440 x 900 |
| Browsers | Chromium, Firefox, WebKit |
| Test data | Public demo accounts only |

## Entry criteria

- Target website is reachable.
- Dependencies and Playwright browsers are installed.
- Public demo credentials are available on the login page.

## Exit criteria

- All smoke tests pass in the three supported browser engines.
- Any regression failure has a screenshot, video, and trace.
- The HTML report is generated and reviewed.
- Exploratory observations are documented with expected/actual behavior and evidence.

## Risks

- The target is an external training website and may change without notice.
- Intentional problem-user defects are not treated as production incidents.
- Network instability can produce failures unrelated to application behavior.
