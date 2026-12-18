# Playwright & Pytest Web QA Automation

End-to-end tests for the SauceDemo shopping flow, written in Python with
Playwright and Pytest. The suite covers sign-in, session handling, the
catalog, the cart and checkout in Chromium, Firefox and WebKit, runs smoke
checks on an emulated iPhone, scans pages for accessibility problems, and
keeps five documented defects under automated watch.

## Verified result

Local run on 18 December 2026 (macOS, Apple M2 Max, 12 parallel workers):

- **37 checks per browser**, 111 across Chromium, Firefox and WebKit
- **96 passed, 15 expected failures, 0 failed, 0 errors** in 1 min 39 s
- The 15 expected failures are the 5 documented defects, reproduced in each
  of the 3 browsers; their 5 control runs all passed
- Smoke checks on an emulated iPhone 13 (WebKit): **5 passed**

![Cross-browser HTML test report](docs/images/test-report.jpg)

## What is tested

| Area | Coverage |
|---|---|
| Authentication | Valid, locked and invalid sign-in; required fields; blocked access without signing in; logout |
| Catalog | Expected products; sorting by name and price in both directions; add and remove |
| Cart | Several products; removal; contents kept after a reload; return to shopping |
| Checkout | Required fields; item total equals the item prices; total equals item total plus tax; completed order |
| Accessibility | axe-core scans of login, products, cart and checkout form; fails on serious or critical issues |
| Known defects | Five seeded defects in `problem_user` and `error_user`, each with a passing control run |
| Mobile | Smoke checks on an emulated iPhone 13 (WebKit) |

The full list is in [docs/test-cases.md](docs/test-cases.md).

![Successful checkout evidence](docs/images/checkout-success.png)

## How the suite is built

- **Page objects** in `pages/` hold every locator. They use `get_by_test_id`,
  mapped once to SauceDemo's `data-test` attribute, so tests read as user
  actions rather than CSS selectors.
- **Web-first assertions.** Tests wait on `expect(...)` conditions (cart badge
  text, list contents, error messages) instead of reading the page once, which
  removes the timing races that make UI suites flaky.
- **Sign in once, isolate every test.** The suite signs in through the UI once
  per browser, saves the browser storage state, and gives each test a fresh
  context built from it. Carts never leak between tests, and the sign-in step
  is not repeated for every test. The saved state is refreshed every five
  minutes because SauceDemo's session cookie expires after about ten.
- **Parallel runs** with `pytest-xdist`. Before this change the suite ran
  54 checks one at a time in 6 min 40 s; it now runs 111 checks in 1 min 39 s
  on the same machine.
- **Test data in one place**: `tests/data.py` holds the public demo accounts,
  products and customer details.
- **Evidence on failure**: screenshot, video and Playwright trace are kept for
  every failing test, plus a self-contained HTML report.

## Known defects as regression checks

SauceDemo deliberately breaks some of its demo accounts. Rather than skipping
those, the suite turns each defect into a check that asserts the *correct*
behaviour:

- it runs as `standard_user` first, a control that must pass, which proves the
  check works and the failure below is the defect, not a broken locator;
- it then runs as the defective account, marked `xfail(strict=True)` with a
  defect ID. If the defect is ever fixed, the check passes unexpectedly and
  the strict mark fails the build, so the defect log cannot go stale.

| ID | Account | Defect | Severity |
|---|---|---|---|
| BUG-DEMO-001 | `problem_user` | Every product shows the same image | Medium |
| BUG-DEMO-002 | `problem_user` | Sorting by price has no effect | Medium |
| BUG-DEMO-003 | `problem_user` | Some *Add to cart* buttons do nothing | High |
| BUG-DEMO-004 | `problem_user` | Typing a last name overwrites the first name | Critical |
| BUG-DEMO-005 | `error_user` | *Finish* does not complete the order | Critical |

Steps, expected and actual results, further observations and accessibility
findings are in [docs/known-defects.md](docs/known-defects.md). BUG-DEMO-001
also has a full [bug report with evidence](docs/sample-bug-report.md).

![Repeated incorrect product image](docs/images/problem-user-defect.jpg)

## Continuous integration

[`.github/workflows/tests.yml`](.github/workflows/tests.yml) runs on every
push and pull request, on demand, and weekly, because the target is an
external site that can change without notice.

1. **Lint**: `ruff check` and `ruff format --check`.
2. **Desktop**: the full suite in Chromium, Firefox and WebKit as a matrix,
   four workers each.
3. **Mobile**: smoke checks in WebKit emulating an iPhone 13.

The target is a public site reached over the internet, and from GitHub's
runners a page load occasionally stalls. CI therefore retries a test once, but
only when the failure is a page-load timeout (`--only-rerun "Page\.goto:
Timeout"`). Assertion failures and every other error fail the build on the
first attempt, and any retry is counted under *Reruns* in the HTML report.

Each job writes a pass / expected-failure / failure table to the GitHub job
summary and uploads its HTML report, screenshots, videos and traces.

## Getting started

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium firefox webkit
python -m pytest -n auto
```

That runs every check in Chromium. The three-browser run:

```bash
python -m pytest -n auto \
  --browser chromium --browser firefox --browser webkit \
  --html artifacts/report-all-browsers.html
```

Other useful runs:

```bash
python -m pytest -m smoke                     # critical journeys only
python -m pytest -m known_defect              # defect checks and their controls
python -m pytest -m accessibility             # axe-core scans
python -m pytest --browser webkit --device "iPhone 13" -m smoke
ruff check . && ruff format --check .         # lint (pip install ruff==0.17.8)
```

## Reports and debugging

After a run, open `artifacts/report.html` (or the file passed to `--html`).
For a failing test, Playwright keeps the screenshot, video and trace under
`test-results/`. Open a trace with:

```bash
python -m playwright show-trace test-results/<trace-folder>/trace.zip
```

## Project structure

```text
pages/                  Page objects
tests/                  Tests, fixtures (conftest.py) and test data (data.py)
docs/                   Test plan, test cases, defect log, bug report, images
scripts/                CI helper that summarises JUnit results
.github/workflows/      Lint, desktop matrix and mobile jobs
artifacts/              Generated HTML reports (ignored except placeholder)
test-results/           Failure screenshots, videos and traces (ignored)
```

## Test target and data

The suite runs against `https://www.saucedemo.com` with the public demo
accounts printed on its login page. No real order, payment or personal data is
submitted. To run against another authorised copy of the same application:

```bash
BASE_URL=https://authorized-test-environment.example python -m pytest
```

## Known limitations

- The target is an external training site and can change without notice; the
  weekly CI run exists to catch that.
- The suite tests what a user sees in the browser, not backend APIs.
- Accessibility coverage is automated scanning only; it does not replace
  testing with a screen reader or keyboard.
- Mobile coverage is browser emulation, not real devices.

## Open-source attribution

This is an independent portfolio project created by Roy. Its overall testing
approach was informed by the MIT-licensed
[Sauce Labs demo-python project](https://github.com/saucelabs-training/demo-python).
Accessibility checks use axe-playwright-python and axe-core. Details are in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). This project is not
affiliated with or endorsed by Sauce Labs.

## License

The independently written code in this repository is available under the
[MIT License](LICENSE).
