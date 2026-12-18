"""Public SauceDemo test data.

Every account below and the shared password are printed on the SauceDemo login
page for training purposes. No private credentials are stored in this project.
"""

import os

PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")

STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"
PROBLEM_USER = "problem_user"
ERROR_USER = "error_user"

PRODUCTS = {
    "sauce-labs-backpack": "Sauce Labs Backpack",
    "sauce-labs-bike-light": "Sauce Labs Bike Light",
    "sauce-labs-bolt-t-shirt": "Sauce Labs Bolt T-Shirt",
    "sauce-labs-fleece-jacket": "Sauce Labs Fleece Jacket",
    "sauce-labs-onesie": "Sauce Labs Onesie",
    "test.allthethings()-t-shirt-(red)": "Test.allTheThings() T-Shirt (Red)",
}

CUSTOMER = {"first_name": "Test", "last_name": "User", "postal_code": "10001"}
