# Automated Test Cases

The local suite executes 18 checks in each browser engine. The verified
three-browser run therefore contains 54 test results.

| ID | Area | Scenario | Expected result |
|---|---|---|---|
| AUTH-01 | Authentication | Log in as `standard_user` | Inventory page opens |
| AUTH-02 | Authentication | Log in as `locked_out_user` | Locked-account error appears |
| AUTH-03 | Authentication | Use invalid credentials | Authentication error appears |
| AUTH-04 | Authentication | Submit an empty username | Username-required error appears |
| AUTH-05 | Authentication | Submit an empty password | Password-required error appears |
| INV-01 | Inventory | Open the product catalog | Six expected products appear |
| INV-02 | Inventory | Sort by price, low to high | Prices are in ascending order |
| INV-03 | Inventory | Sort by name, Z to A | Names are in descending order |
| INV-04 | Inventory | Add one product | Badge becomes 1 and button becomes Remove |
| INV-05 | Inventory | Remove the selected product | Cart badge disappears |
| CART-01 | Cart | Add two products and open cart | Both selected products appear |
| CART-02 | Cart | Remove one of two products | Only the expected product remains |
| CART-03 | Cart | Choose Continue Shopping | Inventory page opens again |
| CHECK-01 | Checkout | Leave first name empty | First-name error appears |
| CHECK-02 | Checkout | Leave last name empty | Last-name error appears |
| CHECK-03 | Checkout | Leave postal code empty | Postal-code error appears |
| CHECK-04 | Checkout | Review the order total | Item total plus tax equals total |
| CHECK-05 | Checkout | Finish a valid order | Confirmation page and message appear |
