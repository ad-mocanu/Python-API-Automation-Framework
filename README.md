# Python API Automation Framework

## Project Overview

A Python-based API test automation framework built with pytest and requests.

The project demonstrates API testing practices, reusable validation functions, test data management, logging, and automated HTML reporting.

## Technologies & Tools

- Python 3
- pytest
- Requests
- pytest-html
- JSON
- Logging

## Project Features

- API testing using GET and POST requests
- Positive and negative test scenarios
- HTTP status code validation
- JSON response structure validation
- Reusable assertion functions
- Test data management using external JSON files
- Pytest fixtures
- Centralized logging
- HTML test execution reports

## Installation

Clone the repository:

```bash
git clone https://github.com/ad-mocanu/Python-API-Automation-Framework.git
```

Navigate to the project directory:

```bash
cd Python-API-Automation-Framework
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Test Execution

Run all tests:

```bash
pytest -v
```

## Test Reporting

HTML reports are generated using pytest-html.

Create the reports directory:

```bash
mkdir reports
```

Generate the HTML report:

```bash
pytest --html=reports/report.html --self-contained-html
```

## Project Structure

```text
Python API Automation Framework/
├── api/
│   └── users_api.py
├── config/
│   ├── config.py
│   └── logging_config.py
├── tests/
│   ├── conftest.py
│   ├── test_users_get.py
│   ├── test_users_negative.py
│   └── test_users_post.py
├── test_data/
│   └── users.json
├── utils/
│   ├── assertions.py
│   └── data_loader.py
├── .gitignore
├── pytest.ini
├── README.md
└── requirements.txt
```

## Author

QA Automation Portfolio Project