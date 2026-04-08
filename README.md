# Playwright Python Assignment

This repository contains UI and API automation scripts using Python Playwright, pytest, and the Page Object Model (POM) pattern.

## Setup & Execution

### 1. Create a virtual environment and install dependencies
```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

### 2. Configure Credentials
Edit the `.env` file and set your credentials and BASE_URL to your Automation Anywhere Community Control Room URL.

### 3. Running Tests
Run all tests horizontally in headed mode (configured in pytest.ini):
```bash
pytest
```
Run a specific use case:
```bash
pytest tests/usecase1/
```
If you still face manual login bot challenges (UM1110), you can configure the tests to halt using `page.pause()` within the test script so you can log in manually!
