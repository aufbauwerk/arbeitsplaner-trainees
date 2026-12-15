from reportlab.platypus  import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer,
    HRFlowable
)
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from xml.sax.saxutils import escape
from reportlab.lib.styles import ParagraphStyle
from io import BytesIO

import planner
import pandas




AW_ORANGE = colors.HexColor("#EB7154")
AW_DARK = colors.HexColor("#26323D")
AW_GREY = colors.HexColor("#65717C")
AW_LIGHT = colors.HexColor("#F4F4F4")
AW_BORDER = colors.HexColor("#E5E5E5")
AW_WHITE = colors.HexColor("#FFFFFF")
AW_ORANGE_LIGHT = colors.HexColor("#DEEEFB")

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="AWBrand",
    fontName="Helvetica-Bold",
    fontSize=18,
    leading=22,
    textColor=AW_DARK
))

styles.add(ParagraphStyle(
    name="AWTitle",
    fontName="Helvetica-Bold",
    fontSize=28,
    leading=34,
    textColor=AW_DARK
))

styles.add(ParagraphStyle(
    name="AWSubtitle",
    fontName="Helvetica",
    fontSize=12,
    leading=16,
    textColor=AW_GREY
))

styles.add(ParagraphStyle(
    name="AWTask",
    fontName="Helvetica",
    fontSize=11,
    leading=15,
    textColor=AW_DARK
))

# Uhrzeiten formatieren
def formatiere_zeit(zeit):
    if pandas.isna(zeit):
        return "–"
    return zeit.strftime("%H:%M")

def erstelle_pdf(person,tag,woche):

    tagesplan_aufgaben = planner.erstelle_tagesplan(
        person, tag, woche
    )

    pausen_df = planner.pausen_als_dataframe(tag)

    tagesplan = planner.kategorisiere_aufgaben(tagesplan_aufgaben)

    tagesplan = pandas.concat(
        [tagesplan, pausen_df],
        ignore_index=True
    ).sort_values(["Von", "Bis"])


    # Überschrift
    logo_zeilen = [
        ["A", "U", "F", ""],
        ["B", "A", "U", ""],
        ["W", "E", "R", "K"]
    ]

    brand = Table(
        logo_zeilen,
        colWidths=[18, 18, 18, 18],
        rowHeights=[20, 20, 20],
        hAlign="LEFT"
    )

    brand.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 15),
        ("TEXTCOLOR", (0, 0), (-1, -1), AW_DARK),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0)
    ]))



    titel = Paragraph(
        "Mein Arbeitstag.",
        styles["AWTitle"]
    )

    untertitel = Paragraph(
        f"{person} – {tag} – {woche} Woche",
        styles["AWSubtitle"]
    )

    header = Table(
        [[brand, [titel, untertitel]]],
        colWidths=[100, 380],
        hAlign="LEFT"
    )

    header.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0)
    ]))

    trennlinie = HRFlowable(
        width="100%",
        thickness=3,
        color=AW_ORANGE,
        spaceBefore=10,
        spaceAfter=15
    )

    # Tabelleninhalt
    zeilen = [["Von", "Bis", "Aufgabe"]]

    pausen_index = []
    kurs_index = []

    for index, row in tagesplan.iterrows():

        if row["Typ"] == "Pause":
            pausen_index.append(len(zeilen))

        elif row["Typ"] == "Kurs":
            kurs_index.append(len(zeilen))

        zeilen.append([
            formatiere_zeit(row["Von"]),
            formatiere_zeit(row["Bis"]),
            Paragraph(
                escape(str(row["Aufgabe"])),
                styles["AWTask"]
            )
        ])



    # Tabelle erstellen
    tabelle = Table(
        zeilen,
        colWidths=[50, 50, 380],
        repeatRows=1
    )


    # Tabelle formatieren
    tabelle.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, 0),AW_DARK),
        ("TEXTCOLOR", (0, 0), (-1, 0), AW_LIGHT),

        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

        ("VALIGN", (0, 0), (-1, -1), "TOP"),

        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
        [AW_LIGHT,AW_WHITE]),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 10),

        ("LINEBELOW", (0, 0), (-1, -1),
        0.5, AW_BORDER)

    ]))

    for i in pausen_index:
        tabelle.setStyle(TableStyle([
            ("BACKGROUND", (0, i), (-1, i), AW_ORANGE),
            ("TOPPADDING", (0, i), (-1, i), 5),
            ("BOTTOMPADDING", (0, i), (-1, i), 5),
            ("FONTNAME", (0, i), (-1, i), "Helvetica-Bold")
        ]))

    for i in kurs_index:
        tabelle.setStyle(TableStyle([
            ("BACKGROUND", (0, i), (-1, i), AW_ORANGE_LIGHT),
            ("TOPPADDING", (0, i), (-1, i), 5), 
            ("BOTTOMPADDING", (0, i), (-1, i), 5),
            ("FONTNAME", (0, i), (-1, i), "Helvetica-Bold")
        ]))

    # PDF erstellen
    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize = A4,
        leftMargin = 40,
        rightMargin = 40
    )

    pdf.build([
        header,
        trennlinie,
        tabelle
    ])

    return buffer.getvalue()
