# BUG-DEMO-001: Product thumbnails do not match product names

> This is an intentionally seeded defect in a public training account. It is
> documented here to demonstrate exploratory testing and bug-report quality,
> not as a production incident report.

## Summary

After logging in as `problem_user`, every product card displays the same dog
image although the cards represent six different products.

## Environment

- Target: `https://www.saucedemo.com/inventory.html`
- Observed: 21 July 2026
- Browser: Chromium-based browser
- Operating system: macOS arm64
- Test account: public `problem_user` training account

## Preconditions

- The SauceDemo login page is reachable.
- Use the public password displayed by the training website.

## Steps to reproduce

1. Open the SauceDemo login page.
2. Log in with the public `problem_user` account.
3. Compare the image, name, and description on each product card.

## Expected result

Each product card should display an image that represents its own product and
matches its accessible alt text.

## Actual result

All six product cards display the same dog image. DOM inspection confirmed that
all six `<img>` elements used the same source:

```text
/assets/sl-404-Cq1a9k9X.jpg
```

The product names and image alt text were different, so the visual asset did not
match the product represented by each card.

## Severity and priority

- Severity: **Medium** — users can still browse and add products, but the
  catalog is visually misleading and fails basic content integrity.
- Priority: **Medium** in a normal commerce environment.

## Evidence

- Six affected product cards confirmed through DOM inspection.
- No related browser console error was recorded.

![Repeated incorrect product image](images/problem-user-defect.jpg)
