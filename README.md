# AI-Powered SDET Framework using Playwright & Gemini

## Project Overview

This project demonstrates how Artificial Intelligence can enhance software testing by combining Playwright automation with Large Language Models (LLMs).

The framework combines Playwright-based UI/API automation with Gemini AI to automate regression test case generation and AI-assisted failure analysis.

Key capabilities include:

- AI-generated regression test cases
- Automated failure analysis using Gemini AI
- Root cause identification and suggested fixes

This project was developed as part of the TestMu AI SDET-1 assignment.

---

# Features

## Test Automation

- Playwright + Python
- Pytest Framework
- Page Object Model (POM)
- UI Automation
- REST API Testing
- HTML Reports
- Screenshots on Failure

---

## AI Capabilities

### AI Test Case Generator

Automatically generates structured regression test cases from prompt templates for:

- Login Module
- Dashboard Module
- REST API Module

Output format:

- JSON

---

### Autonomous Failure Explainer

Whenever a Playwright test fails, the framework automatically:

- Captures stack trace
- Captures current URL
- Captures HTML snapshot
- Captures screenshot
- Sends execution context to Gemini AI

Gemini generates:

- Root Cause
- Failure Summary
- Possible Reasons
- Suggested Fix
- Confidence Score

---

# Project Structure

```text
TestMu/
│
├── ai/
│   ├── llm_client.py
│   ├── testcase_generator.py
│   └── failure_explainer.py
│
├── generated_tests/
│
├── pages/
│
├── prompts/
│
├── reports/
│
├── screenshots/
│
├── tests/
│
├── utils/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
└── AI_USAGE.md
```

---

# AI Workflow

```
Prompt Template
       │
       ▼
Gemini AI
       │
       ▼
Structured Regression Test Cases
       │
       ▼
JSON Output
```

---

### Failure Analysis Workflow

```
Playwright Test
        │
        ▼
Test Failure
        │
        ▼
Collect Evidence
 • Stack Trace
 • URL
 • HTML Snapshot
 • Screenshot
        │
        ▼
Gemini AI
        │
        ▼
AI Failure Report (.md)
```

---

# AI Architecture

The project separates AI functionality into dedicated modules:

- llm_client.py
  Handles communication with Gemini.

- testcase_generator.py
  Generates structured regression test cases.

- failure_explainer.py
  Produces AI-assisted root cause analysis for failed tests.

This separation keeps the framework modular and allows the LLM provider to be replaced with minimal code changes.


## AI Usage

A detailed log of AI usage, prompts, and implementation decisions is available in:

AI_USAGE.md


## Configure Environment

Create a `.env` file with your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run UI Tests

```bash
pytest tests/ui
```

---

## Run API Tests

```bash
pytest tests/api
```

---

## Generate AI Test Cases

```bash
python ai/testcase_generator.py
```

---

# Sample Outputs

Generated Artifacts

HTML execution report
AI_Failure_Report.md
Login, Dashboard and API test cases (JSON)
Failure screenshots

---

# Technologies

- Python
- Playwright
- Pytest
- Google Gemini 2.5 Flash
- Google Generative AI SDK

---

# Future Enhancements

- Self-Healing Locator Agent
- Flaky Test Classifier
- AI Test Maintenance
- AI Test Prioritization
- CI/CD Integration