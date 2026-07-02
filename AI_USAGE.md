# AI Usage Log

## Objective

This project demonstrates how Large Language Models (LLMs) can improve software testing by generating test cases and autonomously analyzing failed test executions.

---

## AI Tool Used

**Google Gemini 2.5 Flash**

Purpose:
- Regression test generation
- Failure analysis
- Root cause identification
- Suggested fixes

---

## AI Features Implemented

### 1. Test Case Generator

Input:
Prompt describing a software module.

Output:
Structured regression test cases in JSON.

Modules:

- Login
- Dashboard
- REST API

---

### 2. Autonomous Failure Explainer

When a Playwright test fails, the framework automatically:

- Collects stack trace
- Captures current URL
- Captures HTML snapshot
- Captures screenshot
- Sends context to Gemini

Gemini generates:

- Root Cause
- Failure Summary
- Possible Reasons
- Suggested Fix
- Confidence Score

---

## Prompt Engineering

Separate prompt templates are maintained under:

prompts/

This keeps prompts reusable and maintainable.

---

## Human Validation

AI-generated outputs were reviewed before being committed.

Generated test cases and failure analyses are intended to assist QA engineers rather than replace human verification.