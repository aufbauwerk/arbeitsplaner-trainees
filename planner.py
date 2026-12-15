from datetime import datetime, timedelta, time
import daten
import pandas

# Auswahlmöglichkeiten
person = daten.aufgabe["Person"].dropna().unique()
tag = daten.aufgabe["Tag"].dropna().unique()
woche = daten.aufgabe["Woche"].dropna().unique()

WOCHENTAGE = [
    "Montag", "Dienstag", "Mittwoch", "Donnerstag",
    "Freitag", "Samstag", "Sonntag"
]


def erstelle_tagesplan(person, tag, woche):
    person_filter = daten.aufgabe["Person"] == person
    tag_filter = daten.aufgabe["Tag"] == tag
    woche_filter = daten.aufgabe["Woche"] == woche

    tagesplan = daten.aufgabe[
        person_filter & tag_filter & woche_filter
    ].sort_values(["Von", "Bis"])
    return tagesplan


def erstelle_personenplan(person):
    person_filter = daten.aufgabe["Person"] == person
    return daten.aufgabe[person_filter]


def aufgaben_zeit_filter(tagesplan):
    start_fehlt = tagesplan["Von"].isna()
    ende_fehlt = tagesplan["Bis"].isna()
    zeit_fehlt = start_fehlt | ende_fehlt

    flexible_aufgaben = tagesplan[zeit_fehlt]
    fixe_aufgaben = tagesplan[~zeit_fehlt]
    return flexible_aufgaben, fixe_aufgaben

def kategorisiere_aufgaben(tagesplan):
    tagesplan = tagesplan.copy()

    besondere_bereiche = [
        "Kurs / Wochenfixpunkt",
        "Office-Kurs",
        "LPT"
    ]

    tagesplan["Typ"] = "Aufgabe"

    tagesplan.loc[
        tagesplan["Bereich"].isin(besondere_bereiche),
        "Typ"
    ] = "Kurs"

    return tagesplan

def pausen_als_dataframe(tag):
    return pandas.DataFrame([
        {
            "Von": beginn,
            "Bis": ende,
            "Aufgabe": f"{name}spause",
            "Typ": "Pause"
        }
        for name, (beginn, ende) in pausenzeiten(tag).items()
    ])

def pausenzeiten(tag):
    vormittag = ("09:45", "10:00")
    nachmittag = ("14:15", "14:30")
    

    mittag = {
        "Montag": ("12:00", "13:00"),
        "Dienstag": ("12:00", "13:00"),
        "Mittwoch": ("11:30", "12:30"),
        "Donnerstag": ("12:00", "13:00"),
        "Freitag": ("11:30", "12:00")
    }

    pausen = {
        "Vormittag": vormittag,
        "Mittag": mittag[tag]
    }

    if tag != "Freitag":
        pausen["Nachmittag"] = nachmittag

    for name, (beginn, ende) in pausen.items():
        beginn = time.fromisoformat(beginn)
        ende = time.fromisoformat(ende)
        pausen[name] = (beginn, ende)
    return pausen

def naechste_pause(tag, uhrzeit):
    pausen = pausenzeiten(tag)

    for name, (beginn, ende) in pausen.items():
        if uhrzeit < ende:
            return name, beginn, ende

    return None

def pausenstatus(tag, jetzt):
    pause = naechste_pause(tag, jetzt.time())

    if pause is None:
        return "Keine weitere Pause"

    name, beginn, ende = pause

    if jetzt.time() < beginn:
        zielzeit = datetime.combine(jetzt.date(), beginn)
        differenz = zielzeit - jetzt
        minuten = int(differenz.total_seconds() / 60)

        return f"Pause in {minuten} Min."

    else:
        zielzeit = datetime.combine(jetzt.date(), ende)
        differenz = zielzeit - jetzt
        minuten = int(differenz.total_seconds() / 60)

        return f"Jetzt Pause – noch {minuten} Min."

def bestimme_arbeitsblock(aufgabenbeginn, tag): 
    pausen = pausenzeiten(tag)
    #wenn aufgabe keinen start hat 
    if pandas.isna(aufgabenbeginn):
        return 99
    #aufgaben filtern und den blöcken vor zwischen bzw nach der pause zuordnen
    for blocknummer, pause in enumerate(pausen.values(), start=1):
        pausenbeginn = pause[0]
        pausenende = pause[1]
        if aufgabenbeginn < pausenbeginn:
            return blocknummer
        if pausenbeginn <= aufgabenbeginn < pausenende:
            return 98
    return len(pausen) + 1


def gruppiere_aufgaben(tagesplan, tag):
    tagesplan = tagesplan.copy()
    tagesplan["Arbeitsblock"] = tagesplan["Von"].apply(
        bestimme_arbeitsblock,
        tag = tag
    )
    return tagesplan.groupby(
        ["Arbeitsblock", "Bereich"], 
        dropna=False, 
        sort = False
        )



def tagesplan_fuer_datum(person, datum):
    tag = WOCHENTAGE[datum.weekday()]
    kw = datum.isocalendar().week

    if kw % 2 == 0:
        wochentyp = "gerade"
    else:
        wochentyp = "ungerade"

    return erstelle_tagesplan(person, tag, wochentyp)


def erstelle_kalender_events(person, startdatum, anzahl_tage=28):
    calendar_events = []

    for tagesabstand in range(anzahl_tage):
        kalenderdatum = startdatum + timedelta(days=tagesabstand)
        tagesplan = tagesplan_fuer_datum(person, kalenderdatum)
        _, fixe_aufgaben = aufgaben_zeit_filter(tagesplan)

        for index, row in fixe_aufgaben.iterrows():
            calendar_events.append({
                "title": row["Aufgabe"],
                "start": datetime.combine(kalenderdatum, row["Von"]).isoformat(),
                "end": datetime.combine(kalenderdatum, row["Bis"]).isoformat()
            })

    return calendar_events


