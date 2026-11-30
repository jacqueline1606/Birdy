# Birdy – Greifvogel-Tagebuch

Tägliche Dokumentation von Greifvögeln: Gewicht, Atzung, Aktivität, Stimmung, Wetter, Fotos und Kommentare – mit CSV-Export für spätere Auswertungen. Läuft als Android-App (APK) und als Web-App in Claude.

## Web-App (iPhone, Android, Computer)

**https://jacqueline1606.github.io/Birdy/**

Wird bei jedem Build automatisch aktualisiert und lädt online immer die neueste Version. Offline öffnet sich die zuletzt geladene.
Auf dem iPhone: in Safari öffnen → Teilen → „Zum Home-Bildschirm“. Die Daten liegen im jeweiligen Browser bzw. Gerät (Sicherung per CSV).

## Android-App installieren

1. Auf dem Handy herunterladen: **https://jacqueline1606.github.io/Birdy/birdy.apk** (oder Releases → birdy.apk)
2. `birdy.apk` herunterladen und öffnen. Beim ersten Mal fragt Android, ob dein Browser Apps installieren darf – einmal erlauben.

### Updates

Jede Änderung auf `main` baut über GitHub Actions automatisch eine neue, signierte APK und veröffentlicht sie als Release (`v1.0.<Build-Nummer>`). Beim Start prüft die App, ob es eine neuere Version gibt, und zeigt dann **„Update laden“**. Die neue APK installiert sich über die alte, deine Daten bleiben erhalten.

Die App liest dafür `version.json` von der Web-App-Seite.

### Daten in der App

- Alles wird **nur auf dem Handy** gespeichert (IndexedDB), auch die Fotos. Es ist kein Konto nötig, und die App funktioniert offline (Wetterabruf ausgenommen).
- **Sicherung:** Exportiere regelmäßig mit „CSV exportieren“ und speichere die Datei z. B. in Google Drive. Fotos sind nicht in der CSV enthalten.
- **Umzug / Wiederherstellen:** „CSV importieren“ liest eine Birdy-CSV wieder ein, auch eine aus der Claude-Version. Doppelte Einträge werden übersprungen.
- **Wetter:** Kommt kostenlos und ohne Konto von [Open-Meteo](https://open-meteo.com) (Daten u. a. vom Deutschen Wetterdienst). Den Ort suchst du einmal aus.

## Funktionen

- **Vögel** mit Foto, Art, Geschlecht, **Kammergewicht / Mausergewicht** und **Fluggewicht**
- **Einträge:** Gewicht und Wiegezeitpunkt, Aktivität (Ruhetag, Federspiel, Jagdtraining, Freiflug, Freie Folge, Beizjagd, Beizjagd mit Beute), Atzung, Stimmung, Wetter, Fotos, Kommentar
- **Übersicht:** aktuelles Gewicht, Veränderung, Abstand zum Kammer- und Fluggewicht (g und %), Atzung der letzten 7 Tage, Kälte-Hinweis
- **Diagramm:** Gewichtsverlauf mit Kammer- und Fluggewicht-Linie und Atzungsbalken
- **Flugwetter (3 Tage):** Niederschlag, Wind/Böen, Morgens/Mittags/Abends, Sonnenauf-/untergang, Ampel je Tag; Bewertung nach dem Training getrennt nach Wetter (lernt fürs Flugwetter), Motivation und Stimmung des Vogels
- **Reviere:** eigenes Wetter je Revier, vorkommende Wildarten, Rangliste „Bestes Revier“ je Tag
- **Wildarten & Sichtungen:** Aktivitätsbalken für Krähen, Elstern, Tauben, Fasan, Rebhuhn, Enten, Gänse, Hase, Kaninchen, Reh; „Beste Zeit“ zum Jagen/Trainieren; eigene Sichtungen verfeinern die Muster
- **Jagdstil:** Ansitzjäger (bodennah) oder Anwarter (Falken) mit Höhenwetter 200–1000 m (Höhenwind, Thermik, Gewitter, tiefe Wolken)
- **Pflegevögel (Auffangstation):** Stammdaten (Aufnahme, Fundort, Zustand, Diagnose, Tierarzt, Status), Tagescheck mit Gewicht, Atzung, Schmerz, Befinden, Fortschritt und Befund; Medikamentenplan zum Abhaken; Akte mit Röntgenbildern, Arztbriefen und Befunden; **PDF-Patientenbericht** fürs Veterinäramt
- **Erinnerungen an Medikamente:** in der Android-App als geplante Benachrichtigungen (auch bei geschlossener App, mit „Gegeben“-Knopf), in der Web-App solange geöffnet
- **Automatische Sicherung:** täglich/wöchentlich/monatlich, auf Android still in Dokumente/Birdy, in der Web-App mit Hinweis zum Herunterladen; Wiederherstellen aus .json
- **Sprache:** Deutsch oder Englisch (Zahnrad → Darstellung → Sprache). Übersetzungen in `i18n/en.py`, einbauen mit `python3 i18n/build.py`. CSV-Spalten bleiben deutsch.
- **Darstellung:** Farbschemen Leder, Wald, Himmel, Heide, Schiefer, Papier – jeweils hell, dunkel oder automatisch
- **CSV-Export** (Semikolon-getrennt, Excel-tauglich) und **CSV-Import**

## Aufbau

| Datei | Inhalt |
|---|---|
| `index.html` | Die komplette App (HTML/CSS/JS in einer Datei) |
| `capacitor.config.json`, `package.json` | Android-Hülle mit [Capacitor](https://capacitorjs.com) |
| `assets/` | App-Icon und Startbild |
| `.github/workflows/android.yml` | Baut, signiert und veröffentlicht die APK |

`index.html` erkennt, wo sie läuft:

| Umgebung | Speicher | Fotos | Wetter | CSV |
|---|---|---|---|---|
| Android-App | Handy (IndexedDB) | Handy | Open-Meteo | Teilen-Menü |
| Browser | Browser (IndexedDB) | Browser | Open-Meteo | Download |
| Claude-Artifact | Claude `db` | Claude `assets` | AccuWeather-Connector | `downloads` |

## Signaturschlüssel

Android installiert ein Update nur, wenn es mit **demselben Schlüssel** signiert ist wie die installierte App. Der Schlüssel liegt deshalb im (privaten) Repository unter `signing/` (`birdy-release.jks`, Alias `birdy`, Passwort in `signing/passwort.txt`) und wird bei jedem Build verwendet.

- **Nicht löschen oder austauschen.** Ein neuer Schlüssel bedeutet: App deinstallieren und neu installieren, die Daten auf dem Handy gehen dabei verloren (vorher CSV exportieren).
- Das Repository ist öffentlich, damit die Web-App über GitHub Pages läuft. Mit dem Schlüssel könnte theoretisch jemand eine eigene „Birdy“-APK signieren. Installiere Updates deshalb nur über die App selbst oder von https://jacqueline1606.github.io/Birdy/.

## CSV-Spalten

Vogel, Art, Geschlecht, Datum, Uhrzeit, Wiegezeitpunkt, Gewicht_g, Diff_zur_letzten_Wiegung_g, Kammergewicht_g, Diff_zum_Kammergewicht_g, Prozent_vom_Kammergewicht, Fluggewicht_g, Diff_zum_Fluggewicht_g, Aktivitaet, Flugtag_Wetter, Flugtag_Motivation, Flugtag_Stimmung, Flugtag_Beute, Atzung_gesamt_g, Atzung_Stueck, Atzung_Details, Stimmung, Temperatur_C, Gefuehlt_C, Luftfeuchte_pct, Wind, Niederschlag, Himmel, Wetterlage, Wetterwarnung, Wetterquelle, Ort, Revier, Fotos_Anzahl, Schmerz, Fortschritt, Befinden, Befund, Kommentar

Sichtungen werden separat exportiert: Datum, Uhrzeit, Revier, Wildarten, Menge, Nichts_gesehen, Bezug_Sonne, Stunden_zur_Sonne, Temperatur_C, Wind_kmh, Niederschlag_mm


## App-Bundle (Google Play)
Jeder Build legt zusätzlich `birdy.aab` (signiert mit demselben Schlüssel) im Release ab – für den Upload in die Google Play Console. Zum direkten Installieren `birdy.apk` verwenden.
