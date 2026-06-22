# AI Resume Analyzer API Automation

## Overview

API automation framework developed using **Python**, **Pytest**, and **Requests** for testing the AI Resume Analyzer application.

The framework covers:

* User Registration API
* Login API
* Resume Analysis API
* Positive & Negative Scenarios
* Fixtures
* Parametrization
* HTML Reporting
* Parallel Execution Support

---

## Tech Stack

* Python 3.x
* Pytest
* Requests
* Pytest HTML
* Pytest Xdist

---

## Project Structure

```text
api_automation/
│
├── tests/
│   ├── test_signup.py
│   ├── test_login.py
│   └── test_analyzer.py
│
├── test_data/
│   ├── sample_resume.docx
│   ├── shahid_res.pdf
│   └── sample_upload_test.txt
│
├── conftest.py
├── config.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## Test Coverage

### Signup API

* Valid Registration
* Registration Without Email
* Registration Without Password
* Duplicate Registration

### Login API

* Valid Login
* Invalid Email
* Invalid Password
* Empty Credentials

### Resume Analysis API

* Valid DOCX Upload
* No Token
* Invalid Token
* Empty Token
* Invalid File Upload
* Multiple File Upload
* Response Schema Validation

---

## Installation

Clone the repository:

```bash
git clone <repository_url>
cd api_automation
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Execute Tests

Run all tests:

```bash
pytest
```

Run a specific test file:

```bash
pytest tests/test_login.py
```

Run a specific test:

```bash
pytest tests/test_login.py::test_valid_login
```

---

## Generate HTML Report

HTML reports are generated automatically via `pytest.ini`.

Run:

```bash
pytest
```

Report location:

```text
reports/report.html
```

Open the report in any browser.

---

## Parallel Execution

Install xdist:

```bash
pip install pytest-xdist
```

Execute tests in parallel:

```bash
pytest -n 4
```

---

## Fixtures Used

### unique_user

Generates a unique user for registration.

### auth_token

Registers a user and returns an authentication token.

### auth_headers

Returns authorization headers.

### job_description

Provides sample job description data.

---

## Parametrization Used

### Login API

* Invalid Email
* Invalid Password
* Empty Credentials

### Analyze API

* Missing Token
* Empty Token
* Invalid Token

### Signup API

* Missing Email
* Missing Password
* Empty Payload

