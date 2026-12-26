# SecureX

**AI-powered vulnerability management for identifying, prioritizing, and understanding software vulnerabilities.**

SecureX combines Trivy vulnerability scanning with an interactive Streamlit dashboard and AI-assisted security analysis powered by Groq.

<p align="center">
  <img src="img.png" alt="SecureX vulnerability management dashboard" width="100%" />
</p>

## Features

- **Vulnerability Scanning** – Scan filesystems using Trivy.
- **Security Overview** – Track total findings and severity levels.
- **Findings Dashboard** – View CVEs, affected packages, and fixed versions.
- **AI Security Analysis** – Get vulnerability explanations, impact assessments, and remediation guidance.
- **CI Security Checks** – Automate security scans using GitHub Actions.

## Tech Stack

- Python
- Streamlit
- Trivy
- Groq API
- GitHub Actions
- python-dotenv

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/rutuja2005byte/SecureX.git
cd SecureX
```

### 2. Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_supported_model_id
```

Never commit API keys or secrets.

### 5. Generate vulnerability report

Install Trivy and run:

```bash
trivy fs --scanners vuln --format json --output report.json .
```

### 6. Run the application

```bash
streamlit run app.py
```

## GitHub Actions

SecureX uses GitHub Actions to automate Trivy vulnerability scanning on:

- Push events
- Pull requests
- Manual workflow dispatch

The pipeline checks for HIGH and CRITICAL vulnerabilities.

## Project Structure

```text
SecureX/
├── .github/
│   └── workflows/
│       └── security-scan.yml
├── app.py
├── img.png
├── requirements.txt
└── README.md
```
