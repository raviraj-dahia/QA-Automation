# QA Automation Framework – E-commerce Website(saucedemo)

## Project Overview

This project is an automated testing framework for an e-commerce web application using Python, Playwright and Pytest.

The framework follows the Page Object Model (POM) design pattern to maintain reusable and organized test code.

It also includes GitHub Actions for Continuous Integration (CI), HTML test reports and Docker support.

## Tech Stack

- **Programming Language:** Python 3.12
- **Automation Tool:** Playwright
- **Testing Framework:** Pytest
- **Design Pattern:** Page Object Model (POM)
- **Version Control:** Git and GitHub
- **CI/CD:** GitHub Actions
- **Containerization:** Docker
- **Test Reports:** Pytest HTML

## Project Structure

```text
QA-Automation/
│
├── pages/
│   ├── login_page.py
│   
│
├── tests/
│   ├── test_login.py
│   └── test_product.py
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── conftest.py
├── requirements.txt
├── pytest.ini
├── Dockerfile
├── .dockerignore
└── README.md
```

## Testing Features

- Automated UI testing using Playwright.
- Page Object Model implementation.
- Reusable fixtures using Pytest.
- Data-driven testing with multiple test inputs.
- Browser automation and element validation.
- Automated test execution using GitHub Actions.
- HTML test report generation.
- Docker-based test execution in a Linux environment.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/raviraj-dahia/QA-Automation.git
cd QA-Automation
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Playwright browser

```bash
python -m playwright install chromium
```

### 4. Run tests

```bash
pytest -v
```

### 5. Generate HTML report

```bash
pytest -v --html=report.html --self-contained-html
```

## Docker Execution

This project supports Docker to execute automated tests in a consistent Linux environment.

### Build Docker image

```bash
docker build -t qa-automation .
```

### Run automated tests

```bash
docker run --rm qa-automation
```

### Generate and retrieve HTML report

The Docker image is configured to generate an HTML report automatically.

```bash
docker run --name qa-report qa-automation
docker cp qa-report:/app/report.html ./report.html
```

Open `report.html` in a browser to view the test execution results.

## Continuous Integration – GitHub Actions

GitHub Actions is configured to execute automated tests when changes are pushed to the main branch.

The workflow:
- Sets up Python.
- Installs project dependencies.
- Installs Playwright Chromium.
- Executes Pytest.
- Generates an HTML report.
- Uploads the report as a workflow artifact.

## Test Results

The Docker execution was successfully verified:

- Tests collected: 3
- Tests passed: 3
- Tests failed: 0

## Test Execution Report

The automated login tests were executed successfully using Docker.

![Pytest Test Report](screenshots/test_report.png)



## Repository

[GitHub – QA Automation Framework](https://github.com/raviraj-dahia/QA-Automation)

## Author

QA Automation Project – Python | Playwright | Pytest | Docker | GitHub Actions
