# Birdy – Greifvogel-Tagebuch

Eine Web-App zur täglichen Dokumentation von Greifvögeln: Gewicht, Futter, Aktivität, Stimmung, Wetter, Fotos und Kommentare – mit CSV-Export für spätere Auswertungen.

## Funktionen

- **Vögel anlegen** mit Foto, Art, Geschlecht, **Kammergewicht / Mausergewicht** und **Fluggewicht** als Grundlage fürs Gewichtsmanagement
- **Tägliche Einträge**
  - Gewicht und Wiegezeitpunkt (morgens, vor/nach dem Flug, abends)
  - Aktivität: Ruhetag, Federspiel, Jagdtraining, Freiflug, Freie Folge, Beizjagd, Beizjagd mit Beute
  - Futter (Art, Gramm, Stückzahl, mehrere Sorten pro Tag)
  - Stimmung: gut gelaunt, ruhig, aufmerksam, jagdfreudig, zögert bei der Jagd, grummelig, aggressiv, nervös, träge, …
  - Wetter: automatisch über AccuWeather (Temperatur, gefühlte Temperatur, Wind, Niederschlag, Bewölkung, Wetterwarnungen) oder manuell
  - Fotos und freier Kommentar
- **Übersicht**: aktuelles Gewicht, Veränderung, Abstand zum Kammer- und Fluggewicht (g und %), Futter der letzten 7 Tage, Kälte-Hinweis
- **Diagramm**: Gewichtsverlauf mit Kammer- und Fluggewicht-Linie und Futterbalken
- **CSV-Export** (Semikolon-getrennt, Excel-tauglich) mit allen Feldern

## Technik

Eine einzelne Datei `index.html` (HTML/CSS/JS, keine Abhängigkeiten). Sie läuft als Claude-Artifact und nutzt dort:

| Capability | Wofür |
|---|---|
| `db` | Speichern von Vögeln (`birds`), Einträgen (`entries`) und Einstellungen (`settings/main`) |
| `assets` | Fotos |
| `mcp` (AccuWeather) | Wetterabruf: `widgets-search-claude`, `widgets-current-claude` |
| `downloads` | CSV-Datei speichern |

Außerhalb von Claude öffnet sich die Seite auch im Browser. Dort werden Daten aber nur im Speicher gehalten, und Fotos und Wetterabruf sind nicht verfügbar.

## CSV-Spalten

Vogel, Art, Geschlecht, Datum, Uhrzeit, Wiegezeitpunkt, Gewicht_g, Diff_zur_letzten_Wiegung_g, Kammergewicht_g, Diff_zum_Kammergewicht_g, Prozent_vom_Kammergewicht, Fluggewicht_g, Diff_zum_Fluggewicht_g, Aktivitaet, Futter_gesamt_g, Futter_Stueck, Futter_Details, Stimmung, Temperatur_C, Gefuehlt_C, Luftfeuchte_pct, Wind, Niederschlag, Himmel, Wetterlage, Wetterwarnung, Wetterquelle, Ort, Fotos_Anzahl, Kommentar
