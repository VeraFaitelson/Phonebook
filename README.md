# Phonebook UI Test Automation Framework

Automated end-to-end UI tests for the [Phonebook](https://telranedu.pages.dev) web application built with **Python**, **Pytest**, and **Selenium WebDriver**.

## Tech Stack & Features
- **Architecture:** Page Object Model (POM) with a shared `BasePage` wrapper
- **Test Framework:** Pytest (custom fixtures, `@pytest.mark.parametrize`, `xfail` markers)
- **Test Data:** Data classes (`@dataclass`) & dynamic data generation via `Faker`
- **Logging:** Dual logging (`FileHandler` for full `DEBUG` logs + `StreamHandler` for `INFO` console output) with password masking
- **Security:** Credentials managed via environment variables (`.env`)

## Project Structure
```text
├── data/               # Parameterized negative test data sets
├── models/             # Data models (User, Contact)
├── pages/              # Page Object classes (BasePage, LoginPage, ContactPage, etc.)
├── tests/              # Pytest test suites (registration, login, add/edit/delete contact)
├── utils/              # Logger configuration and test data generators
├── conftest.py         # Pytest fixtures (WebDriver setup & authentication)
├── .env.example        # Environment variables template
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd Phonebook
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Copy `.env.example` to `.env` and fill in your test account credentials:
   ```bash
   cp .env.example .env
   ```

## Running Tests

- **Run all tests:**
  ```bash
  pytest
  ```

- **Run a specific test file:**
  ```bash
  pytest tests/test_add_contact.py
  ```

- **View detailed execution logs:**
  After running tests, full `DEBUG` logs are saved to `test.log` in the project root.
