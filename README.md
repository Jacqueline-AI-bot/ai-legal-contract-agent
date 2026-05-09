## Demo Video

https://github.com/user-attachments/assets/b4febb8a-5002-4afd-b538-33164a8c05aa

# ⚖️ AI Legal Contract Intelligence Agent

> KI-gestützter MVP zur strukturierten Voranalyse von Vertrags- und Rechtstexten — entwickelt als Teil eines AI Enablement & Workflow Prototyping Portfolios.

![Python](https://img.shields.io/badge/python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/streamlit-1.35+-red)
![Status](https://img.shields.io/badge/status-live-brightgreen)
![AI Workflow](https://img.shields.io/badge/focus-AI%20Enablement-black)

---

## Überblick

Dieses MVP demonstriert, wie KI dokumentenbasierte Prozesse im HR- und Legal-Umfeld unterstützen kann.

Vertrags- oder Rechtstext einfügen → strukturierte Voranalyse in wenigen Sekunden.

Die Anwendung unterstützt dabei:
- Risiken früh sichtbar zu machen
- kritische Klauseln hervorzuheben
- fehlende Informationen zu identifizieren
- interne Prüfprozesse zu strukturieren
- standardisierte Vertragsworkflows zu beschleunigen

Der Fokus liegt bewusst nicht auf vollautomatisierter Rechtsbewertung, sondern auf operativer Entlastung, Strukturierung und AI-gestütztem Workflow Enablement.

---

## Funktionen

- Risikobewertung (hoch / mittel / niedrig)
- Themenklassifizierung
- Erkennung kritischer Klauseln
- Identifikation fehlender Informationen
- alternative Formulierungsvorschläge
- HR-/Legal-Checklisten
- strukturierte Vertragsentwürfe
- JSON-Export

---

## Beispiel-Szenarien

| Szenario | Risikolevel | Beispiel |
|---|---|---|
| Befristeter Arbeitsvertrag | 🔴 Hoch | fehlende Sachgrundprüfung |
| Remote Work Zusatzvereinbarung | 🔴 Hoch | problematische Erreichbarkeit |
| NDA | 🔴 Hoch | fehlende Ausnahmeregelungen |
| Freelancer-Rahmenvertrag | 🔴 Hoch | Risiko Scheinselbstständigkeit |

---

## Tech Stack

| Bereich | Technologie |
|---|---|
| Frontend | Streamlit |
| Sprache | Python 3.10+ |
| Workflow-Logik | strukturierte KI-Auswertung |
| Export | JSON |

---

## Projektstruktur

```bash
ai-legal-contract-agent/
├── app.py
├── requirements.txt
└── README.md
