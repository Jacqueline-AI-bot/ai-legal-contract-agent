import streamlit as st
import json
import time

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Legal Contract Agent",
    page_icon="⚖️",
    layout="wide",
)

# ── Styling ───────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .risk-hoch    { background:#FCEBEB; border-left:4px solid #E24B4A; padding:12px 16px; border-radius:6px; margin-bottom:12px; }
    .risk-mittel  { background:#FAEEDA; border-left:4px solid #EF9F27; padding:12px 16px; border-radius:6px; margin-bottom:12px; }
    .risk-niedrig { background:#EAF3DE; border-left:4px solid #639922; padding:12px 16px; border-radius:6px; margin-bottom:12px; }
    .badge-hoch    { background:#F7C1C1; color:#791F1F; padding:3px 10px; border-radius:12px; font-size:12px; font-weight:600; }
    .badge-mittel  { background:#FAC775; color:#633806; padding:3px 10px; border-radius:12px; font-size:12px; font-weight:600; }
    .badge-niedrig { background:#C0DD97; color:#27500A; padding:3px 10px; border-radius:12px; font-size:12px; font-weight:600; }
    .disclaimer   { background:#F1EFE8; border:1px solid #D3D1C7; border-radius:6px; padding:10px 14px; font-size:13px; color:#5F5E5A; margin-top:16px; }
    .mock-badge   { background:#EEEDFE; color:#3C3489; border:1px solid #AFA9EC; padding:3px 10px; border-radius:12px; font-size:11px; font-weight:600; }
</style>
""", unsafe_allow_html=True)

# ── Example contracts ─────────────────────────────────────────────────────────
EXAMPLES = {
    "— Beispiel wählen —": "",
    "Befristeter Arbeitsvertrag": """Arbeitsvertrag (befristet)

Zwischen der Muster GmbH, Musterstraße 1, 10115 Berlin und Herrn Max Mustermann.

§1 Tätigkeit
Der Arbeitnehmer wird ab 01.06.2025 als Projektmanager eingestellt.

§2 Befristung
Das Arbeitsverhältnis ist befristet. Eine Begründung der Befristung ist nicht angegeben.

§3 Vergütung
Der Arbeitnehmer erhält ein Bruttogehalt von 4.500 € monatlich. Überstunden werden nicht gesondert vergütet.

§4 Arbeitszeit
Die wöchentliche Arbeitszeit beträgt 40 Stunden. Mehrarbeit ist nach Weisung des Arbeitgebers zu leisten.

§5 Kündigung
Während der Befristungszeit ist eine ordentliche Kündigung ausgeschlossen.

§6 Datenschutz
Der Arbeitnehmer ist zur Vertraulichkeit verpflichtet. Details in gesonderter Vereinbarung.""",

    "Remote Work Zusatzvereinbarung": """Remote Work Zusatzvereinbarung zum bestehenden Arbeitsvertrag zwischen Tech AG und Jana Schmidt.

§1 Homeoffice
Die Mitarbeiterin ist berechtigt, ihre Tätigkeit vollständig aus dem Homeoffice zu erbringen.
Der Arbeitgeber behält sich vor, diese Regelung jederzeit und ohne Frist zu widerrufen.

§2 Ausstattung
Die Mitarbeiterin stellt Hardware und Internetanschluss auf eigene Kosten zur Verfügung.

§3 Erreichbarkeit
Die Mitarbeiterin ist an Werktagen von 8–20 Uhr erreichbar zu halten.

§4 Datenschutz
Vertrauliche Unterlagen dürfen nicht außerhalb gesicherter Systeme verarbeitet werden.""",

    "NDA / Vertraulichkeitsvereinbarung": """Geheimhaltungsvereinbarung (NDA)

Zwischen Alpha Solutions GmbH und Beta Consulting UG.

§1 Geheimhaltungspflicht
Die empfangende Partei verpflichtet sich, alle erhaltenen Informationen streng vertraulich zu behandeln.

§2 Ausnahmen
Keine Ausnahmen definiert.

§3 Laufzeit
Die Vereinbarung gilt für unbegrenzte Zeit.

§4 Vertragsstrafe
Bei Verstoß schuldet die empfangende Partei eine Vertragsstrafe in nicht näher definierter Höhe.

§5 Anwendbares Recht
Es gilt deutsches Recht. Gerichtsstand ist nicht geregelt.""",

    "Freelancer-Rahmenvertrag": """Rahmenvertrag Freie Mitarbeit

Zwischen Digital Media GmbH und Lena Freiberger (Freie Mitarbeiterin).

§1 Leistung
Die Freie Mitarbeiterin erbringt auf Abruf Designleistungen für den Auftraggeber.

§2 Vergütung
Der Stundensatz beträgt 75 € netto. Abrechnungsmodalitäten sind nicht geregelt.

§3 Weisungsrecht
Der Auftraggeber kann Anweisungen zu Arbeitszeit und -ort erteilen.

§4 Exklusivität
Die Freie Mitarbeiterin darf keine Konkurrenzaufträge annehmen.

§5 Sozialversicherung
Die Freie Mitarbeiterin ist selbst für ihre sozialversicherungsrechtlichen Pflichten verantwortlich.""",
}

# ── Mock results per example ──────────────────────────────────────────────────
MOCK_RESULTS = {
    "Befristeter Arbeitsvertrag": {
        "fallzusammenfassung": "Es handelt sich um einen befristeten Arbeitsvertrag zwischen der Muster GmbH und einem Projektmanager. Die Befristung ist ohne sachlichen Grund angegeben, was nach TzBfG problematisch sein kann. Mehrere Klauseln sind unvollständig oder fehlen gänzlich.",
        "themenfelder": ["Befristung", "Vergütung", "Arbeitszeit", "Kündigung", "Datenschutz"],
        "risikolevel": "hoch",
        "risikobegründung": "Die fehlende Befristungsbegründung und der Ausschluss ordentlicher Kündigung stellen erhebliche arbeitsrechtliche Risiken dar.",
        "kritische_klauseln": [
            "§2 Befristung ohne sachlichen Grund – Verstoß gegen TzBfG möglich",
            "§3 Überstundenregelung fehlt vollständig – rechtlich angreifbar",
            "§5 Ausschluss ordentlicher Kündigung ohne Kompensationsregelung",
            "§6 Datenschutzverpflichtung ohne konkrete Inhalte – nicht durchsetzbar",
        ],
        "fehlende_informationen": [
            "Befristungsdauer und konkretes Enddatum",
            "Sachlicher Grund der Befristung (§14 TzBfG)",
            "Überstundenvergütung oder Freizeitausgleichsregelung",
            "Urlaubsanspruch",
            "Probezeit und Kündigungsfristen während der Probezeit",
        ],
        "textbausteine": [
            {
                "label": "Befristungsklausel mit Sachgrund",
                "text": "Das Arbeitsverhältnis ist gemäß §14 Abs. 1 TzBfG befristet bis zum [Datum] aufgrund von [sachlicher Grund, z.B. Vertretung / Projektbefristung]."
            },
            {
                "label": "Überstundenregelung",
                "text": "Anfallende Mehrarbeit bis zu [X] Stunden monatlich ist mit dem vereinbarten Gehalt abgegolten. Darüber hinausgehende Überstunden werden als Freizeitausgleich im Verhältnis 1:1 gewährt."
            },
        ],
        "checkliste": [
            "Befristungsgrund rechtlich prüfen (Legal)",
            "Enddatum und Verlängerungsoptionen festlegen (HR)",
            "Überstundenregelung ergänzen (HR + Legal)",
            "Datenschutzvereinbarung als Anlage beifügen (Datenschutzbeauftragter)",
            "Urlaubsanspruch gemäß BUrlG ergänzen (HR)",
        ],
        "naechste_schritte": [
            "Befristungsgrund mit Legal abstimmen",
            "Vollständige Datenschutzvereinbarung als Anlage erstellen",
            "Überstunden- und Urlaubsregelung ergänzen",
            "Überarbeiteten Vertrag durch Rechtsanwalt prüfen lassen",
        ],
    },
    "Remote Work Zusatzvereinbarung": {
        "fallzusammenfassung": "Die Zusatzvereinbarung regelt vollständige Homeoffice-Tätigkeit, enthält jedoch kritische Klauseln zum einseitigen Widerruf und zur Kostentragung durch die Mitarbeiterin. Die Erreichbarkeitspflicht von 8–20 Uhr übersteigt die gesetzliche Regelarbeitszeit erheblich.",
        "themenfelder": ["Remote Work", "Arbeitszeit", "Arbeitsmittel", "Datenschutz", "Widerruf"],
        "risikolevel": "hoch",
        "risikobegründung": "Der unbegründete jederzeitige Widerruf und die 12-stündige Erreichbarkeitspflicht sind arbeitsrechtlich stark angreifbar.",
        "kritische_klauseln": [
            "§1 Jederzeitiger Widerruf ohne Frist und ohne Begründung – AGB-rechtlich unwirksam",
            "§2 Kostentragung für Hardware durch Mitarbeiterin – verstößt gegen §670 BGB analog",
            "§3 Erreichbarkeit 8–20 Uhr entspricht 12 Stunden – überschreitet ArbZG-Grenzen",
        ],
        "fehlende_informationen": [
            "Widerrufsfrist und Begründungspflicht",
            "Kostenerstattungsregelung für Arbeitsmittel",
            "Regelung zur Arbeitszeiterfassung im Homeoffice",
            "Arbeitsschutzpflichten des Arbeitgebers im Homeoffice",
        ],
        "textbausteine": [
            {
                "label": "Widerrufsklausel mit Ankündigungsfrist",
                "text": "Der Arbeitgeber kann die Homeoffice-Regelung mit einer Ankündigungsfrist von [4 Wochen] widerrufen, sofern betriebliche Gründe dies erfordern. Der Widerruf bedarf der Schriftform."
            },
            {
                "label": "Kostenerstattung Arbeitsmittel",
                "text": "Der Arbeitgeber stellt der Mitarbeiterin die erforderlichen Arbeitsmittel (Laptop, Headset) zur Verfügung oder erstattet nachgewiesene Kosten bis zu [X] € monatlich."
            },
        ],
        "checkliste": [
            "Widerrufsklausel auf AGB-Konformität prüfen (Legal)",
            "Kostenerstattung für Arbeitsmittel regeln (HR + Finance)",
            "Erreichbarkeitszeiten auf max. 8h/Tag begrenzen (HR)",
            "Arbeitszeiterfassung im Homeoffice festlegen (HR)",
            "Datenschutz-Folgenabschätzung für Homeoffice (Datenschutzbeauftragter)",
        ],
        "naechste_schritte": [
            "Widerrufsklausel durch Legal überarbeiten lassen",
            "Kostenerstattungsregelung mit Finance abstimmen",
            "Erreichbarkeitszeiten gemäß ArbZG anpassen",
        ],
    },
    "NDA / Vertraulichkeitsvereinbarung": {
        "fallzusammenfassung": "Die Geheimhaltungsvereinbarung enthält keine Ausnahmetatbestände und sieht eine unbegrenzte Laufzeit vor, was international und national rechtlich problematisch ist. Die Vertragsstrafe ist in ihrer Höhe nicht bestimmt und daher nicht durchsetzbar.",
        "themenfelder": ["Vertraulichkeit", "Vertragsstrafe", "Laufzeit", "Gerichtsstand", "Ausnahmen"],
        "risikolevel": "hoch",
        "risikobegründung": "Fehlende Ausnahmetatbestände, unbegrenzte Laufzeit und unbestimmte Vertragsstrafe machen die NDA in wesentlichen Teilen nicht durchsetzbar.",
        "kritische_klauseln": [
            "§2 Keine Ausnahmen definiert – übliche Ausnahmen (öffentlich bekannte Infos, gesetzliche Offenlegungspflichten) fehlen",
            "§3 Unbegrenzte Laufzeit – nach deutschem Recht und EU-Recht problematisch",
            "§4 Vertragsstrafe ohne Betragsdefinition – nicht vollstreckbar",
            "§5 Kein Gerichtsstand definiert – Vollstreckung im Streitfall unklar",
        ],
        "fehlende_informationen": [
            "Gerichtsstand und anwendbares Recht",
            "Konkrete Vertragsstrafenhöhe",
            "Definition vertraulicher Informationen",
            "Standardausnahmen (öffentlich bekannt, eigenständig entwickelt, gesetzliche Pflicht)",
            "Rückgabe- oder Löschpflicht für empfangene Unterlagen",
        ],
        "textbausteine": [
            {
                "label": "Ausnahmetatbestände",
                "text": "Die Geheimhaltungspflicht gilt nicht für Informationen, die (a) zum Zeitpunkt der Offenlegung bereits öffentlich bekannt waren, (b) der empfangenden Partei bereits bekannt waren, (c) von einem Dritten ohne Geheimhaltungspflicht mitgeteilt wurden oder (d) aufgrund gesetzlicher Verpflichtung offenzulegen sind."
            },
            {
                "label": "Laufzeit mit Befristung",
                "text": "Diese Vereinbarung gilt für eine Laufzeit von [3 Jahren] ab Unterzeichnung. Eine Verlängerung bedarf der schriftlichen Zustimmung beider Parteien."
            },
        ],
        "checkliste": [
            "Ausnahmetatbestände ergänzen (Legal)",
            "Laufzeit auf angemessenen Zeitraum begrenzen (Legal)",
            "Vertragsstrafe mit konkretem Betrag definieren (Legal)",
            "Gerichtsstand festlegen (Legal)",
            "Definition vertraulicher Informationen präzisieren (Legal)",
        ],
        "naechste_schritte": [
            "NDA vollständig durch Rechtsanwalt überarbeiten lassen",
            "Gerichtsstand und anwendbares Recht klären",
            "Vertragsstrafenhöhe mit Legal abstimmen",
        ],
    },
    "Freelancer-Rahmenvertrag": {
        "fallzusammenfassung": "Der Rahmenvertrag weist erhebliche Risiken hinsichtlich Scheinselbstständigkeit auf. Das Weisungsrecht des Auftraggebers (§3) sowie die Exklusivitätsklausel (§4) sind klassische Indizien für ein abhängiges Beschäftigungsverhältnis. Eine Nachprüfung durch die Deutsche Rentenversicherung könnte erhebliche Nachzahlungen auslösen.",
        "themenfelder": ["Scheinselbstständigkeit", "Weisungsrecht", "Vergütung", "Exklusivität", "Sozialversicherung"],
        "risikolevel": "hoch",
        "risikobegründung": "Weisungsrecht und Exklusivitätsklausel begründen starke Scheinselbstständigkeitsindizien – hohes Risiko für Sozialversicherungsnachforderungen.",
        "kritische_klauseln": [
            "§3 Weisungsrecht zu Arbeitszeit und -ort – zentrales Scheinselbstständigkeitsmerkmal",
            "§4 Vollständiges Wettbewerbsverbot – schränkt unternehmerische Freiheit unzulässig ein",
            "§2 Fehlende Abrechnungsmodalitäten – keine Rechtssicherheit für beide Seiten",
            "§5 Sozialversicherungspflicht ohne Statusfeststellung – Haftungsrisiko für Auftraggeber",
        ],
        "fehlende_informationen": [
            "Ergebnis einer Statusfeststellung (§7a SGB IV)",
            "Abrechnungsmodalitäten (Zahlungsfrist, Rechnungsstellung)",
            "Haftungsregelung und Gewährleistung",
            "Regelung zur Nutzung von Arbeitsergebnissen / IP",
            "Kündigungsfristen und Beendigungsregelung",
        ],
        "textbausteine": [
            {
                "label": "Selbstständigkeitsklausel",
                "text": "Die Auftragnehmerin ist selbstständige Unternehmerin und in der Gestaltung ihrer Arbeitszeit und ihres Arbeitsortes frei. Es besteht kein Weisungsrecht des Auftraggebers hinsichtlich der Durchführung der vereinbarten Leistungen."
            },
            {
                "label": "Abrechnungsmodalitäten",
                "text": "Die Auftragnehmerin stellt monatlich eine ordnungsgemäße Rechnung. Der Auftraggeber begleicht die Rechnung innerhalb von 14 Werktagen nach Eingang."
            },
        ],
        "checkliste": [
            "Statusfeststellungsverfahren bei DRV prüfen (Legal + HR)",
            "Weisungsrecht aus Vertrag streichen (Legal)",
            "Exklusivitätsklausel auf angemessenes Maß reduzieren (Legal)",
            "Abrechnungsmodalitäten ergänzen (Finance)",
            "IP-Nutzungsrechte klären (Legal)",
        ],
        "naechste_schritte": [
            "Statusfeststellungsverfahren nach §7a SGB IV einleiten",
            "Weisungsrecht und Exklusivität durch Legal überarbeiten",
            "Vollständige Abrechnungs- und Haftungsregelungen ergänzen",
        ],
    },
}

DEFAULT_RESULT = {
    "fallzusammenfassung": "Der eingereichte Text wurde als allgemeiner Vertragstext identifiziert. Eine automatische Kategorienzuordnung war nicht eindeutig möglich. Die Analyse basiert auf den erkannten Klauseln und Strukturmerkmalen.",
    "themenfelder": ["Allgemein", "Vertragsbedingungen", "Rechte & Pflichten"],
    "risikolevel": "mittel",
    "risikobegründung": "Ohne vollständige Vertragsdaten ist eine abschließende Risikobewertung nicht möglich. Mehrere Klauseln sollten durch Legal geprüft werden.",
    "kritische_klauseln": [
        "Unklare oder fehlende Definitionen zentraler Begriffe",
        "Fehlende Regelungen zu Haftung und Gewährleistung",
        "Keine expliziten Kündigungsregelungen erkennbar",
    ],
    "fehlende_informationen": [
        "Vollständige Vertragsparteien mit Anschriften",
        "Laufzeit und Kündigungsfristen",
        "Haftungsbeschränkungen",
        "Gerichtsstand und anwendbares Recht",
    ],
    "textbausteine": [
        {
            "label": "Gerichtsstandsklausel",
            "text": "Gerichtsstand für alle Streitigkeiten aus diesem Vertrag ist [Stadt]. Es gilt deutsches Recht unter Ausschluss des UN-Kaufrechts."
        },
    ],
    "checkliste": [
        "Vollständigkeit der Vertragsparteien prüfen (HR)",
        "Laufzeit und Kündigungsfristen ergänzen (Legal)",
        "Haftungsregelungen klären (Legal)",
        "Datenschutzkonformität prüfen (Datenschutzbeauftragter)",
    ],
    "naechste_schritte": [
        "Vertrag durch Legal vollständig prüfen lassen",
        "Fehlende Klauseln ergänzen",
        "Überarbeitete Version durch beide Parteien unterzeichnen lassen",
    ],
}


def get_mock_result(text: str, example_choice: str) -> dict:
    if example_choice in MOCK_RESULTS:
        return MOCK_RESULTS[example_choice]
    for key in MOCK_RESULTS:
        if key.lower() in text.lower():
            return MOCK_RESULTS[key]
    return DEFAULT_RESULT


def render_risk_banner(level: str, reason: str):
    css_class = f"risk-{level.lower()}"
    badge_class = f"badge-{level.lower()}"
    icon = {"hoch": "🔴", "mittel": "🟡", "niedrig": "🟢"}.get(level.lower(), "⚪")
    st.markdown(
        f'<div class="{css_class}">'
        f'<span class="{badge_class}">{icon} RISIKO: {level.upper()}</span>'
        f'&nbsp;&nbsp;<span style="font-size:14px;">{reason}</span>'
        f'</div>',
        unsafe_allow_html=True,
    )


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚖️ Legal Contract\nIntelligence Agent")
    st.markdown("---")
    st.markdown("""
**Unterstützte Vertragstypen**
- Befristete Arbeitsverträge
- Remote Work Vereinbarungen
- NDAs / Vertraulichkeit
- Freelancer-Verträge
- Allgemeine Verträge
""")
    st.markdown("---")
    st.markdown("**Gebaut von**\nJacqueline Ahmed\nAI Enablement Portfolio · Berlin")
    st.markdown("---")
    st.markdown(
        '<div class="disclaimer">⚠️ Voranalyse-Tool. Kein Ersatz für Rechtsberatung. Alle Ergebnisse sind durch Legal zu prüfen.</div>',
        unsafe_allow_html=True,
    )

# ── Main ──────────────────────────────────────────────────────────────────────
st.title("⚖️ AI Legal Contract Intelligence Agent")
st.caption("Strukturierte Vertragsvoranalyse · AI Enablement Portfolio · Jacqueline Ahmed")
st.markdown("---")

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("📄 Vertragstext")

    example_choice = st.selectbox("Beispiel laden", list(EXAMPLES.keys()))
    if example_choice != "— Beispiel wählen —":
        default_text = EXAMPLES[example_choice]
    else:
        default_text = ""

    contract_text = st.text_area(
        "Vertragstext hier einfügen",
        value=default_text,
        height=420,
        placeholder="Füge deinen Vertragstext hier ein …",
    )

    analyze_btn = st.button("🔍 Vertrag analysieren", type="primary", use_container_width=True)

with col2:
    st.subheader("📊 Analyseergebnis")

    if analyze_btn:
        if not contract_text.strip():
            st.error("Bitte Vertragstext eingeben oder ein Beispiel auswählen.")
        else:
            with st.spinner("Klauseln werden analysiert …"):
                time.sleep(1.8)
                result = get_mock_result(contract_text, example_choice)

            # Risk banner
            render_risk_banner(result["risikolevel"], result["risikobegründung"])

            # Summary
            with st.expander("📋 Fallzusammenfassung", expanded=True):
                st.write(result["fallzusammenfassung"])

            # Topic tags
            with st.expander("🏷️ Themenfelder", expanded=True):
                tags = result["themenfelder"]
                cols = st.columns(min(len(tags), 3))
                for i, tag in enumerate(tags):
                    cols[i % 3].markdown(f"`{tag}`")

            # Critical clauses
            with st.expander("⚠️ Kritische Klauseln", expanded=True):
                for clause in result["kritische_klauseln"]:
                    st.markdown(f"🔸 {clause}")

            # Missing info
            with st.expander("❓ Fehlende Informationen"):
                for item in result["fehlende_informationen"]:
                    st.markdown(f"• {item}")

            # Text suggestions
            with st.expander("✏️ Empfohlene Textbausteine"):
                for block in result["textbausteine"]:
                    st.markdown(f"**{block['label']}**")
                    st.info(block["text"])

            # Checklist
            with st.expander("✅ HR-/Legal-Checkliste"):
                for item in result["checkliste"]:
                    st.checkbox(item, key=item)

            # Next steps
            with st.expander("➡️ Nächste Schritte"):
                for step in result["naechste_schritte"]:
                    st.markdown(f"→ {step}")

            # JSON download
            st.download_button(
                "⬇️ Analyse als JSON speichern",
                data=json.dumps(result, ensure_ascii=False, indent=2),
                file_name="vertragsanalyse.json",
                mime="application/json",
                use_container_width=True,
            )

            st.markdown(
                '<div class="disclaimer">⚠️ Diese Analyse ist eine KI-gestützte Voranalyse und ersetzt keine qualifizierte Rechtsberatung. Vor finaler Freigabe ist eine Prüfung durch Legal erforderlich.</div>',
                unsafe_allow_html=True,
            )
    else:
        st.info("👈 Beispiel auswählen oder Vertragstext einfügen, dann **Vertrag analysieren** klicken.")
