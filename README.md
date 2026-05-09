# ⚖️ AI Legal Contract Intelligence Agent

> A Streamlit app for structured contract pre-analysis — built as part of an AI Enablement portfolio.

![Python](https://img.shields.io/badge/python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/streamlit-1.35+-red)
![Status](https://img.shields.io/badge/status-live-brightgreen)
![API Key](https://img.shields.io/badge/API%20Key-not%20required-green)

---

## What it does

Paste any contract or legal text → get a structured pre-analysis instantly:

- **Risk level** — high / medium / low with reasoning
- **Topic classification** — data privacy, termination, liability, remote work, etc.
- **Critical clauses** — flagged passages requiring attention
- **Missing information** — gaps that prevent a clean legal assessment
- **Alternative phrasing** — concrete rewrite suggestions
- **HR/Legal checklist** — interactive sign-off items before approval
- **JSON export** — download the full analysis as a file

---

## Quickstart

```bash
# 1. Clone the repo
git clone https://github.com/Jacqueline-AI-bot/ai-legal-contract-agent.git
cd ai-legal-contract-agent

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) — no API key required.

---

## Built-in example contracts

Four pre-loaded scenarios to demo the agent immediately:

| Scenario | Risk level | Key issue |
|---|---|---|
| Befristeter Arbeitsvertrag | 🔴 Hoch | Missing justification clause (TzBfG) |
| Remote Work Zusatzvereinbarung | 🔴 Hoch | Unilateral revocation, 12h availability |
| NDA | 🔴 Hoch | No exceptions, unlimited duration |
| Freelancer-Rahmenvertrag | 🔴 Hoch | Scheinselbstständigkeit risk |

---

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Language | Python 3.10+ |
| Analysis engine | Structured mock analysis with realistic legal output |
| Export | JSON download |

---

## Project structure

```
ai-legal-contract-agent/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies (streamlit only)
└── README.md           # This file
```

---

## Guardrails

- No binding legal advice
- Every output includes a mandatory disclaimer
- Human legal review required before any contract approval

---

## Author

**Jacqueline Ahmed** · AI Enablement Portfolio · Berlin  
[GitHub](https://github.com/Jacqueline-AI-bot)

---

## Deutsch (Kurzfassung)

Streamlit-App zur strukturierten Vertragsvoranalyse. Vertragstext einfügen oder Beispiel auswählen → sofortige Ausgabe mit Risikolevel, kritischen Klauseln, Alternativformulierungen, HR-/Legal-Checkliste und JSON-Export. Kein API Key erforderlich. Kein Ersatz für Rechtsberatung.
