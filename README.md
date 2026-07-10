# Swag Labs (saucedemo.com) — Selenium POM Automation Suite

Automated regression suite for **https://www.saucedemo.com**, built for the
FNC PH QE Practice Mobilization Program — Phase 2, Track B (Test Automation).

## Stack

- Python 3.10+
- Selenium WebDriver 4.x
- pytest + pytest-html (reporting)
- Page Object Model (POM)

## Project structure

```
saucedemo-automation/
├── conftest.py            # shared pytest fixtures (driver setup/teardown)
├── pytest.ini              # pytest config — enables HTML report on every run
├── requirements.txt
├── pages/                  # one Page Object per screen
│   ├── base_page.py        # shared wait/interaction helpers
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py       # data-driven: valid / invalid / locked-out (3 cases, 1 test)
│   ├── test_cart.py        # add item to cart
│   ├── test_checkout.py    # happy-path checkout
│   └── test_logout.py      # logout / session end
└── reports/                 # HTML report is written here after each run
```

## Setup

**Prerequisite:** Google Chrome installed. Selenium Manager (bundled with
Selenium 4.6+) automatically downloads the matching ChromeDriver — no manual
driver download or PATH setup needed.

```bash
git clone <your-repo-url>
cd saucedemo-automation

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

## Running the suite

```bash
pytest
```

This runs all tests with a visible Chrome window and writes an HTML report to
`reports/report.html` — open that file in a browser to see pass/fail per test.

Other useful commands:

```bash
pytest tests/test_login.py -v                  # run one file
pytest tests/test_login.py -k valid_login -v    # run one parametrized case
pytest -k "not checkout"                        # skip a scenario
```

To run headless (no visible browser window), uncomment the
`--headless=new` line in `conftest.py`.

## Test coverage

| File | Covers |
|---|---|
| `test_login.py` | Valid login, invalid password, locked-out login — as **one** parametrized (data-driven) test |
| `test_cart.py` | Add an item to the cart, badge updates to 1 |
| `test_checkout.py` | End-to-end happy-path checkout to order confirmation |
| `test_logout.py` | Logout returns the user to the login page |

6 total test executions (3 from the parametrized login test + 3 standalone),
satisfying the ≥5 automated test case requirement.

## Design notes

- **POM boundary:** `pages/` holds every locator and every raw Selenium call.
  Test files only call page-object methods and assert on the values those
  methods return — no `By.*` or `driver.find_element` calls appear in `tests/`.
- **Setup/teardown:** pytest's idiomatic equivalent of a JUnit base test class
  is a fixture. `conftest.py`'s `driver` fixture creates a fresh browser
  before each test (setup) and guarantees `driver.quit()` after (teardown),
  even if the test fails.
- **Selenium Manager** removes the need to commit or download a chromedriver
  binary, which keeps the repo portable across machines.
