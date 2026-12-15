# Arbeitsplaner Trainee

**Status: Work in Progress**

## What the project does

Der Aufbauwerk-Planner ist eine interne Webanwendung zur Organisation und Erstellung von individuellen Arbeits- und Tagesplänen.

Die Anwendung befindet sich aktuell in der Entwicklung und ist noch nicht für den Produktivbetrieb freigegeben.

## Why the project is useful

- Vereinfachung der Arbeits- und Aufgabenplanung
- Reduktion des administrativen Aufwands
- Übersichtliche Darstellung individueller Tagespläne
- Bereitstellung von Arbeitsplänen für die Trainees&#x20;
- Erleichterung zukünftiger Planänderungen

## Getting started

### Requirements

- Python 3.12
- Python-Abhängigkeiten gemäß `requirements.txt`
- Separat bereitgestellte Datenbasis (später SQL lite?)

### Installation

```bash
python -m pip install -r requirements.txt
```

### Run the application

```bash
python -m streamlit run app.py
```

Die aktuelle Version verwendet eine Excel-Datei unter `data/Aufbauwerk_Datenbank.xlsx`.

Eine Umstellung auf SQLite ist vorgesehen.



