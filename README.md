# Playwright & Pytest Web QA Automation

I built this project to test the main shopping flow on SauceDemo with Python,
Playwright, and Pytest. It covers login, product sorting, cart behavior, form
validation, and checkout across Chromium, Firefox, and WebKit.

## Verified result

- **18 automated checks** per browser
- **Chromium, Firefox, and WebKit**
- **54 passed, 0 failed, 0 errors** in the verified local run on 21 July 2026
- Coverage of selected login, inventory, cart, validation, and checkout workflows

![Cross-browser HTML test report](docs/images/test-report.jpg)

## What is tested

| Area | Coverage |
|---|---|
| Authentication | Successful login, locked user, invalid credentials, required fields |
| Inventory | Catalog content, price sorting, name sorting, add/remove behavior |
| Cart | Multiple products, item removal, return to shopping |
| Checkout | Required fields, total calculation, successful order completion |

![Successful checkout evidence](docs/images/checkout-success.png)

## Key features

- Reusable page objects and Pytest fixtures
- Positive, negative, and validation scenarios
- Chromium, Firefox, and WebKit support
- Screenshot, video, and Playwright Trace retention for failures
- Self-contained HTML report with custom styling
- GitHub Actions cross-browser matrix
- Manual test plan, test-case catalog, and evidence-backed sample bug report

## Exploratory testing evidence

The intentionally defective `problem_user` account was also reviewed manually.
All six products used the same incorrect image source even though their names
and alt text were different. The observation, expected behavior, DOM evidence,
severity, and screenshot are recorded in the
[sample bug report](docs/sample-bug-report.md).

![Repeated incorrect product image](docs/images/problem-user-defect.jpg)

## Project structure

```text
pages/                  Reusable page objects
tests/                  Authentication, inventory, cart, and checkout tests
docs/                   Test plan, report styling, and portfolio images
artifacts/              Generated HTML reports (ignored except placeholder)
test-results/           Failure screenshots, videos, and traces (ignored)
.github/workflows/      Cross-browser continuous integration
```

## Getting started

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium firefox webkit
python -m pytest
```

The command above is the quick Chromium run. Reproduce the verified
three-browser result with:

```bash
python -m pytest \
  --browser chromium \
  --browser firefox \
  --browser webkit \
  --html artifacts/report-all-browsers.html
```

Run one browser explicitly:

```bash
python -m pytest --browser chromium
```

Run only critical journeys:

```bash
python -m pytest -m smoke
```

## Reports and debugging

After a run, open `artifacts/report.html`. When a test fails, Playwright saves
the configured screenshot, video, and trace under `test-results/`.

Open a retained trace with:

```bash
python -m playwright show-trace test-results/<trace-folder>/trace.zip
```

## Test target and data

The suite runs against `https://www.saucedemo.com` and uses only the public demo
accounts displayed on that website. No real order, payment, or personal data is
submitted. Override the target for an authorized compatible environment with:

```bash
BASE_URL=https://authorized-test-environment.example python -m pytest
```

## Known limitations

- The target website is external and can change without notice.
- This suite validates browser-visible workflows, not backend APIs.
- Mobile viewport coverage and accessibility auditing are planned extensions.

## Open-source attribution

This is an independent portfolio project created by Roy. Its overall testing
approach was informed by the MIT-licensed
[Sauce Labs demo-python project](https://github.com/saucelabs-training/demo-python).
The complete attribution note is in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
This project is not affiliated with or endorsed by Sauce Labs.

## License

The independently written code in this repository is available under the
[MIT License](LICENSE).
