from datetime import date, datetime
import streamlit
import pandas
from streamlit_calendar import calendar
import planner
import pdf_export

streamlit.set_page_config(
    page_title="AufBauWerk | Mein Arbeitstag",
    layout="centered"
)

wochentage = [
    "Montag", "Dienstag", "Mittwoch",
    "Donnerstag", "Freitag", "Samstag", "Sonntag"
]


@streamlit.fragment(run_every = "1s")
def header():
    jetzt = datetime.now()
    pausen_text = planner.pausenstatus(
        wochentage[jetzt.weekday()],jetzt
    )
    
    datum_text = f"{wochentage[jetzt.weekday()]}, {jetzt.strftime('%d.%m.%Y')}"

    streamlit.html(f"""
    <style>
        .block-container {{
            max-width: 1000px;
            padding-top: 5rem;
            padding-bottom: 3rem;
        }}

        .aw-header {{
            background: #FFFFFF;
            color: #26323D;
            border-bottom: 4px solid #EB7154;
            padding: 8px 0 24px 0;
            margin-bottom: 24px;
            font-family: inherit;
        }}

        .aw-top {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid #E5E5E5;
            padding-bottom: 20px;
            margin-bottom: 28px;
        }}

        .aw-brand {{
            border-left: 5px solid #EB7154;
            padding-left: 12px;
            font-size: 24px;
            font-weight: 800;
            letter-spacing: -0.8px;
        }}

        .aw-service {{
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 2px;
            color: #65717C;
        }}

        .aw-main {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 20px;
        }}

        .aw-date {{
            font-size: 16px;
            color: #65717C;
            margin-bottom: 6px;
        }}

        .aw-title {{
            font-size: clamp(30px, 5vw, 48px);
            font-weight: 800;
            letter-spacing: -1.5px;
            line-height: 1.15;
            color: #26323D;
            margin: 0;
            padding: 0;
        }}

        .aw-subtitle {{
            font-size: 17px;
            color: #65717C;
            margin-top: 8px;
        }}

        .aw-clock-box {{
            background: #F4F4F4;
            padding: 16px 24px;
            text-align: center;
            border-radius: 6px;
        }}

        .aw-clock {{
            font-size: 64px;
            font-weight: 700;
            line-height: 1.1;
            font-variant-numeric: tabular-nums;
            letter-spacing: -1px;
        }}

        .aw-clock-label {{
            font-size: 10px;
            font-weight: 700;
            letter-spacing: 2px;
            color: #65717C;
            margin-top: 6px;
        }}


        div[data-testid="stExpander"] summary {{
            padding: 18px;
            font-weight: 600;
        }}

        div[data-testid="stCheckbox"] {{
            padding: 10px 0;
        }}
    </style>

    <header class="aw-header">

        <div class="aw-top">
            <div class="aw-brand">AufBauWerk.</div>
            <div class="aw-service">PM-SERVICE</div>
        </div>

        <div class="aw-main">

            <div>
                <div class="aw-date">{datum_text}</div>
                <h1 class="aw-title">Mein Arbeitstag.</h1>
                <div class="aw-subtitle">
                    Alles Wichtige auf einen Blick.
                </div>
            </div>

            <div class="aw-clock-box">
                <div class="aw-clock">
                    {jetzt.strftime("%H:%M:%S")}
                </div>
                <div style="font-size: 24px; color: #EB7154;">
                    {pausen_text}
                </div>
                <div class="aw-clock-label">UHRZEIT</div>
            </div>

        </div>

    </header>
    """)
header()




if "aufgabenstatus" not in streamlit.session_state:
    streamlit.session_state["aufgabenstatus"] = {}

# Person und Daten auswählen
person = streamlit.selectbox("Trainee bitte auswählen",
                             planner.person,
                             filter_mode = None,
                             index = None,
                             placeholder = ""
                             )
if person is None:
    streamlit.stop()


heute = date.today()
tag = wochentage[heute.weekday()]
kw = heute.isocalendar().week
if kw % 2 == 0:
    woche = "gerade"
else:
    woche = "ungerade"

tagesplan = planner.tagesplan_fuer_datum(person, heute)
pausen = planner.pausenzeiten(tag)
pausen_liste = list(pausen.items())
anzahl_bloecke = len(pausen) + 1
bloecke = list(range(1, anzahl_bloecke + 1)) + [98, 99]

def zeige_pause(name, beginn, ende):
    with streamlit.container(border=True):
        streamlit.write(f"☕ **{name}spause**")
        streamlit.caption(f"{beginn.strftime('%H:%M')}–{ende.strftime('%H:%M')}")


flexible_aufgaben, _ = planner.aufgaben_zeit_filter(tagesplan)

# Kalender konfigurieren
calendar_options = {
    "initialView": "timeGridDay",
    "slotMinTime": "07:00:00",
    "slotMaxTime": "17:00:00",
    "headerToolbar": {
        "left": "prev,next today",
        "center": "title",
        "right": "timeGridDay,timeGridWeek"
    }
}

# Benutzeroberfläche
gruppen = planner.gruppiere_aufgaben(tagesplan,tag)
@streamlit.fragment
def zeige_tagesplan():
    aktuelle_uhrzeit = datetime.now().time()
    aktueller_block = planner.bestimme_arbeitsblock(aktuelle_uhrzeit,tag)
    print(aktueller_block)

    gesamtzahl_aufgaben = len(tagesplan)
    gesamtzahl_erledigt = 0

    for index in tagesplan.index:
        key = f"{person}-{heute}-{index}"
        status = streamlit.session_state["aufgabenstatus"].get(key, False)
        gesamtzahl_erledigt += status

    fortschrittsbalken = streamlit.empty()


    def speichere_status(key):
        streamlit.session_state["aufgabenstatus"][key] = streamlit.session_state[key]
        
    vorherige_anzeigen = streamlit.toggle("Vorherige Aufgaben anzeigen")
    aufgaben_container = streamlit.container()
    spaetere_anzeigen = streamlit.toggle("Spätere Aufgaben anzeigen")

    with aufgaben_container:
        for block in bloecke:
            if block < aktueller_block and not vorherige_anzeigen:
                continue

            if block > aktueller_block and not spaetere_anzeigen:
                continue

            for (arbeitsblock, bereich), aufgaben in gruppen:
                if arbeitsblock != block:
                    continue

                anzahl_aufgabe = len(aufgaben)
                anzahl_erledigt = 0
                for index in aufgaben.index:
                    key = f"{person}-{heute}-{index}"
                    status = streamlit.session_state["aufgabenstatus"].get(key, False)

                    anzahl_erledigt += status
                #gesamtzahl_erledigt += anzahl_erledigt
                
                gruppen_key = f"gruppe-{person}-{heute}-{arbeitsblock}-{bereich}"

                with streamlit.expander(
                    f"{bereich} {anzahl_erledigt}/{anzahl_aufgabe}",
                    expanded = streamlit.session_state.get(gruppen_key,False),
                    key = gruppen_key,
                    on_change= "rerun"
                    ):

                    for index,row in aufgaben.iterrows():
                            
                        startzeit = row["Von"]
                        endzeit = row["Bis"]

                        if pandas.isna(startzeit):
                            startzeit = "Flexibel"
                        else:
                            startzeit = startzeit.strftime("%H:%M")

                        if pandas.isna(endzeit):
                            endzeit = "Flexibel"
                        else:
                            endzeit = endzeit.strftime("%H:%M")


                        key = f"{person}-{heute}-{index}"
                        
                        erledigt = streamlit.checkbox(
                            f"{startzeit}-{endzeit} | {row['Aufgabe']}",
                        key=key,
                        value = streamlit.session_state["aufgabenstatus"].get(key,False),
                        on_change = speichere_status,
                        args = (key,)
                        )
    if gesamtzahl_aufgaben > 0:
        fortschrittsbalken.progress(
            gesamtzahl_erledigt / gesamtzahl_aufgaben,
            text=f"{gesamtzahl_erledigt} von {gesamtzahl_aufgaben} Aufgaben erledigt",
        )

zeige_tagesplan()

pdf_tag = streamlit.selectbox(
    "Wochentag für PDF",
    wochentage[:5],
    index=min(heute.weekday(), 4)
)
pdf_daten = pdf_export.erstelle_pdf(
    person, pdf_tag, woche
)

with streamlit.expander("PDF-Vorschau"):
    streamlit.pdf(pdf_daten, height=700)

    streamlit.download_button(
        label="PDF herunterladen",
        data=pdf_daten,
        file_name=f"Tagesplan_{person}_{pdf_tag}.pdf",
        mime="application/pdf"
    )

