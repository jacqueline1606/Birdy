# Birdy – Greifvogel-Tagebuch

Tägliche Dokumentation von Greifvögeln: Gewicht, Futter, Aktivität, Stimmung, Wetter, Fotos und Kommentare – mit CSV-Export für spätere Auswertungen. Läuft als Android-App (APK) und als Web-App in Claude.

## Android-App installieren

1. Auf dem Handy die neueste Version öffnen: **Releases → birdy.apk** (https://github.com/jacqueline1606/Birdy/releases/latest)
2. `birdy.apk` herunterladen und öffnen. Beim ersten Mal fragt Android, ob dein Browser Apps installieren darf – einmal erlauben.

### Updates

Jede Änderung auf `main` baut über GitHub Actions automatisch eine neue, signierte APK und veröffentlicht sie als Release (`v1.0.<Build-Nummer>`). Beim Start prüft die App, ob es eine neuere Version gibt, und zeigt dann **„Update laden“**. Die neue APK installiert sich über die alte, deine Daten bleiben erhalten.

> Der automatische Update-Hinweis braucht ein **öffentliches** Repository, weil die App sonst die Release-Liste nicht lesen kann. Bei einem privaten Repository findest du Updates über den Link „Updates auf GitHub“ unten in der App (mit GitHub-Login).

### Daten in der App

- Alles wird **nur auf dem Handy** gespeichert (IndexedDB), auch die Fotos. Es ist kein Konto nötig, und die App funktioniert offline (Wetterabruf ausgenommen).
- **Sicherung:** Exportiere regelmäßig mit „CSV exportieren“ und speichere die Datei z. B. in Google Drive. Fotos sind nicht in der CSV enthalten.
- **Umzug / Wiederherstellen:** „CSV importieren“ liest eine Birdy-CSV wieder ein, auch eine aus der Claude-Version. Doppelte Einträge werden übersprungen.
- **Wetter:** Kommt kostenlos und ohne Konto von [Open-Meteo](https://open-meteo.com) (Daten u. a. vom Deutschen Wetterdienst). Den Ort suchst du einmal aus.

## Funktionen

- **Vögel** mit Foto, Art, Geschlecht, **Kammergewicht / Mausergewicht** und **Fluggewicht**
- **Einträge:** Gewicht und Wiegezeitpunkt, Aktivität (Ruhetag, Federspiel, Jagdtraining, Freiflug, Freie Folge, Beizjagd, Beizjagd mit Beute), Futter, Stimmung, Wetter, Fotos, Kommentar
- **Übersicht:** aktuelles Gewicht, Veränderung, Abstand zum Kammer- und Fluggewicht (g und %), Futter der letzten 7 Tage, Kälte-Hinweis
- **Diagramm:** Gewichtsverlauf mit Kammer- und Fluggewicht-Linie und Futterbalken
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

## Signaturschlüssel (einmalig einrichten)

Android installiert ein Update nur, wenn es mit **demselben Schlüssel** signiert ist wie die installierte App. Der Build braucht deshalb zwei Repository-Secrets (*Settings → Secrets and variables → Actions*):

| Secret | Inhalt |
|---|---|
| `KEYSTORE_BASE64` | Die Keystore-Datei (`birdy-release.jks`, Alias `birdy`) als Base64 |
| `KEYSTORE_PASSWORD` | Passwort von Keystore und Schlüssel |

Schlüssel erzeugen und hinterlegen (mit installiertem Java und GitHub CLI):

```bash
keytool -genkeypair -keystore birdy-release.jks -alias birdy -keyalg RSA -keysize 4096 \
  -validity 36500 -dname "CN=Birdy, C=DE"
base64 -w0 birdy-release.jks | gh secret set KEYSTORE_BASE64 -R jacqueline1606/Birdy
gh secret set KEYSTORE_PASSWORD -R jacqueline1606/Birdy
```

Bewahre `birdy-release.jks` und das Passwort sicher auf (nicht im Repository). Geht der Schlüssel verloren, muss die App deinstalliert und neu installiert werden, und die Daten auf dem Handy gehen dabei verloren (vorher CSV exportieren).

## CSV-Spalten

Vogel, Art, Geschlecht, Datum, Uhrzeit, Wiegezeitpunkt, Gewicht_g, Diff_zur_letzten_Wiegung_g, Kammergewicht_g, Diff_zum_Kammergewicht_g, Prozent_vom_Kammergewicht, Fluggewicht_g, Diff_zum_Fluggewicht_g, Aktivitaet, Futter_gesamt_g, Futter_Stueck, Futter_Details, Stimmung, Temperatur_C, Gefuehlt_C, Luftfeuchte_pct, Wind, Niederschlag, Himmel, Wetterlage, Wetterwarnung, Wetterquelle, Ort, Fotos_Anzahl, Kommentar
