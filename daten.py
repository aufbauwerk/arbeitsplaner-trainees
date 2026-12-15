import pandas

file = pandas.ExcelFile("data/Aufbauwerk_Datenbank.xlsx")
aufgabe = file.parse("Aufgaben")