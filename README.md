# The OpenAI Python API: A Practical Field Guide for AI Engineers

![Python](https://img.shields.io/badge/Python-3.11%2B-123047?style=flat-square&logo=python&logoColor=white)
![OpenAI SDK](https://img.shields.io/badge/OpenAI%20SDK-1.66%2B-145A59?style=flat-square)
![Handbook](https://img.shields.io/badge/Format-Published%20PDF%20Book-D6B56F?style=flat-square)
![Chapters](https://img.shields.io/badge/Chapters-9%20Illustrated%20Guides-267F78?style=flat-square)

**Author:** Dr. Soe Htet Aung, Ph.D.

A visually illustrated, technically audited handbook covering the official OpenAI Python client—from secure API key configuration and the Responses API to multimodal inputs, real-time token streaming, strict JSON schemas, external tool calling, and production retry resilience.

---

## What Is Inside

- **`docs/OpenAI_Python_API_Handbook.pdf`** — Complete published-style A4 PDF book featuring all nine original infographic figures, custom vector architecture diagrams, audited Python 3.11+ code listings, comparison tables, and a quick-reference appendix.
- **`figures/`** — High-resolution visual reference cards for Chapters 1–9.
- **`examples/`** — Ten standalone, runnable Python scripts corresponding to every chapter (including a live Streamlit streaming demo).
- **`.env.example`, `.gitignore`, `requirements.txt`** — Ready-to-use project scaffolding designed to keep API credentials out of version control.

---

## Repository Structure

```text
openai-python-api-handbook/
├── README.md
├── .env.example
├── .gitignore
├── requirements.txt
├── docs/
│   └── OpenAI_Python_API_Handbook.pdf
├── figures/
│   ├── ch01_openai_python_api.jpg
│   ├── ch02_api_keys_env_vars.jpg
│   ├── ch03_responses_api.jpg
│   ├── ch04_models_and_input.jpg
│   ├── ch05_multimodal_input.jpg
│   ├── ch06_streaming_api.jpg
│   ├── ch07_structured_outputs.jpg
│   ├── ch08_tools_function_calling.jpg
│   └── ch09_errors_retries_limits.jpg
└── examples/
    ├── ch01_quickstart.py
    ├── ch02_api_keys_env_vars.py
    ├── ch03_responses_api.py
    ├── ch04_models_and_input.py
    ├── ch05_multimodal_input.py
    ├── ch06_streaming_api.py
    ├── ch06_streaming_streamlit.py
    ├── ch07_structured_outputs.py
    ├── ch08_tools_function_calling.py
    └── ch09_errors_retries.py
```

---

## Chapters Overview

| Chapter | Topic | Infographic | Runnable Script |
| :--- | :--- | :--- | :--- |
| **01** | OpenAI Python API Quickstart | `figures/ch01_openai_python_api.jpg` | `examples/ch01_quickstart.py` |
| **02** | API Keys & Environment Variables | `figures/ch02_api_keys_env_vars.jpg` | `examples/ch02_api_keys_env_vars.py` |
| **03** | OpenAI Responses API | `figures/ch03_responses_api.jpg` | `examples/ch03_responses_api.py` |
| **04** | Models & Effective Inputs | `figures/ch04_models_and_input.jpg` | `examples/ch04_models_and_input.py` |
| **05** | Multimodal Input Workflows | `figures/ch05_multimodal_input.jpg` | `examples/ch05_multimodal_input.py` |
| **06** | Real-Time Streaming API | `figures/ch06_streaming_api.jpg` | `examples/ch06_streaming_api.py`, `examples/ch06_streaming_streamlit.py` |
| **07** | Structured Outputs & JSON Schema | `figures/ch07_structured_outputs.jpg` | `examples/ch07_structured_outputs.py` |
| **08** | Tools & Function Calling | `figures/ch08_tools_function_calling.jpg` | `examples/ch08_tools_function_calling.py` |
| **09** | Errors, Retries & Rate Limits | `figures/ch09_errors_retries_limits.jpg` | `examples/ch09_errors_retries.py` |

---

## Quick Start

### 1. Clone the repository and create a virtual environment

```bash
git clone https://github.com/<your-username>/openai-python-api-handbook.git
cd openai-python-api-handbook
python -m venv .venv
```

Activate the environment:

- **macOS / Linux:** `source .venv/bin/activate`
- **Windows (Command Prompt):** `.venv\Scripts\activate.bat`
- **Windows (PowerShell):** `.venv\Scripts\Activate.ps1`

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure your API key safely

Copy `.env.example` to `.env` and insert your secret key generated from [platform.openai.com/api-keys](https://platform.openai.com/api-keys):

```bash
cp .env.example .env
```

> **Security Note:** `.env` is listed in `.gitignore`. Never commit, screenshot, or publish your `OPENAI_API_KEY` in a public repository.

### 4. Run an example

```bash
python examples/ch01_quickstart.py
```

For the optional Streamlit streaming interface:

```bash
streamlit run examples/ch06_streaming_streamlit.py
```

---

## Technical Audit Notes

All Python scripts in `examples/` and the PDF handbook have been audited for Python 3.11+ syntax and modern OpenAI SDK conventions, correcting minor typographical errors present in the original reference infographics:

- **Responses API JSON formatting (Chapter 3):** Uses `text={"format": {"type": "json_object"}}` (whereas `response_format` applies to `chat.completions.create()`).
- **Multimodal & PDF inputs (Chapters 4–5):** Encodes local images and PDF files as base64 data URLs (`image_url` and `file_data`) required by the current SDK.
- **Streamlit streaming UI (Chapter 6):** Fixes `placehobder` → `placeholder`.
- **Structured Outputs JSON (Chapter 7):** Adds `"additionalProperties": False` for `strict: True` schema compliance and fixes `"servte"` → `"service"`.
- **Function Calling (Chapter 8):** Uses Open-Meteo's geocoding step to resolve city names into coordinates before requesting forecast telemetry.
- **Error Handling & Retries (Chapter 9):** Fixes `"Invalad"` → `"Invalid"`, `gfter` → `after`, and `wait_time$s` → `{wait_time:.0f}s`.

---

## Usage & Monitoring

Track request-per-minute (RPM) limits, token-per-minute (TPM) consumption, and billing thresholds directly at [platform.openai.com/usage](https://platform.openai.com/usage).
