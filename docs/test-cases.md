# Automated test cases

Each browser engine runs 37 checks: 27 functional checks, 10 known-defect
checks (5 controls that must pass and 5 expected failures) and 4 accessibility
checks. Smoke checks also run on an emulated iPhone 13 in WebKit.

| ID | Area | Scenario | Expected result |
|---|---|---|---|
| AUTH-01 | Authentication | Log in as `standard_user` | Products page opens |
| AUTH-02 | Authentication | Log in as `locked_out_user` | Locked-account error appears |
| AUTH-03 | Authentication | Use invalid credentials | Authentication error appears |
| AUTH-04 | Authentication | Submit an empty username | Username-required error appears |
| AUTH-05 | Authentication | Submit an empty password | Password-required error appears |
| AUTH-06 | Authentication | Open the products URL without signing in | Access is refused with an error |
| AUTH-07 | Authentication | Log out, then open the products URL | Access is refused with an error |
| INV-01 | Catalog | Open the product catalog | Six expected products appear |
| INV-02 | Catalog | Sort by name, A to Z and Z to A | Names are in the chosen order |
| INV-03 | Catalog | Sort by price, low to high and high to low | Prices are in the chosen order |
| INV-04 | Catalog | Add one product | Badge shows 1 and the button becomes Remove |
| INV-05 | Catalog | Remove that product | Badge disappears and Add to cart returns |
| CART-01 | Cart | Add two products and open the cart | Both products are listed |
| CART-02 | Cart | Remove one of two products | Only the other product remains |
| CART-03 | Cart | Reload the cart page | Cart contents are kept |
| CART-04 | Cart | Choose Continue Shopping | Products page opens again |
| CHECK-01 | Checkout | Leave first name empty | First-name error appears |
| CHECK-02 | Checkout | Leave last name empty | Last-name error appears |
| CHECK-03 | Checkout | Leave postal code empty | Postal-code error appears |
| CHECK-04 | Checkout | Review a two-item order | Item total equals the item prices; total equals item total plus tax |
| CHECK-05 | Checkout | Finish a valid order | Confirmation page and message appear |
| A11Y-01 | Accessibility | Scan login, products, cart and checkout form | No serious or critical axe-core violations |
| DEF-01 to DEF-05 | Known defects | See [known-defects.md](known-defects.md) | Control passes; defective account fails as expected |
