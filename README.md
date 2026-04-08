# 🤖 Automation Anywhere - A360 Web Automation Suite
[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Playwright](https://img.shields.io/badge/Playwright-Library-green.svg)](https://playwright.dev/python/)
[![Pytest](https://img.shields.io/badge/tested%20with-pytest-yellow.svg)](https://docs.pytest.org/en/stable/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A robust, enterprise-grade automation framework built with **Python**, **Playwright**, and **Pytest** to automate complex workflows on the **Automation Anywhere A360 Community Edition** Control Room.

---

## 🌟 Project Overview
This project demonstrates advanced UI and API automation capabilities for three distinct enterprise use cases. It follows the **Page Object Model (POM)** design pattern to ensure maintainability, scalability, and high-fidelity interaction with dynamic SPA (Single Page Application) elements.

### 🏗️ Architecture & Features
- **Design Pattern**: Page Object Model (POM) for clean separation of concerns.
- **Bot Evasion**: Human-like interaction strategies (sequential typing, micro-delays).
- **Resilient Locators**: Multi-fallback locator chains using ARIA roles, labels, and specialized character handling (e.g., Unicode ellipsis `…`).
- **Dynamic Stability**: Explicit wait strategies and forced interactions to handle asynchronous modal rendering.

---

## 🎯 Use Cases Implemented

### 📦 UC1: Task Bot Creation & Logic
- **Objective**: Automate the creation of a new Task Bot.
- **Workflow**: 
  - Navigate to the **Automation** dashboard.
  - Trigger the `Create Task Bot` modal.
  - Configure bot metadata (Name, Description).
  - Interact with the **Actions Panel** to search for "Message Box".
  - Add the action via **double-click** and verify properties orchestration in the right panel.
  - Save and confirm successful deployment.

### 📝 UC2: Dynamic Form Builder
- **Objective**: Automate the structural building of a Web Form.
- **Workflow**:
  - Navigate to the **Form Builder** module.
  - Implement a manual **Drag-and-Drop** sequence via mouse choreography.
  - Place `Textbox` and `File Upload` elements onto the canvas.
  - Validate UI interactions for each element in the properties panel.
  - Perform test data entry and file attachment verification.

### 🧠 UC3: Learning Instance Management (UI & API)
- **Objective**: Validate the AI-driven Learning Instance lifecycle.
- **Workflow (UI)**: Navigate to the AI/Document Automation tab and automate the full creation flow.
- **Workflow (API)**: Perform RESTful validation of Learning Instances using Playwright's `request` context, including authentication handshake and status code verification.

---

## 🚀 Quick Start

### 1️⃣ Installation
```powershell
# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browser engines
playwright install chromium
```

### 2️⃣ Configuration
Create a `.env` file in the root directory (already included in `.gitignore`):
```env
BASE_URL="https://community.cloud.automationanywhere.digital/"
AA_USERNAME="your_username"
AA_PASSWORD="your_password"
```

### 3️⃣ Execution
```bash
# Run the full test suite with HTML report
pytest --html=report.html --self-contained-html -v

# Run a specific Use Case
pytest tests/usecase1/test_taskbot.py
```

---

## 📂 Project Structure
```text
├── pages/                  # Page Object Models (Locators & Interactions)
│   ├── base_page.py        # Generic interaction helpers
│   ├── automation_page.py  # Dashboard & Navigation logic
│   ├── task_bot_page.py    # UC1 specifics
│   └── form_builder_page.py# UC2 specifics
├── tests/                  # Test Suites
│   ├── usecase1/           # Task Bot tests
│   ├── usecase2/           # Form Builder tests
│   └── usecase3/           # Learning Instance (UI & API)
├── fixtures/               # Test data and upload samples
├── pytest.ini              # Framework configuration
└── requirements.txt        # Project dependencies
```

---

## 🛠️ Troubleshooting
- **Strict Mode Violations**: If multiple elements are found, the framework uses specific attribute filtering (e.g., `name="name"`) to isolate the correct target.
- **Canvas Not Visible**: Increased timeouts and `networkidle` state waits are implemented to handle slow A360 page transitions.
- **Manual CAPTCHA**: If the Control Room triggers a manual CAPTCHA, the headers are configured to respect manual intervention during the login flow.

---
**Developed for the Automation Anywhere Playwright Assignment - Python Edition.**
