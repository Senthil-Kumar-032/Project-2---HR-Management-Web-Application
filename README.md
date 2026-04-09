# Automation Testing of HR Management Web Application

## Project Title

Automated Testing of OrangeHRM Web Application

## Application URL

https://opensource-demo.orangehrmlive.com

---

## Project Objective

The objective of this project is to automate the testing of the OrangeHRM web application by simulating real user actions such as login, menu navigation, user creation, leave assignment, and claim request.

The goal is to ensure that all core functionalities of the application work as expected and provide reliable results.

---

## Scope

This automation project covers:

* Login functionality with valid and invalid credentials
* UI validation of login page elements
* Navigation and menu validation
* User creation and verification
* Forgot password functionality
* Leave assignment process
* Claim request process

The tests simulate real-world scenarios and ensure the system behaves correctly under different conditions.

---

## Technologies Used

* Programming Language: Python
* Automation Tool: Selenium WebDriver
* Test Framework: Pytest
* Design Pattern: Page Object Model (POM)
* Driver Management: WebDriver Manager
* Test Data: Excel (Data-driven testing)

---

## Project Structure

```bash
PythonProject12/
│
├── data/                 # Test data (Excel)
├── pages/                # Page Object classes
├── tests/                # Test cases
├── utils/                # Utility functions
├── conftest.py           # Pytest fixture setup
├── pytest.ini            # Pytest configuration
└── README.md             # Project documentation
```

---

## Test Cases Covered

### TC1 - Data Driven Login

* Validate login with multiple credentials from Excel
* Verify both valid and invalid scenarios
* Perform logout after successful login

### TC2 - Verify Home URL

* Ensure application URL loads successfully

### TC3 - Login Fields Validation

* Check visibility and usability of username and password fields

### TC4 - Menu Validation

* Verify visibility and accessibility of all main menu items

### TC5 - Create User

* Add a new user in Admin module
* Validate successful creation

### TC6 - Verify User

* Check if newly created user appears in the system

### TC7 - Forgot Password

* Validate reset password functionality

### TC8 - My Info Menu

* Verify submenu items under "My Info"

### TC9 - Assign Leave

* Assign leave to employee
* Validate success message

### TC10 - Claim Request

* Create a claim request
* Validate successful submission

---

## How to Run the Project

### Step 1: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run tests

```bash
pytest -v
```

### Step 3: Generate report

```bash
pytest --html=reports/report.html
```

---

## Test Reporting

* Test execution results are generated using pytest-html
* Reports include pass/fail status and execution details

---

## Exception Handling

* Try-except blocks are used to handle unexpected UI behaviors
* Optional popups (like confirmation dialogs) are handled safely
* Explicit waits ensure synchronization with UI elements

---

## OOP and Design Principles

* Page Object Model is implemented for better code organization
* Reusable methods are created for common actions
* Clear separation between test logic and UI interactions

---

## Best Practices Followed

* Clean and readable code structure
* Reusable helper functions
* Proper naming conventions
* Explicit waits instead of hard waits
* Modular test design

---

## Conclusion

This project successfully automates key functionalities of the OrangeHRM application using Selenium and Pytest. It ensures reliability, maintainability, and scalability of test cases while following industry-standard practices.

---