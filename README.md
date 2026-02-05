# Selenium UI Automation Framework (Page Object Model)

## Overview
This project is a foundational UI automation framework built using **Selenium**, **PyTest**, and the **Page Object Model (POM)** design pattern.

The goal of this project is to demonstrate:
- clean UI automation structure
- maintainable Page Object design
- stable test execution using explicit waits
- proper use of PyTest fixtures

This framework focuses only on **UI automation fundamentals**.  
API-based setup and orchestration are intentionally excluded and are covered in later projects.

---

## Tech Stack
- Python
- Selenium WebDriver
- PyTest
- Page Object Model (POM)

## Project Structure

```
selenium-pom-framework/
│
├── pages/
│   ├── base_page.py          # Common Selenium actions and utilities
│   ├── login_page.py         # Login page locators and actions
│   └── dashboard_page.py     # Dashboard page validations
│
├── tests/
│   ├── test_login_success.py # Valid login scenario
│   ├── test_login_failure.py # Invalid login handling
│   └── test_logout.py        # Logout flow validation
│
├── conftest.py               # PyTest fixtures (browser setup/teardown)
├── pytest.ini                # PyTest configuration
└── README.md                 # Project documentation
```


## Test Scenarios Covered
- Valid user login
- Invalid login handling
- Logout flow validation
- Dashboard page load verification

---

## Design Decisions
- **Page Object Model (POM)** used to separate test logic from UI locators
- **BasePage** created to centralize common Selenium actions
- **Explicit waits** used instead of hard sleeps to handle dynamic elements
- **PyTest fixtures** used for browser setup and teardown

---

## How to Run Tests
 Install dependencies

pip install -r requirements.txt

## Scope & Limitations

UI-only automation

No API-based setup or authentication mocking

Designed as a foundational framework

Advanced orchestration using APIs is implemented in a separate project.