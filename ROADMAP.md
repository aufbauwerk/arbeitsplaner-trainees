# AufBauWerk – Project Masterplan

Stand: 04.12.2026

## Vision

Ein digitales Arbeitsorganisationssystem für PM-Service: Trainees arbeiten selbstständig mit persönlichen Tagesplänen; die Arbeitsanleitung behält den Überblick und kann flexibel umplanen.

## Systemarchitektur

```mermaid
flowchart TD
 A[AufBauWerk] --> B[Persönlicher Tagesplan]
 A --> C[Gesamtübersicht]
 A --> D[Arbeitsplanung]
 A --> E[Verwaltung]
 B --> F[Python – Geschäftslogik]
 C --> F
 D --> F
 E --> F
 F <--> G[SQL – Zentrale Datenbank]
 H[Server und Zugriffsschutz] --- A
```

## Aktuelle Main Quest

V2 Gesamtübersicht V1.2 kurz übersprungen


## Entwicklungsroadmap

### V1.0 – Basis-Tagesplaner
- [x] Excel-Daten einlesen
- [x] Personen und Aufgaben filtern
- [x] Kalenderwoche berechnen
- [x] Persönlichen Tagesplan chronologisch anzeigen



### V1.1 – Interaktiver Tagesplaner
- [x] Aufgaben abhaken
- [x] Fortschrittsanzeige
- [x] Arbeitsblöcke gruppieren
- [x] Vorherige und spätere Aufgaben anzeigen
- [x] Live-Uhr und Pausen-Countdown
- [ ] Einzelaufgaben ohne Expander
- [ ] Flexible Aufgaben jederzeit erreichbar machen
- [ ] Fixtermine separat ohne Checkbox anzeigen und aus Fortschritt ausschließen
- [ ] Individuelle Arbeitszeiten berücksichtigen
- [ ] Feierabend-Countdown
- [ ] Automatischer Arbeitsblockwechsel
- [ ] Pausen- und Wochenendlogik absichern
- [ ] Code- und Gerätetests (iPad, TV)



### V1.2 – Dauerhafte Speicherung
- [ ] Datenbankstruktur entwickeln
- [ ] Aufgabenstatus dauerhaft speichern (Person, Datum, stabile Aufgaben-ID)
- [ ] Status nach Neuladen und Neustart wiederherstellen
- [ ] Mehrere Tablets synchronisieren
- [ ] Gleichzeitige Zugriffe testen



### V2.0 – Gesamtübersicht
- [ ] Alle Mitarbeiter anzeigen
- [ ] Aktuelle Aufgaben und Fixtermine anzeigen
- [ ] Gesamtfortschritt berechnen
- [ ] Teamfilter
- [ ] Zeitstrahl und Wochenübersicht


### V2.1 – Anwesenheit und Kapazitäten
- [ ] Anwesenheit erfassen
- [ ] Abwesenheiten verwalten
- [ ] Verfügbare Mitarbeiter ermitteln
- [ ] Arbeitskapazitäten berechnen


### V3.0 – Verwaltung
- [ ] Mitarbeiter hinzufügen und deaktivieren
- [ ] Aufgaben erstellen und umbenennen
- [ ] Arbeitszeiten bearbeiten
- [ ] Teams und Kurse verwalten
- [ ] Stammpläne bearbeiten
- [ ] Änderungsverlauf speichern


### V3.1 – Dynamische Arbeitsplanung
- [ ] Aufgaben zeitlich verschieben
- [ ] Aufgaben neu zuteilen
- [ ] Spontane Ausfälle umplanen
- [ ] Überschneidungen erkennen
- [ ] Geeignete Vertretungen vorschlagen
- [ ] Stammplanung und einmalige Tagesänderungen trennen


### V4.0 – Produktivbetrieb
- [ ] Zentralen Server einrichten
- [ ] Benutzeranmeldung
- [ ] Rollen und Zugriffsrechte
- [ ] Automatische Backups und Wiederherstellung testen
- [ ] Systemtests mit mehreren Geräten
- [ ] Datenschutz und Betriebsfreigabe


## Geschäftsregeln

- Pro Woche nur ein Stammteam pro Person; keine unzulässigen teamübergreifenden Aufgaben.
- Überschneidungen sichtbar machen.
- Housekeeping jede Woche für alle berücksichtigen.
- Stammaufgaben bei Springer-Einsätzen und Meetings nicht automatisch löschen.
- Fixtermine sind keine abhakbaren Aufgaben.
- Einmalige Umplanungen verändern nicht automatisch die Stammplanung.
- Vertretungsvorschläge berücksichtigen Team, Arbeitszeit, Qualifikation und Kapazität; Entscheidung durch Arbeitsanleitung.