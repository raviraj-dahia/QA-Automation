
# E-Commerce Website QA Automation Framework

## Project Overview

This project is an end-to-end test automation framework for the SauceDemo e-commerce application.

It uses Python, Playwright and Pytest to automate important user workflows, including login, product browsing, shopping cart operations, checkout and order completion.

## Tech Stack

- Python 3.12
- Playwright
- Pytest
- Pytest HTML
- Page Object Model (POM)
- JSON test data
- Git and GitHub
- GitHub Actions CI/CD
- Docker

## Project Structure

```text
playwright_demo/
├── pages/
│   ├── login_page.py
│   ├── product_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── checkout_overview_page.py
├── tests/
│   ├── test_login.py
│   ├── test_products.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   └── test_order.py
├── test_data/
│   ├── login_data.json
│   └── checkout_data.json
├── screenshots/
├── .github/workflows/tests.yml
├── conftest.py
├── pytest.ini
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## Test Coverage

### Login
- Valid login
- Invalid login
- Locked user
- Empty username
- Empty password
- Logout

### Products
- Product listing
- Product count
- Product names and prices
- Sorting by price
- Sorting alphabetically
- Product details

### Shopping Cart
- Add one product
- Add multiple products
- Remove one product
- Remove all products
- Cart badge verification
- Continue shopping

### Checkout
- Checkout page navigation
- First name validation
- Last name validation
- Postal code validation
- Valid customer information
- Cancel checkout

### Order
- Order overview
- Product verification
- Subtotal verification
- Tax verification
- Total calculation
- Complete order
- Order confirmation
- Return to products

## Framework Design

The framework follows the Page Object Model.

- Page classes contain locators and reusable actions.
- Test files contain test scenarios and assertions.
- JSON files store test data.
- `conftest.py` manages the browser fixture.
- Pytest executes the tests and generates reports.

## Installation

Clone the repository:

```bash
git clone https://github.com/raviraj-dahia/QA-Automation.git
cd QA-Automation
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Chromium:

```bash
python -m playwright install chromium
```

## Run Tests

Run the complete test suite:

```bash
pytest
```

Run a specific module:

```bash
pytest tests/test_login.py
pytest tests/test_products.py
pytest tests/test_cart.py
pytest tests/test_checkout.py
pytest tests/test_order.py
```

## HTML Report

Generate an HTML report:

```bash
pytest --html=report.html --self-contained-html
```

Open `report.html` in a browser to inspect the test results.

## Docker Execution

Build the Docker image:

```bash
docker build -t qa-automation .
```

Run the tests:

```bash
docker run --name qa-report qa-automation
```

Copy the report from the container:

```bash
docker cp qa-report:/app/report.html ./report.html
```

## CI/CD

GitHub Actions automatically executes the test suite when code is pushed to the main branch or a pull request is opened against main.

The workflow:
1. Checks out the repository.
2. Installs Python and dependencies.
3. Installs Playwright Chromium.
4. Executes Pytest.
5. Uploads the HTML report.

## Application Under Test

https://www.saucedemo.com/

## Author

QA Automation Portfolio Project
