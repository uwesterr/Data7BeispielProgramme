# KI in Unternehmensprozessen: Taxonomie, Methoden, Implementierung und Lehreinsatz

## Executive Summary

Künstliche Intelligenz wird in Unternehmen inzwischen breit eingesetzt – sowohl in „klassischen“ datengetriebenen Bereichen (z. B. Prognosen, Betrugserkennung, Qualitätsprüfung) als auch als generative Assistenz (z. B. Wissenssuche, Textentwürfe, Ticket-Triage, Copilots). In Deutschland beschäftigt sich laut entity["organization","Bitkom","german digital association"] erstmals mehr als die Hälfte der Unternehmen (57 %) mit KI; 20 % nutzen sie bereits, weitere 37 % planen oder diskutieren den Einsatz. citeturn9view0 Global berichten Unternehmensumfragen zudem eine steigende Nutzung von KI in Geschäftsfunktionen sowie zunehmende Experimente/Skalierung „agentischer“ Systeme (mehrschrittige, handlungsfähige Workflows). citeturn4search6

Der betriebswirtschaftliche Hebel entsteht nicht primär durch das „beste Modell“, sondern durch **prozessintegrierte Systeme**: Datenflüsse, Rollen, Kontrollen, menschliche Aufsicht, Monitoring, Change-Management und Compliance bestimmen den ROI. Forschung zur Integration von GenAI in Business Process Management (BPM) zeigt, dass GenAI u. a. für Workflow-Automatisierung, Prozessanalyse/Process Mining und Optimierung genutzt wird, während erklärbare Ergebnisse, Vertrauen und Integration in bestehende BPM-Umgebungen zentrale Hürden bleiben. citeturn11view0

Regulatorisch ist (Stand 2026) die EU-Rahmenlage für Unternehmen besonders durch den **EU AI Act** geprägt: verbotene Praktiken (u. a. Emotionserkennung am Arbeitsplatz und in Bildung) und risikobasierte Pflichten für Hochrisiko-Systeme werden schrittweise wirksam; wesentliche Pflichten für Annex‑III‑Hochrisikosysteme sowie Transparenzpflichten gelten ab 2. August 2026, weitere Pflichten (u. a. für bestimmte produktintegrierte Systeme) ab 2. August 2027. citeturn10view1turn5search2 Zusätzlich bleiben Datenschutz (z. B. Art. 22 DSGVO zu ausschließlich automatisierten Entscheidungen) und Mitbestimmung (z. B. § 87 Abs. 1 Nr. 6 BetrVG bei überwachungsgeeigneten Systemen) praktisch entscheidend. citeturn5search1turn5search0

## Lernziele und didaktische Einordnung

Dieses Skript ist für eine Lehrveranstaltung (Bachelor/Master, Wirtschaftsinformatik/Industrial Engineering/Data Science) ausgelegt. Nach der Einheit sollen Studierende:

- Unternehmensprozesse in einer belastbaren Taxonomie strukturieren und **AI‑fähige Subprozesse** identifizieren (Signal, Entscheidung, Handlung, Kontrolle).
- KI‑Techniken (ML, NLP, CV, RPA, GenAI, RL, Knowledge Graphs, Anomalieerkennung, Process Mining) **zielgerichtet auf Prozessprobleme** abbilden und Tool‑Stacks plausibel wählen. citeturn11view0turn4search13turn4search8
- Für einen ausgewählten Prozess eine **Umsetzungsskizze** erstellen: Datenanforderungen, Schritte, KPIs, Risiken/Mitigations, Governance, Betrieb (MLOps/LLMOps/AIOps).
- Rechtliche/ethische Leitplanken anwenden: **Risikoklassifizierung nach AI Act**, Transparenzpflichten, Datenschutz- und Mitbestimmungsaspekte. citeturn10view1turn5search1turn5search0
- Reale Fallstudien kritisch analysieren und Transfer auf mittelständische Rahmenbedingungen leisten.

## Kontext und begriffliche Grundlagen

**Begriffspräzisierung (praxisorientiert):**

- *Automatisierung* = regel-/prozessbasierte Ausführung (z. B. Workflows, Scripts, klassische RPA).  
- *KI im engeren Sinn* = daten-/wissensbasierte Inferenz (z. B. ML, Deep Learning, probabilistische Modelle, Knowledge‑based Systems), inkl. generativer Modelle. Der AI Act versteht als „KI‑Techniken“ u. a. ML‑Ansätze und logik-/wissensbasierte Ansätze. citeturn10view1  
- *RPA → Intelligent Automation/Hyperautomation* = RPA erweitert um KI für un- oder teilstrukturierte Inputs, Ausnahmen, Entscheidungen; Industrieberichte und Erfahrungsberichte beschreiben insbesondere die Kombination aus RPA und ML zur robusteren Prozessautomatisierung. citeturn4search8turn4search0  
- *BPM/Process Mining* = Methoden zur Analyse/Modellierung/Überwachung von Prozessen, häufig auf Basis von Event Logs; ML wird in Process‑Mining‑Pipelines routinemäßig integriert (z. B. Datenaufbereitung, Anomalien, Prognosen). citeturn4search13turn4search16  
- *GenAI in Prozessen* = Erzeugung/Transformation von Text/Bild/Code, plus „Wissensarbeit“ (Zusammenfassen, Q&A, Entwürfe). Ein deutscher Praxisleitfaden nennt u. a. Content‑Erstellung, E‑Mail‑Automatisierung, Chatbots, Finanzberichterstattung und Vertragsanalyse als typische Unternehmensanwendungen. citeturn11view1

**Risikomanagement und Governance (Standards/Frameworks):**  
Für die Integration in betriebliche Steuerung sind Frameworks wie der AI RMF 1.0 von entity["organization","NIST","us standards institute"] (Risikofunktionen Govern‑Map‑Measure‑Manage) und ergänzende Profile für generative KI hilfreich. citeturn0search1turn0search4 Als Managementsystem‑Standard adressiert entity["organization","ISO","standards organization"]/IEC 42001 organisatorische Anforderungen an ein AI‑Managementsystem (Policies, Risiko‑ und Lifecycle‑Management). citeturn0search9 Für Security‑Aspekte publiziert entity["organization","BSI","german cyber agency"] Leitfäden zu Bedrohungen und Gegenmaßnahmen sowie praktische Security‑Guides für ML‑Systeme. citeturn5search3turn12search2

## Referenzarchitektur und Taxonomie der Unternehmensprozesse

### Referenzarchitektur für „KI im Prozess“ (vom Datenereignis zur kontrollierten Handlung)

```mermaid
flowchart LR
  A[Operative Systeme\nERP/CRM/MES/ITSM] --> B[Datenintegration\nELT/Streaming]
  B --> C[Governance\nKatalog, DQ, Zugriffe]
  C --> D1[ML/DL Modelle\nVorhersage, Scoring]
  C --> D2[LLM/GenAI\nRAG, Copilot]
  C --> D3[Process Mining\nEvent Logs]
  D1 --> E[Orchestrierung\nBPM/RPA/Workflows]
  D2 --> E
  D3 --> E
  E --> F[Human-in-the-Loop\nFreigaben/Ausnahmen]
  E --> G[Automatisierte Aktionen\nTickets, Bestellungen]
  F --> H[Monitoring\nQualität, Drift, Kosten]
  G --> H
  H --> C
```

Zentral ist die **Kopplung aus Modelloutput und Kontrollpunkten** (Freigaben/Schwellenwerte/Protokollierung). Der EU‑AI‑Act betont für Hochrisikosysteme u. a. Daten‑/Datagovernance, Protokollierung, Transparenz und menschliche Aufsicht. citeturn10view1

### Taxonomie: Prozessbereiche → KI‑Methoden → typische Plattformen

Die folgende Matrix ist als „Landkarte“ für Unterricht und Projektarbeit gedacht (Tool‑Beispiele sind repräsentativ, nicht vollständig).

| Prozessbereich | Typische KI‑Aufgaben | Geeignete KI‑Techniken | Typische Tool-/Plattformklassen |
|---|---|---|---|
| HR | Matching, Screening, HR‑Service, Fluktuationsprognosen | NLP/GenAI, ML, Knowledge Graphs, Anomalieerkennung | HRIS/ATS‑Analytics, Copilots, RAG‑Suche, Fairness‑Tooling |
| Finance | Dokumentverarbeitung, Forecasting, Fraud/Anomalien, Abschluss‑Narrative | OCR+NLP, ML, Anomalieerkennung, GenAI | ERP‑Add‑ons, Document AI, Forecasting/AutoML, GRC |
| Procurement | Spend‑Analyse, Supplier‑Risk, Vertragsanalyse, Ausschreibungsbewertung | NLP/GenAI, ML, Knowledge Graphs, (RL/Optimierung) | Sourcing Suites, Contract Analytics, Supplier‑Risk Feeds |
| Supply Chain | Demand Forecast, Bestand/Disposition, Routing/Warehouse | ML/DL, RL/Optimierung, CV, Anomalien | SCM Suites, Optimizer, IoT/Edge, Digital Twin |
| Manufacturing | Predictive Maintenance, Qualitätsprüfung, Prozessregelung | ML/DL, CV, Anomalien, RL | MES/SCADA‑Analytics, Edge‑AI, Vision‑Systeme |
| Sales/Marketing | Lead Scoring, Personalisierung, Content | ML, Recommender, GenAI, NLP | CRM‑AI, Campaign‑Ops, Content‑Werkzeuge |
| Customer Service | Chatbots, Ticket‑Triage, Wissenssuche, QA | NLP/GenAI (RAG), Knowledge Graphs, ML | Contact‑Center‑AI, ITSM/CS Tools, Search |
| R&D | Wissensextraktion, Molekül-/Design‑Generierung, Experimentplanung | NLP/GenAI, Graph Learning, Bayesian Opt/RL | ELN/LIMS‑Integration, Scientific KM, GenAI‑Plattformen |
| Legal/Compliance | Vertragsprüfung, eDiscovery, Monitoring, AML | NLP/GenAI, Anomalien, Knowledge Graphs | LegalTech, GRC, SIEM/Monitoring, Doc AI |
| IT/Ops | Incident/Log‑Anomalien, Auto‑Remediation, Service‑Chat | AIOps (ML/LLM), Anomalien, GenAI | Observability, ITSM, AIOps‑Toolchains |

image_group{"layout":"carousel","aspect_ratio":"16:9","query":["process mining dashboard example","RPA workflow designer screenshot","predictive maintenance dashboard industrial AI","enterprise customer service chatbot interface"],"num_per_query":1}

## Prozesslandkarte und Umsetzung je Prozessbereich

Alle folgenden Steckbriefe sind so aufgebaut, dass sie direkt als Arbeitsblatt/Projektvorlage in der Lehre genutzt werden können. Aufwandsschätzungen sind **didaktische Heuristiken** (stark abhängig von Datenlage, Integrationen, Reifegrad, Regulierung).

### HR

HR‑KI ist in der EU besonders sensitiv: Der AI Act klassifiziert KI‑Einsatz u. a. in „Employment, workers management…“ als potenziell hochriskant (Annex III). citeturn7search9turn7search5 Zusätzlich ist Emotionserkennung am Arbeitsplatz als verbotene Praxis genannt. citeturn5search2 Forschung betont Nutzen (Effizienz, Candidate Experience) und Risiken (Bias, Akzeptanz, Ethik) in Recruiting‑Anwendungen. citeturn7search12turn7search8

| Dimension | Inhalt |
|---|---|
| Konkrete Use Cases | (1) Lebenslauf‑Parsing & Kandidaten‑Matching; (2) HR‑Self‑Service (Policy‑Q&A, Ticket‑Triage); (3) Fluktuations-/Abwesenheitsprognosen; (4) Skill‑Ontologien & interne Talent‑Marktplätze. citeturn7search12turn11view1 |
| KI‑Techniken | NLP/GenAI (RAG über HR‑Policies), ML‑Scoring, Knowledge Graphs (Skills), Anomalieerkennung (Timesheets/Spesen). citeturn6search5turn11view1 |
| Typische Tools/Plattformen | HRIS/ATS‑Analytics; RAG‑Suche über Intranet; Audit‑Logs & Zugriffskontrolle; Fairness‑/Bias‑Tests (Governance‑Layer). |
| Implementierungsschritte | 1) Prozess/Entscheidung definieren (Decision‑Point, Human Override). 2) Dateninventar + Rechtsprüfung (DSGVO/AI‑Act/BR). 3) Baseline‑KPIs messen. 4) Pilot mit „Decision Support“ statt Auto‑Reject. 5) Bias/Drift‑Monitoring + Dokumentation. 6) Rollout mit Training & Eskalationspfaden. citeturn10view1turn5search0turn5search1 |
| Datenanforderungen | ATS‑Daten, Stellenprofile, Skill‑Kataloge, (optional) Mitarbeiterstammdaten; strikte Minimierung sensibler Daten, klare Löschkonzepte. DSGVO‑Relevanz bei Profiling/Automatisierung. citeturn5search1turn5search13 |
| KPIs | Time‑to‑Hire, Cost‑per‑Hire, Candidate Drop‑off, „Quality of Hire“ (proxy), HR‑Ticket‑AHT/Deflection, Fairness‑Metriken (z. B. disparate impact, equalized odds – lehrseitig als Analyseaufgabe). |
| Nutzen | Höhere Durchlaufgeschwindigkeit & bessere Self‑Service‑Quote; bessere Konsistenz bei Screening (wenn korrekt kontrolliert). citeturn7search12turn7search8 |
| Kosten/Aufwand | Pilot typ. 6–12 Wochen; hoher Aufwand für Rechts-/Mitbestimmung, Datenqualität, Monitoring (laufend). |
| Risiken & Mitigation | Bias/Discrimination → diverse Trainingsdaten, „human review“, regelmäßige Fairness‑Audits; Überwachung/Vertrauen → Mitbestimmung, Transparenz, Zweckbindung. citeturn5search0turn10view1turn7search12 |
| Recht/Ethik | Annex‑III‑Nähe (Employment), potenziell Hochrisiko; Verbot Emotionserkennung am Arbeitsplatz; Art. 22 DSGVO bei „solely automated decisions“. citeturn7search9turn5search2turn5search1 |
| Mini‑Übung | *„CV‑Screening als Decision Support“:* Studierende definieren (a) eine Scorecard + Schwellenwerte, (b) Fairness‑Testplan, (c) Human‑Override‑Regeln + Logging‑Schema. |

```mermaid
flowchart TD
  A[Bewerbung & Stellenprofil] --> B[NLP Parsing + Skill-Extraktion]
  B --> C[Matching/Scoring Modell]
  C --> D{Schwelle erreicht?}
  D -- nein --> E[Human Review\nBegründung & Logging]
  D -- ja --> F[Interview-Workflow\nEinladungsvorschlag]
  E --> G[Feedback/Labeling]
  F --> G
  G --> H[Monitoring\nBias, Drift, KPI]
```

### Finance

In Finance sind dokumentenbasierte Prozesse (Rechnungen, Belege, Abschlusskommentare) sowie Anomalien/Betrug häufige KI‑Einstiegspunkte. Generative KI wird u. a. für Finanzberichterstattung und Analyseentwürfe genannt, jedoch typischerweise unter strengen Kontrollen. citeturn11view1 Literatur und Praxisberichte diskutieren KI‑Einsatz in Accounting/Auditing und verweisen zugleich auf regulatorische Anforderungen und Safeguards. citeturn7search6turn7search22

| Dimension | Inhalt |
|---|---|
| Konkrete Use Cases | (1) AP‑Invoice‑Processing: OCR/Extraktion, Kontierungsvorschlag, RPA‑Buchung; (2) Cashflow/Working‑Capital Forecasting; (3) Fraud/Anomalien (Spesen, Zahlungen, Buchungen); (4) GenAI‑gestützte „Close Narratives“ (Entwürfe, nicht final). citeturn11view1turn6search10 |
| KI‑Techniken | OCR+NLP, ML‑Forecasting, Anomalieerkennung, (optional) Knowledge Graphs für Konten-/Kostenstellen‑Semantik. citeturn6search10turn6search5 |
| Typische Tools/Plattformen | ERP‑Workflows, Document‑AI, RPA‑Plattformen, Audit‑Trails, Modell‑Monitoring; bei GenAI: RAG + Output‑Kontrollen. citeturn4search8turn11view1 |
| Implementierungsschritte | 1) Dokument-/Buchungsprozess aufnehmen („as‑is“) + Exceptions katalogisieren. 2) Trainings-/Validierungsset aus historischen Belegen erstellen. 3) Extraktion validieren (Field‑Accuracy), dann Kontierungsvorschläge. 4) Freigabelogik (4‑Augen) + SoD‑Kontrollen integrieren. 5) Anomalie‑Alarmierung mit Review‑Queue. 6) Monatlicher Quality‑Review + Drift‑Checks. citeturn6search10turn7search6 |
| Datenanforderungen | Rechnungsbilder/PDFs, ERP‑Stammdaten (Lieferant, Konto, Steuerschema), Buchungshistorie, Zahlungsdaten; strikte Berechtigungen, Aufbewahrung/Audit‑Requirements. |
| KPIs | Cost per invoice, Straight‑Through‑Processing‑Rate, Durchlaufzeit AP, DPO/DSO, Forecast‑Accuracy (MAPE/WAPE), Fraud‑Precision/Recall, Audit‑Findings. |
| Nutzen | Skalierung bei hohem Belegvolumen; schnellere Abschlüsse; bessere Detektion auffälliger Muster. citeturn6search10turn7search6 |
| Kosten/Aufwand | Häufig „mittel“: Daten liegen oft vor, aber Integrationen in ERP/Controls sind aufwändig. |
| Risiken & Mitigation | Fehlbuchungen → Schwellenwerte + Human Approval; Fraud‑False‑Positives → Kalibrierung + Feedback‑Loop; GenAI‑Halluzinationen → Quellenbindung (RAG), Zitierpflicht intern, No‑Auto‑Post. citeturn11view1turn0search4 |
| Recht/Ethik | DSGVO bei personenbezogenen Belegen; Nachvollziehbarkeit für externe Prüfung/Revision; Art. 22 DSGVO bei rein automatisierten Entscheidungen mit signifikanter Wirkung. citeturn5search1turn7search6 |
| Mini‑Übung | *„Invoice‑STP“:* Definiere Felder, Validierungsregeln, KPI‑Set und eine Exception‑Taxonomie; implementiere ein Review‑Queue‑Konzept (SLA, Rollen, Logs). |

```mermaid
flowchart LR
  A[Rechnung/PDF] --> B[OCR + Extraktion]
  B --> C[Validierung\nStammdaten/Steuer]
  C --> D[Kontierungsvorschlag\nML]
  D --> E{Freigabe nötig?}
  E -- ja --> F[Genehmigung\n4-Augen]
  E -- nein --> G[ERP-Buchung\nRPA/Workflow]
  F --> G
  G --> H[Monitoring\nSTP, Fehler, Anomalien]
```

### Procurement

Ein systematischer Review zu AI/ML im Einkauf beschreibt u. a. Use‑Case‑Cluster wie Spend‑Analyse, Supplier‑Management, Sourcing‑Entscheidungen und dokumentenbezogene Automatisierung; insgesamt sei die Nutzung in vielen Organisationen noch im Aufbau. citeturn7search3 GenAI‑BPM‑Forschung nennt zudem Procurement‑Workflows als Feld für RAG/Prompting‑unterstützte Prozessautomatisierung. citeturn11view0

| Dimension | Inhalt |
|---|---|
| Konkrete Use Cases | (1) Spend‑Classification & Maverick‑Spend‑Erkennung; (2) Supplier‑Risk‑Scoring (Lieferperformance, ESG/Geo‑Risk); (3) Vertragsanalyse (Klauseln, Abweichungen); (4) Ausschreibungsbewertung/Matching. citeturn7search3turn11view1 |
| KI‑Techniken | NLP/GenAI (Clause Extraction, Summaries), ML‑Scoring, Knowledge Graphs (Supplier‑Relations), Anomalieerkennung. citeturn6search5turn11view1 |
| Typische Tools/Plattformen | Sourcing Suites/Spend Analytics; Contract Analytics; RAG über Vertrags-/Policy‑Korpus; Integrationen in ERP/Procure‑to‑Pay. |
| Implementierungsschritte | 1) Datenmodell: PO, Invoice, Supplier, Contract. 2) Golden Supplier ID (MDM) + Datenqualität. 3) Spend‑Klassifikationsmodell trainieren; Confidence‑Routing zu Buyer Review. 4) Contract‑RAG (nur freigegebene Klauselbibliothek). 5) Supplier‑Risk‑Dashboard + Alerts. 6) Quartalsweise Modellre‑Training + Supplier‑Feedback. citeturn7search3turn11view0 |
| Datenanforderungen | P2P‑Transaktionen, Lieferantenstammdaten, Vertragsdokumente, Leistungsdaten (OTIF), externe Risk‑Signals (optional). |
| KPIs | Savings‑Rate, Maverick‑Spend‑Quote, Cycle Time (Requisition→PO), Contract‑Compliance, Supplier‑OTIF, Risk‑Alert‑Precision. |
| Nutzen | Schnellere Einkaufsentscheidungen, bessere Compliance und frühere Risikoerkennung. citeturn7search3 |
| Kosten/Aufwand | „Mittel bis hoch“, wegen Datenharmonisierung (Supplier/Contracts) und Integration in P2P‑Kontrollen. |
| Risiken & Mitigation | Datenfragmentierung/ID‑Chaos → MDM; Halluzination in Vertragsfragen → „Answer with sources“, Zitierpflicht, no autonomous contracting; Bias bei Supplier‑Scoring → erklärbare Features + Review. citeturn11view1turn0search4 |
| Recht/Ethik | Datenschutz bei Ansprechpartnerdaten; Nachvollziehbarkeit von Vergabeentscheidungen; ggf. AI‑Act‑Nähe je nach Einsatzkontext. citeturn10view1 |
| Mini‑Übung | *„Clause‑Playbook“:* Studierende bauen eine Klausel‑Taxonomie (z. B. Haftung, SLA, Kündigung) und definieren RAG‑Prompts + Akzeptanztests (Precision@k, Citation‑Coverage). |

```mermaid
flowchart TD
  A[Spend/PO/Invoice/Contracts] --> B[Harmonisierung\nSupplier-ID, Kategorien]
  B --> C[ML Spend Classifier]
  B --> D[Contract NLP/GenAI\nClause Extraction + RAG]
  C --> E[Policy Checks\nMaverick Alerts]
  D --> F[Review Queue\nLegal/Buyer]
  E --> G[Dashboards & KPIs]
  F --> G
```

### Supply Chain

Supply‑Chain‑KI umfasst Prognosen, Optimierung und operative Orchestrierung. RL wird in der Forschung für Inventory‑/Disposition‑Probleme analysiert (sequentielle Entscheidungen, Trade‑offs). citeturn6search16turn6search12 Praxisbeispiele zeigen den Nutzen datengetriebener Forecasting‑Anpassungen, z. B. durch Wetterdaten. citeturn17view4

| Dimension | Inhalt |
|---|---|
| Konkrete Use Cases | (1) Demand Forecasting (SKU×Region×Woche); (2) Bestandsoptimierung & Disposition; (3) ETA‑Prognosen/Delay‑Risiken; (4) Orchestrierung von Warehouse/Transport (Ressourcen). citeturn17view4turn17view5 |
| KI‑Techniken | ML/DL Forecasting, RL/Optimierung (Inventory), Anomalieerkennung (Lieferausfälle), (optional) GenAI für Planungsassistenz. citeturn6search16turn6search12turn11view1 |
| Typische Tools/Plattformen | SCM Suites, Optimizer, IoT/Telemetrie, Control‑Tower; Process Mining für Durchlaufzeiten. citeturn4search16turn16search3 |
| Implementierungsschritte | 1) Forecast‑Baseline (naiv/klassisch) + KPI‑Definition (WAPE). 2) Feature‑Set (Preis, Promo, Wetter, Events) und Datenpipeline. 3) Modell + Backtesting (rollierend). 4) „Decision Layer“: Order‑Policy (s,S) / Optimierung / RL‑Policy unter Constraints. 5) A/B‑Rollout pro Region/Produktgruppe. 6) Monitoring: Drift, Service‑Level, Kosten. citeturn6search16turn17view4 |
| Datenanforderungen | Absatzhistorie, Preise/Promos, Lagerstände, Lieferzeiten, Kapazitäten, externe Treiber (Wetter), IoT (optional). citeturn17view4 |
| KPIs | Forecast‑Accuracy (WAPE/MAPE), OTIF/Service Level, Inventory Turnover, Waste/Scrap, Expedite‑Kosten, Planungsaufwand. |
| Nutzen | Bessere Prognosen → weniger Waste, besserer Service, geringere Kosten; konkrete Praxiszahlen bei Wetter‑basierten Forecast‑Verbesserungen sind dokumentiert. citeturn17view4 |
| Kosten/Aufwand | Hoch, wenn End‑to‑End integriert (ERP, WMS, TMS); mittel für isolierte Forecast‑Pipelines. |
| Risiken & Mitigation | Bullwhip/Fehlsteuerung → Constraints + Human Approval bei großen Abweichungen; Modellverfall bei Strukturbrüchen → Drift‑Detektion und Re‑Training; Datenlücken → robuste „fallback policies“. citeturn0search1turn6search16 |
| Recht/Ethik | Meist geringe personenbezogene Risiken; wichtig: Transparenz für Entscheidungen mit Kunden-/Lieferantenwirkung, sowie Resilienz/Supply‑Chain‑Sicherheit. |
| Mini‑Übung | *„Forecast→Order Policy“:* Studierende definieren Forecast‑KPI, bauen ein hypothetisches Feature‑Set und entwerfen eine Policy (inkl. Guardrails: max. Order‑Change, Approval‑Rules). |

```mermaid
flowchart LR
  A[Demand Signals\nSales, Weather, Promo] --> B[Forecast Model]
  B --> C[Inventory Policy\nOptimization/RL]
  C --> D[Execution\nReplenishment Orders]
  D --> E[WMS/TMS Events]
  E --> F[Monitoring\nService, Cost, Drift]
  F --> B
```

### Manufacturing

Manufacturing‑KI fokussiert auf Qualität, Verfügbarkeit und Energie-/Materialeffizienz. Reviews zeigen u. a. den Stand von Deep‑Learning‑basierten visuellen Inspektionen (2D/3D, synthetische CAD‑Daten) sowie ML‑basierte Vision für robotische Inspektion. citeturn6search23turn6search19 Praxisbeispiele dokumentieren zugleich predictive‑maintenance‑Werthebel (Downtime‑Reduktion) und KI‑gestützte Qualitätsprüfungen. citeturn17view0turn17view1

| Dimension | Inhalt |
|---|---|
| Konkrete Use Cases | (1) Predictive Maintenance (Anomalie→RUL); (2) Visuelle Qualitätsprüfung (Defekt/Abweichung); (3) Prozess‑Parameter‑Optimierung (Yield/Zero Defect); (4) Digitale Arbeitsanweisungen/Assistenz. citeturn17view0turn6search23turn11view1 |
| KI‑Techniken | Zeitreihen‑ML/DL, Anomalieerkennung, CV (CNN/Transformer), (optional) RL für Prozessregelung. citeturn6search19turn6search12 |
| Typische Tools/Plattformen | MES/SCADA‑Integration, Edge‑AI, Vision‑Systeme, MLOps‑Pipelines; Anbieterportfolios für predictive maintenance. citeturn17view0 |
| Implementierungsschritte | 1) Asset/Line auswählen + Failure‑Mode‑Katalog. 2) Sensor-/Bilddaten erfassen + Labeling‑Strategie. 3) Modell prototypisch (offline) + „shadow mode“ online. 4) Alert‑Workflow (CMMS) + Ersatzteil-/Techniker‑Prozess koppeln. 5) KPIs (OEE, MTBF/MTTR) validieren. 6) Skalierung über Linien + Standardisierung der Datenprodukte. citeturn17view0turn6search19 |
| Datenanforderungen | Sensorzeitreihen, Wartungslogs, Qualitätsbilder, Produktionsparameter, ggf. CAD/3D‑Scan. citeturn6search23 |
| KPIs | OEE, ungeplante Downtime, Scrap/Defect Rate, First‑Pass‑Yield, MTBF/MTTR, Energieverbrauch pro Einheit. |
| Nutzen | Dokumentierte Reduktion ungeplanter Downtime und Produktivitätssteigerung in predictive‑maintenance‑Anwendungsfällen; GenAI‑Pilot in Qualitätsprüfung als Entscheidungshilfe. citeturn17view0turn17view1 |
| Kosten/Aufwand | Hoch (Sensorik, Edge, Integrationen, Labeling); ROI häufig stark, wenn Downtime teuer ist. |
| Risiken & Mitigation | Safety‑Risiken → keine autonomen Eingriffe ohne Safety Case; Drift bei neuen Varianten → kontinuierliches Re‑Labeling; Cyber‑Risiken → Secure‑AI‑Guides anwenden. citeturn12search2turn5search3 |
| Recht/Ethik | Meist nicht personenbezogen; bei Werker‑Assistenz: Mitbestimmung/Überwachungsthematik möglich. citeturn5search0 |
| Mini‑Übung | *„Quality‑Gate Design“:* Definiere für ein Produkt (a) Defektklassen, (b) Labeling‑Plan, (c) Schwellenwerte + Human‑Inspection‑Fallback, (d) KPI‑Messdesign. |

```mermaid
flowchart TD
  A[Sensor-/Bilddaten] --> B[Anomalie/CV Modell]
  B --> C{Alarm/Defekt?}
  C -- nein --> D[Normalbetrieb]
  C -- ja --> E[Ticket in CMMS/MES]
  E --> F[Techniker/Qualitätsingenieur\nCheck & Freigabe]
  F --> G[Feedback -> Retraining]
  G --> B
```

### Sales und Marketing

Sales/Marketing ist oft der Bereich mit schnellen „Content‑Wins“, aber auch mit hoher Reputations‑ und Datenschutzsensitivität (Profiling, Personalisierung). Der genannte Leitfaden beschreibt u. a. Content‑Erstellung, personalisierte E‑Mails, SEO‑Optimierung und Chatbots als typische GenAI‑Anwendungen. citeturn11view1

| Dimension | Inhalt |
|---|---|
| Konkrete Use Cases | (1) Lead‑Scoring & Next‑Best‑Action; (2) Personalisierung/Recommender; (3) Angebots-/E‑Mail‑Entwürfe und Kampagnenvarianten; (4) Call/Meeting‑Summaries & CRM‑Auto‑Updates (kontrolliert). citeturn11view1 |
| KI‑Techniken | ML (Propensity/Churn), NLP/GenAI (Drafting, Summaries), Recommender, Knowledge Graphs für Produkt-/Kundensemantik. citeturn6search5turn11view1 |
| Typische Tools/Plattformen | CRM‑Copilots, Marketing‑Automation, RAG über Produkt-/Preislisten, Guardrails/Brand‑Policies. |
| Implementierungsschritte | 1) Customer‑Journey definieren + erlaubte Automationen. 2) Daten: CRM‑Events, Web, Kampagnen, Consent. 3) Lead‑Modelle + Uplift‑Tests. 4) GenAI‑Templates mit Style‑/Legal‑Checks. 5) Human Approval in kritischen Outbound‑Kanälen. 6) Monitoring: Conversion, Complaints, Hallucinations. citeturn5search13turn11view1turn0search4 |
| Datenanforderungen | CRM‑Historie, Interaktionsdaten, Produktkatalog, Preisregeln, Consent/Preferenzen; striktes Consent‑Management. |
| KPIs | Conversion Rate, Pipeline‑Velocity, CAC, CLV, CTR, Response‑Time, Brand‑Compliance‑Fehler, Opt‑Out‑Rate. |
| Nutzen | Skalierte Content‑Varianten, kürzere Sales‑Zyklen durch Assistenz; Wert entsteht, wenn Daten/Policies korrekt eingebunden sind. citeturn11view1turn4search6 |
| Kosten/Aufwand | Niedrig bis mittel für „Drafting“; hoch für echte Personalisierung (Daten, Consent, Experimente). |
| Risiken & Mitigation | Halluzination/Markenrisiko → RAG + Freigaben; Datenschutz/Profiling → Consent, Minimierung, Art. 22‑Prüfung bei signifikanten Effekten. citeturn5search1turn0search4 |
| Recht/Ethik | Transparenz bei KI‑Interaktion/Content; kein „Dark Pattern“-Design; dokumentierte Entscheidungen bei automatisierter Selektion. citeturn10view1turn11view1 |
| Mini‑Übung | *„GenAI‑Outbound mit Guardrails“:* Studierende erstellen Prompt‑Templates + Prüfliste (Claims, Quellen, Tonalität) und definieren Freigabestufen nach Risiko. |

```mermaid
flowchart LR
  A[CRM + Produktwissen] --> B[Lead/Churn Modell]
  A --> C[GenAI Drafting\nRAG + Templates]
  B --> D[Next Best Action]
  C --> E{Freigabe?}
  E -- ja --> F[Human Approval]
  E -- nein --> G[Automatischer Draft->Queue]
  F --> H[Outbound]
  G --> H
  H --> I[KPIs & Monitoring]
```

### Customer Service

Customer Service ist ein Kernfeld für GenAI, da die Schnittstelle Sprache/Text dominiert. Ein offizielles Beispiel: entity["company","Deutsche Telekom","telecommunications company"] berichtet, GenAI zur Verbesserung des Chatbots „Frag Magenta“ zu nutzen, um auch Anfragen ohne passende Skripte bzw. mit unklarer/fehlerhafter Sprache zu bearbeiten; Ziel ist u. a. mehr automatisierte Bearbeitung und weniger Inbound Calls. citeturn17view2 Der AI Act sieht Transparenzpflichten für bestimmte Systeme (z. B. Chatbots/Interaktion) vor. citeturn10view1

| Dimension | Inhalt |
|---|---|
| Konkrete Use Cases | (1) GenAI‑Chatbot/Agent Assist (Antwortvorschläge, Wissenssuche); (2) Ticket‑Klassifikation & Routing; (3) Call‑Summaries & Qualitätsanalyse; (4) Self‑Service‑Deflection. citeturn17view2turn11view1 |
| KI‑Techniken | NLP/GenAI (RAG), Intent‑Classification, Knowledge Graphs (KB‑Navigation), Anomalieerkennung (Beschwerde‑Spikes). citeturn6search5turn0search4 |
| Typische Tools/Plattformen | Contact‑Center‑AI, ITSM/CS‑Plattformen, Vector Search, RAG‑Pipelines, Observability (Kosten/Latency). |
| Implementierungsschritte | 1) Wissensbasis kuratieren (Ground Truth) + Zugriffsklassen. 2) RAG‑Prototyp + Bewertung (Answer Faithfulness, Citation). 3) Escalation‑Policies (Confidence‑Routing). 4) Agent Assist zuerst, dann Autonomie erhöhen. 5) Prompt/Context‑Engineering + Red‑Teaming. 6) Betrieb: Monitoring Kosten/Latency/CSAT. citeturn0search4turn17view2turn10view1 |
| Datenanforderungen | KB‑Artikel, CRM‑Kontext, Tickets, Gesprächslogs (mit Datenschutz), Feedbacklabels (resolved/not). |
| KPIs | Deflection Rate, Average Handle Time, First Contact Resolution, CSAT/NPS, Hallucination‑Rate (Audit‑Sampling), Transfer‑Rate. |
| Nutzen | Kürzere Bearbeitungszeit, bessere Self‑Service‑Quote; dokumentierte Zielrichtung: Reduktion inbound calls durch Chatbot‑Verbesserung. citeturn17view2 |
| Kosten/Aufwand | Niedrig bis mittel für Agent Assist; höher für vollautomatisierte End‑to‑End‑Bearbeitung (Integrationen). |
| Risiken & Mitigation | Falschauskünfte → RAG, Quellenpflicht, „I don’t know“, Human Handoff; Datenschutz → Minimierung, Zugriffskontrolle; Prompt Injection → Security‑Tests. citeturn0search4turn12search2turn10view1 |
| Recht/Ethik | Transparenz gegenüber Nutzern (KI‑Interaktion), Protokollierung; ggf. AI‑Act‑Transparenzpflichten für generierte Inhalte. citeturn10view1 |
| Mini‑Übung | *„RAG‑Eval“:* Studierende definieren ein Testset aus 30 FAQs, messen Faithfulness (z. B. mit human grading) und entwerfen Guardrails (PII‑Filter, Quellenquoten). |

```mermaid
flowchart TD
  A[Kundenanfrage] --> B[Intent + Context Retrieval]
  B --> C[RAG: Suche in KB\n+ GenAI Antwortentwurf]
  C --> D{Confidence ok?}
  D -- nein --> E[Human Agent\nmit Vorschlag]
  D -- ja --> F[Antwort an Kunde]
  E --> G[Feedback/Label]
  F --> G
  G --> H[Monitoring\nCSAT, Kosten, Qualität]
```

### R&D

R&D profitiert von KI entlang der Wissens‑ und Experimentkette: Literatur-/Patent‑Suche, Hypothesenbildung, Design‑Space‑Exploration, Simulation‑Surrogate. Ein Praxisbeispiel: entity["company","BASF","chemical company"] beschreibt eine KI‑gestützte Wissenssuche über „mehr als 400 Millionen Dokumente“, die das Finden relevanter Informationen deutlich beschleunigt. citeturn17view6turn8search1 Im Life‑Science‑Kontext stellt entity["company","Merck KGaA","science company, darmstadt"] eine Drug‑Discovery‑Software vor, die generative KI zur Identifikation geeigneter Kandidaten in großem chemischem Suchraum nutzt. citeturn17view7

| Dimension | Inhalt |
|---|---|
| Konkrete Use Cases | (1) Scientific Knowledge Search (Q&A über Papers/Reports); (2) Generative Design/Molecule Suggestion; (3) Versuchsauswertung (NLP/CV); (4) Experimentplanung (Bayes‑Opt/RL). citeturn17view6turn17view7 |
| KI‑Techniken | NLP/GenAI + RAG, Knowledge Graphs/Graph Learning, (Bayes‑Opt/RL). Knowledge Graphs werden auch als Trust‑Quelle für LLM‑gestützte Systeme diskutiert. citeturn6search5 |
| Typische Tools/Plattformen | Scientific KM, ELN/LIMS‑Integration, Vektor-/Graph‑Datenbanken, Model Registry, IP‑/Access‑Control. |
| Implementierungsschritte | 1) Wissensdomänen definieren (R&D‑Bibliotheken, Reports). 2) Dokument‑Ingestion + Metadaten/Taxonomie. 3) RAG‑Search mit Zitaten + RBAC. 4) Kuratierte „Gold‑Sets“ zur Validierung. 5) Optional: Generative Design mit simulativem/experimentellem Feedback. 6) IP‑Review + Audit. citeturn17view6turn0search4 |
| Datenanforderungen | Unstrukturierte Dokumente, Metadaten, Labor-/Messdaten, Strukturen/Designparameter; strikte IP‑Segmentierung. |
| KPIs | Time‑to‑Insight, Such‑Success‑Rate, Wiederverwendungsquote, Experiment‑Cycle‑Time, „Hit Rate“ (domänenspezifisch). |
| Nutzen | Beschleunigte Wissensfindung (dokumentiert via schnellerer Suche in sehr großen Dokumentkorpora). citeturn17view6turn8search1 |
| Kosten/Aufwand | Mittel bis hoch; hoher Anteil Wissenskurationsarbeit + Zugriffskonzepte. |
| Risiken & Mitigation | IP‑Leakage → On‑prem/isolierte Tenants, strikte RBAC; Halluzination → Zitatpflicht + „Evidence first“; wissenschaftliche Validität → human scientific review. citeturn0search4turn17view7 |
| Recht/Ethik | IP/Trade Secrets, ggf. regulatorische Vorgaben im Pharma-/Chemieumfeld; Dokumentation von Modellentscheidungen. |
| Mini‑Übung | *„R&D‑Copilot“:* Aus 10 Beispiel‑Dokumenten erstellen Studierende ein Taxonomie‑Schema und definieren Evaluationskriterien: Citation‑Coverage, Novelty‑Rate, False‑Claim‑Rate. |

```mermaid
flowchart LR
  A[R&D Dokumente + Daten] --> B[Indexing\nVector + Metadata]
  B --> C[RAG Q&A / Summaries]
  C --> D[Researcher Review]
  D --> E[Entscheidung\nExperiment/Design]
  E --> F[Ergebnisse -> Wissensbasis]
  F --> B
```

### Legal und Compliance

GenAI‑gestützte Vertragsanalyse und Zusammenfassungen sind typische Anwendungen, werden aber als kritisch bei Vollautomatisierung beschrieben (insbesondere in regulierten Umfeldern). citeturn11view1 Für Fraud/Compliance bietet Literatur umfangreiche Reviews zu ML/DL‑Methoden in finanzieller Betrugserkennung. citeturn6search6turn6search10 Datenschutz (Art. 22) und AI‑Act‑Risikoklassen sind zentrale Leitplanken. citeturn5search1turn10view1

| Dimension | Inhalt |
|---|---|
| Konkrete Use Cases | (1) Contract Review (Redlines/Clause Flags) als Assistenz; (2) Policy‑Q&A (RAG) für Mitarbeitende; (3) Compliance Monitoring (Transaktionen, Kontrollen); (4) AML/Fraud‑Alerting. citeturn11view1turn6search10 |
| KI‑Techniken | NLP/GenAI (Summaries, Clause Extraction), Anomalieerkennung/Graph‑Methoden (Fraud), Knowledge Graphs (Regelwerke). citeturn6search6turn6search21turn6search5 |
| Typische Tools/Plattformen | GRC, Doc‑AI, SIEM/Monitoring; RAG‑Layer mit Zugriffsklassen; Audit‑Logging + eDiscovery‑Pipelines. |
| Implementierungsschritte | 1) „No‑Go“-Entscheidungen definieren (KI darf nicht final entscheiden). 2) Vertrags-/Policy‑Korpus kuratieren (Versionierung). 3) Clause‑Extractor + RAG mit Zitaten. 4) Review‑Queue + Playbooks. 5) Fraud‑Modelle mit Feedback‑Loop der Ermittler. 6) Dokumentations‑ & Audit‑Pakete etablieren. citeturn6search10turn0search1turn10view1 |
| Datenanforderungen | Verträge, Policies, Transaktionsdaten, Case‑Management‑Labels; starke Zugriffskontrolle (Legal Privilege). |
| KPIs | Review‑Durchlaufzeit, „Clause‑Coverage“, False‑Positive‑Rate bei Alerts, Untersuchungs‑Lead‑Time, Audit‑Findings. |
| Nutzen | Schnellere Vorprüfung, bessere Skalierung der Compliance‑Teams; DL‑Reviews zeigen breite Anwendbarkeit in Fraud‑Detection. citeturn6search6turn6search10 |
| Kosten/Aufwand | Mittel; stark abhängig von Dokumentkomplexität und Integrationen. |
| Risiken & Mitigation | Vertraulichkeit → isolierte Umgebungen; Halluzination → Evidence‑First, Zitate; Over‑Alerting → Kalibrierung, Priorisierung. citeturn0search4turn6search6 |
| Recht/Ethik | Art. 22 DSGVO bei ausschließlich automatisierten Entscheidungen mit signifikanter Wirkung; AI‑Act‑Pflichten abhängig von Risikoklasse/Use‑Case. citeturn5search1turn10view1 |
| Mini‑Übung | *„Contract‑Redline Assist“:* Studierende entwerfen ein Rollenmodell (Legal, Procurement, Sales) und definieren, welche Klauseln nur „Assistenz“ sein dürfen (keine Autonomie). |

```mermaid
flowchart TD
  A[Vertrag/Policy] --> B[Clause Extraction\nNLP/GenAI]
  B --> C[RAG + Zitierte Belege]
  C --> D[Legal Review\nPlaybook]
  D --> E[Freigabe/Redline]
  E --> F[Audit Log + Versionierung]
```

### IT und Operations

AIOps (AI for IT Operations) nutzt ML/DL zur Verarbeitung großer Mengen operativer Daten (Logs, Metrics, Traces) für Detektion/Diagnose/Resolution. Ein Survey im Kontext großer Sprachmodelle beschreibt diese Scope‑Definition und die Anwendungsfelder (Reliability, Failure Management). citeturn12search0turn12search8 Für sichere KI‑Entwicklung existieren Cyber‑Guidelines (z. B. vom BSI und international). citeturn12search2turn12search10

| Dimension | Inhalt |
|---|---|
| Konkrete Use Cases | (1) Log-/Metric‑Anomalieerkennung; (2) Incident Triage & Root‑Cause‑Hypothesen; (3) Auto‑Remediation (Runbooks) mit Freigaben; (4) IT‑Self‑Service (Service Desk Copilot). citeturn12search0turn12search8 |
| KI‑Techniken | Anomalieerkennung, Zeitreihen‑ML, LLM‑gestützte Log‑Analyse, Agentic Workflows (unter Controls). citeturn12search8turn10view1 |
| Typische Tools/Plattformen | Observability Stack (Logs/Metrics/Traces), ITSM, AIOps‑Layer; Secure‑AI‑Development Guides. citeturn12search0turn12search2 |
| Implementierungsschritte | 1) Datenquellen vereinheitlichen (Telemetry‑Standard). 2) „Golden Signals“/SLOs definieren. 3) Anomalie‑Modelle + Alarm‑Rationalisierung. 4) LLM‑Assistenz zunächst read‑only („chat over logs“). 5) Runbook‑Automation mit Change‑Controls. 6) Post‑Incident‑Review + Modellanpassung. citeturn12search8turn12search10 |
| Datenanforderungen | Logs, Metrics, Traces, CMDB/Topology, Tickets; Zugriffsbeschränkung wegen sensibler Inhalte in Logs. |
| KPIs | MTTD, MTTR, Incident‑Volume, Change Failure Rate, Alert Noise, SLO‑Einhaltung, Kosten pro Incident. |
| Nutzen | Schnellere Detektion/Behebung; Literaturreviews berichten Reifegradvorteile in Operations und Potential zur Reduktion von Time‑to‑Detect/Resolve. citeturn12search4turn12search0 |
| Kosten/Aufwand | Mittel; oft zuerst Daten-/Observability‑Aufwand, dann Modelle. |
| Risiken & Mitigation | Auto‑Remediation‑Risiko → staged rollout, approvals; Prompt Injection über Logs → sanitize; Security by Design. citeturn12search10turn12search2turn12search8 |
| Recht/Ethik | Mitarbeiterüberwachung möglich (z. B. Auswertung von Tickets/Produktivität) → Mitbestimmung § 87 BetrVG beachten. citeturn5search0 |
| Mini‑Übung | *„AIOps‑Runbook“:* Studierende entwerfen ein Incident‑Flow: Anomalie → Ticket → Diagnose → vorgeschlagene Maßnahme → Freigabe → Ausführung → Postmortem‑KPIs. |

```mermaid
flowchart LR
  A[Logs/Metrics/Traces] --> B[Anomaly Detection]
  B --> C[Incident Ticket]
  C --> D[LLM Assist\nRCA Vorschläge]
  D --> E{Change Approval?}
  E -- ja --> F[Human Approval]
  E -- nein --> G[Auto-Runbook]
  F --> G
  G --> H[Monitoring\nMTTR, SLO]
```

## Reale Fallstudien aus unterschiedlichen Branchen

### entity["company","Siemens","industrial tech company"]: Predictive Maintenance und Asset Intelligence

Ein offizielles Pressestatement beschreibt die Übernahme von Senseye (2022) zur Erweiterung des Predictive‑Maintenance‑Portfolios; als Effekte werden u. a. die Reduktion ungeplanter Maschinenstillstände (bis zu 50 %) und Produktivitätssteigerung des Instandhaltungspersonals (bis zu 30 %) genannt. citeturn17view0  
**Didaktischer Fokus:** Werttreiber (Downtime‑Kosten), Daten (Sensorik/Wartungslogs), und der Übergang von „Alarm“ zu „integriertem Wartungsworkflow“.

### entity["company","BMW Group","automotive manufacturer"]: GenAI‑unterstützte Qualitätsprüfung in der Montage

Ein Pressartikel (2025) beschreibt das Pilotprojekt „GenAI4Q“ im Werk Regensburg: eine KI liefert maßgeschneiderte Prüfvorschläge für Qualitätschecks in der Fahrzeugmontage und soll Inspektionen effizienter/zuverlässiger machen. citeturn17view1  
**Didaktischer Fokus:** Human‑in‑the‑Loop im Quality Gate, Umgang mit Variantenvielfalt, KPI‑Design (Defect Escape Rate vs. Inspection Time).

### entity["company","Allianz","insurance company"]: Agentische KI zur Schadensautomatisierung

Ein offizieller Beitrag (Nov 2025) berichtet über „agentic AI“ zur Automatisierung einfacher, hochvolumiger Schadenfälle (Lebensmittelverderb) mit deutlicher Verkürzung der Bearbeitungszeit (von Tagen auf Stunden) und explizit „human oversight“; genannt wird zudem eine Architektur mit mehreren spezialisierten Agents und finaler menschlicher Auszahlungsentscheidung. citeturn17view3  
**Didaktischer Fokus:** Agentenarchitektur vs. klassische Workflows, Kontrollpunkte, Fraud Checks und Auditability.

### entity["company","Unilever","consumer goods company"]: Wettergetriebene Supply‑Chain‑Prognosen für Eiscreme

Ein Unternehmensartikel (Jan 2025) beschreibt KI‑gestützte Analyse von Wetterdaten zur Verbesserung der Forecasts und Waste‑Reduktion sowie Metriken (z. B. +10 % Forecast‑Accuracy in Schweden) und IoT‑Daten aus KI‑fähigen Freezern mit Effekten auf Bestellungen/Umsatz. citeturn17view4  
**Didaktischer Fokus:** Exogene Features, probabilistische Forecasts, End‑to‑End KPI‑Kette (Forecast → Produktion → Service).

### entity["company","DHL Supply Chain","logistics provider"]: Orchestrierung, Robotik und KI im Warehouse/3PL

Ein offizielles Press Release (Feb 2024) nennt „orchestration, robotics, and AI“ als Tech‑Prioritäten; es beschreibt den Aufbau einer „central nervous system“‑Orchestrierung mit Datenanalyse und ML zur Ressourcenoptimierung und Workflow‑Automatisierung. citeturn17view5  
**Didaktischer Fokus:** Orchestrierung als Prozess‑Control‑Tower, Integration heterogener Systeme (WMS/Robotics) und Datenfluss als Engpass.

### entity["company","BASF","chemical company"]: Wissensplattform mit KI über sehr großen Dokumentbestand

Ein Press Briefing (Dez 2025) beschreibt KI‑Funktionen, die das Finden relevanter Informationen in „mehr als 400 Millionen Dokumenten“ beschleunigen. citeturn17view6 Ein weiterer Beitrag erläutert QKnows als natürlichsprachliche Suche über diesen Bestand. citeturn8search1  
**Didaktischer Fokus:** RAG‑Grundprinzipien, Informationsarchitektur, Zugriffsklassen, Evaluationsmetriken (Faithfulness, Coverage).

### entity["company","Merck KGaA","science company, darmstadt"]: Generative KI in Drug Discovery

Ein Unternehmensbeitrag (Dez 2023) stellt AIDDISON™ vor: generative KI soll helfen, geeignete „drug‑like candidates“ in großem Suchraum zu identifizieren; der Text ordnet zudem Zeit-/Kostenrahmen der Medikamentenentwicklung ein und beschreibt Nutzen von AI/ML zur Extraktion von Insights aus großen Datenmengen. citeturn17view7  
**Didaktischer Fokus:** Generatives Design vs. klassische QSAR‑Modelle, Validierung (in‑silico → in‑vitro), Governance (IP, Reproduzierbarkeit).

### entity["company","Deutsche Telekom","telecommunications company"]: GenAI‑Upgrade eines Kundenchatbots (Frag Magenta)

Im Geschäftsbericht 2024 wird beschrieben, dass GenAI zur Verbesserung des Chatbots genutzt wird, um auch Fälle ohne passende Skripte sowie unklare/fehlerhafte Sprache zu bearbeiten; Ziel ist u. a. mehr automatisierte Bearbeitung und Reduktion eingehender Anrufe. citeturn17view2  
**Didaktischer Fokus:** Von regelbasiertem Bot zu LLM‑basiertem System, Evaluation (Deflection, CSAT, Safety), Transparenzpflichten. citeturn10view1

## Anbieterlandschaft, Open Source und Roadmap für den Mittelstand

### Vergleichstabelle: Vendor‑Lösungen vs. Open‑Source‑Alternativen

Die Tabelle ist als „Orientierungsraster“ gedacht. In der Praxis sind Mischarchitekturen üblich (Vendor‑SaaS für bestimmte Domänen + OSS‑Bausteine für Daten/Modelle/Integration).

| Kategorie | Typische Enterprise‑Vendors | Open‑Source‑Alternative(n) | Didaktischer Kommentar |
|---|---|---|---|
| Business Copilot im ERP | entity["company","SAP","enterprise software company"] (Joule als generativer Assistent). citeturn3search3turn3search7 | OSS‑RAG + Workflow‑Integration (eigene Implementierung) | Vorteil Vendor: integrierte Business‑Semantik; Risiko: Lock‑in, Daten-/Zugriffskonzepte prüfen. |
| CRM Copilot | entity["company","Salesforce","crm software company"] (Einstein Copilot, private/trusted data + governance). citeturn13search2 | OSS‑LLM + CRM‑API‑Layer | CRM‑Kontext ist oft stark strukturiert; Wert entsteht über Aktionen (Next Best Action) + Compliance/Consent. |
| IT‑Workflow/ITSM Copilot | entity["company","ServiceNow","it workflow company"] (Now Assist als GenAI auf Workflow‑Plattform). citeturn13search1turn13search9 | OSS‑Chat over Tickets/Logs | ITSM ist ein idealer Einstieg: klare Tickets, SLAs, Feedbacklabels für LLM‑Assist. |
| RPA/Automation | entity["company","UiPath","rpa software company"] (AI Center Integration/Model lifecycle). citeturn13search0 | Apache Airflow (Workflow‑Orchestrierung). citeturn15search2 | RPA eignet sich für UI‑lastige Legacy‑Prozesse; langfristig besser: API‑Automatisierung + Events. citeturn4search8 |
| Process Mining | entity["company","Celonis","process mining company"] (Object‑Centric Data Model, Intelligence APIs). citeturn16search3turn16search11 | PM4Py (Process‑Mining‑Bibliothek, OSS) | Process Mining ist oft der effizienteste Weg, „KI‑Targets“ über Bottlenecks/Varianten zu finden. citeturn4search16turn4search13 |
| Cloud GenAI Plattform | entity["company","Amazon Web Services","cloud provider"] (Bedrock Docs). citeturn16search0turn16search16 | vLLM (Serving). citeturn14search3 | Vendor‑Plattform: Skalierung/Compliance‑Features; OSS: mehr Kontrolle, mehr Betriebslast. |
| Cloud GenAI Plattform | entity["company","Google Cloud","cloud provider"] (Vertex AI: unified platform für GenAI). citeturn16search1turn16search5 | Hugging Face Transformers. citeturn14search2 | Für Lehre: gut für End‑to‑End Pipelines (RAG, Evaluierung, Deployment‑Patterns). |
| Cloud GenAI Plattform | entity["company","Microsoft","software company"] (Azure OpenAI in Foundry Models). citeturn16search6 | LangChain (Framework). citeturn15search4 | Wichtig: „LLMOps“ (Qualität/Kosten/Tracing) und Guardrails, nicht nur Prompting. citeturn0search4turn12search9 |
| MLOps/LLMOps | (Plattformanbieter, oft Cloud/Dataplatform‑integriert) | MLflow (Tracking/Registry). citeturn14search0; Kubeflow. citeturn14search1 | In der Lehre: LLM‑Eval (Hallucination‑Rate), Tracing, Kostenbudgetierung, Rollback. citeturn0search4 |
| Search/RAG‑Backbone | Enterprise Search/Vector Search (vendor‑abhängig) | OpenSearch (Search/Analytics, inkl. AI/Anomaly Tools). citeturn15search3turn15search7 | RAG‑Qualität hängt an Datenkuration und Zugriffskontrolle, weniger an „Prompt‑Tricks“. citeturn0search4turn17view6 |

### Roadmap: KI‑Einführung in einem mittelständischen Unternehmen

**Annahmen (für das Unterrichtsszenario):** 500–5.000 Mitarbeitende, ERP/CRM vorhanden, heterogene Datenqualität, begrenztes Data‑Team, hohe Sensitivität für EU‑Compliance.

**Leitprinzipien:**  
(1) „Process first“: Prozesse und Kontrollpunkte definieren, dann Modelle. citeturn11view0turn4search16  
(2) „Governance by default“: AI‑RMF/ISMS/AI‑Managementsystem‑Elemente von Beginn an. citeturn0search1turn0search9  
(3) „Start low‑risk, scale with evidence“: zuerst Bereiche mit geringerer Rechts-/Reputationslast, dann hochriskante Domänen. citeturn10view1turn7search9  
(4) „Secure AI“: neue Angriffsflächen (Prompt Injection, Data Poisoning, Model Theft) explizit behandeln. citeturn12search10turn12search2

```mermaid
gantt
  title Roadmap KI-Einführung im Mittelstand (Beispiel)
  dateFormat  YYYY-MM-DD
  axisFormat  %m/%Y

  section Strategie & Governance
  Use-Case Portfolio + KPI Baselines        :a1, 2026-04-01, 45d
  AI Governance (Policies, Rollen, Risk)    :a2, 2026-04-01, 90d
  Recht/BR/Datenschutz-Check (stetig)       :a3, 2026-04-01, 180d

  section Datenfundament
  Dateninventar + Datenqualität (DQ)        :b1, 2026-04-15, 120d
  Logging/Telemetry + Access Controls       :b2, 2026-05-01, 120d
  RAG-Wissensbasis (kuratierter Korpus)     :b3, 2026-06-01, 120d

  section Piloten (Quick Wins)
  Customer Service: Agent Assist (RAG)      :c1, 2026-06-15, 90d
  Finance: Invoice STP Pilot                :c2, 2026-07-01, 90d
  IT: AIOps Anomaly + Triage                :c3, 2026-07-15, 90d

  section Skalierung
  Standardisierung (MLOps/LLMOps)           :d1, 2026-10-01, 180d
  Rollout 3-5 weitere Prozesse              :d2, 2026-11-01, 240d

  section Transformation
  Supply Chain Forecast + Policy             :e1, 2027-04-01, 240d
  Manufacturing Predictive Maintenance Scale :e2, 2027-06-01, 300d
```

**Wesentliche Deliverables je Phase (kompakt):**

- *Phase „Quick Wins“*: produktive Pilotierung mit messbaren KPIs (z. B. Deflection, STP‑Rate, MTTR) und dokumentierten Guardrails. citeturn17view2turn6search10turn12search0  
- *Phase „Skalierung“*: standardisierte Datenprodukte, ML/LLM‑Monitoring, Modell‑/Prompt‑Versionierung, Security‑Tests und „Human Oversight“ als verbindliches Muster. citeturn0search1turn0search4turn10view1

### Rechtliche und organisatorische Gatekeeper (EU/DE)

- **AI Act**: risikobasierte Pflichten; wesentliche Anwendungstermine und Transparenz-/Hochrisiko‑Pflichten ab 2. August 2026; weitere Stufen ab 2. August 2027. citeturn10view1  
- **DSGVO Art. 22**: Recht, nicht ausschließlich automatisierten Entscheidungen mit rechtlicher/ähnlich signifikanter Wirkung unterworfen zu werden (mit Ausnahmen und Schutzmaßnahmen). citeturn5search1turn5search13  
- **Mitbestimmung (§ 87 Abs. 1 Nr. 6 BetrVG)**: bei Einführung/Anwendung technischer Einrichtungen, die Verhalten/Leistung überwachen können. citeturn5search0  
- **Hochrisiko‑Einordnung**: auch die deutsche Regulierungslandschaft verweist explizit auf Annex‑III‑Bereiche. citeturn7search5

## Unterrichtsmaterial: Slides, Lehrplan und Prüfungsfragen

### Vorschlag für Foliensatz

1. Motivation: „KI ist Prozess‑Technologie, nicht Modell‑Technologie“ (mit Bitkom‑Zahlen zur Nutzung). citeturn9view0  
2. Taxonomie Unternehmensprozesse (10 Bereiche) + typische Datenquellen.  
3. Methodenlandkarte: ML/NLP/CV/RPA/GenAI/RL/Graphs/Anomalien/Process Mining (mit Beispielen). citeturn11view0turn4search13turn6search19  
4. Referenzarchitektur (Daten→Modelle→Orchestrierung→Kontrollen). citeturn10view1  
5. Process Mining als „Discovery“‑Tool (Bottlenecks/Varianten). citeturn4search16turn16search3  
6. GenAI im Unternehmen: typische Use Cases + Grenzen (Evidence, XAI, Risiko). citeturn11view1turn0search4  
7. Recht & Governance: AI Act, DSGVO Art. 22, BetrVG § 87. citeturn10view1turn5search1turn5search0  
8. Prozess‑Deep Dive: Customer Service RAG (Metriken, Guardrails) – Beispiel Telekom. citeturn17view2  
9. Prozess‑Deep Dive: Manufacturing predictive maintenance – Beispiel Siemens. citeturn17view0  
10. Prozess‑Deep Dive: Claims Automation mit Agenten – Beispiel Allianz. citeturn17view3  
11. Tooling: Vendor vs. Open Source (Entscheidungskriterien). citeturn16search1turn14search0  
12. Roadmap für den Mittelstand (Gantt + Gatekeeper). citeturn10view1turn0search1  
13. Übungsbriefing: Gruppenarbeit „AI in Prozess X“ (Rubrik, Deliverables).  
14. Wrap‑up: KPI‑basierte Skalierung & „Operating Model“.

### Unterrichtsablauf als Lehrplan

**Doppelstunde (90 Minuten):**

- 0–10: Einstieg über reale Zahlen (Deutschland) und Regulatorik‑Rahmen. citeturn9view0turn10view1  
- 10–30: Taxonomie + Referenzarchitektur (Mermaid‑Diagramm diskutieren).  
- 30–55: Fallstudie „Customer Service RAG“ (Telekom) + Qualität/Evaluierung/Transparenz. citeturn17view2turn10view1  
- 55–80: Gruppenarbeit: Prozess wählen, Steckbrief ausfüllen (1 Seite) + ein Mermaid‑Workflow.  
- 80–90: Kurzpräsentationen (je 2 Minuten) + Peer‑Feedback nach Rubrik.

**Hausaufgabe (Projekt‑Mini‑Case, 1 Woche):**  
Studierende erstellen für einen Prozess (z. B. AP, Procurement, IT) ein 4‑seitiges Konzept: Use case → Daten → KPI → Risiko/Mitigation → Tooling → Rolloutplan. Erwartet wird explizite AI‑Act/DSGVO/BR‑Einordnung. citeturn10view1turn5search1turn5search0

### Prüfungs- und Assessmentfragen

**Kurzantwort (Konzept):**
1. Erläutern Sie den Unterschied zwischen RPA und „intelligenter“ Automatisierung mit ML/GenAI und nennen Sie je ein Prozessbeispiel. citeturn4search8turn11view1  
2. Warum ist Process Mining häufig ein sinnvoller erster Schritt vor Modellbau? citeturn4search16turn4search13  
3. Welche Kernanforderungen (mindestens 4) sind für Hochrisiko‑KI im AI Act besonders relevant (z. B. Datenqualität, Logging, Human Oversight)? citeturn10view1  
4. Wann ist Art. 22 DSGVO typischerweise zu prüfen und welche Schutzmaßnahmen sind naheliegend? citeturn5search1turn5search13  
5. Warum ist § 87 Abs. 1 Nr. 6 BetrVG bei KI‑gestützten HR‑ oder IT‑Systemen praktisch relevant? citeturn5search0

**Anwendungsaufgabe (Design):**
6. Entwerfen Sie eine Architektur für einen Customer‑Service‑Copilot mit RAG: Datenfluss, Guardrails, KPIs, Evaluationsplan, Handover‑Strategie. citeturn0search4turn17view2turn10view1  
7. Definieren Sie für Predictive Maintenance (a) Failure‑Mode‑Katalog, (b) Datenanforderungen, (c) KPI‑Set, (d) CMMS‑Integration. Nutzen Sie das Siemens‑Beispiel als Referenz. citeturn17view0  

**Kritische Reflexion (Ethik/Compliance):**
8. Nennen Sie drei typische Failure Modes von GenAI in Unternehmensprozessen (z. B. Halluzination, Prompt Injection, Data Leakage) und ordnen Sie jeweils eine technische und eine organisatorische Mitigation zu. citeturn0search4turn12search10turn12search2  

**Bewertungsrubrik (für Projektabgaben, kurz):**  
(1) Problem-/Prozessklarheit, (2) Datenrealismus, (3) KPI‑Kohärenz, (4) Risiko‑/Compliance‑Tiefe, (5) Umsetzbarkeit/Operating Model, (6) Qualität des Workflow‑Diagramms und Kontrollpunkte. citeturn10view1turn0search1