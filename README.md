# Test Automation Project

This project contains automated tests using Pytest and Playwright.

## Setup

1. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

2. Install the Playwright browsers:
   ```bash
   playwright install
   ```
   Or specifically for Firefox:
   ```bash
   playwright install firefox
   ```

## Running Tests

### Default (Chromium)
To run the tests using the default browser (Chromium):
```bash
pytest
```

### Firefox
To run the tests using Firefox:
```bash
pytest --browser firefox
```

### WebKit (Safari)
To run the tests using WebKit:
```bash
pytest --browser webkit
```

### Headed Mode
To run tests in headed mode (browser visible):
```bash
pytest --headed
```
(Note: `pytest.ini` is currently configured to run in headed mode by default)

## Reports
An HTML report is generated after the test run at `report.html`.