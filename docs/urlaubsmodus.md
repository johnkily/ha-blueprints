# Urlaubsmodus automatisch einschalten

*[English version](en/urlaubsmodus.md)*

*📰 Im Blog: [Urlaubsmodus in Home Assistant automatisch einschalten](https://kilysworld.com/2026/12/09/urlaubsmodus-in-home-assistant-schaltet-sich-selbst-ein-wenn-wir-weit-weg-sind/) – wie wir das im Alltag nutzen, mit Fotos*

<!-- getestet -->*✅ Getestet auf unserer Test-Instanz (Home Assistant 2026.12.0) am 09.12.2026*<!-- /getestet -->

Viele Urlaubsmodi schalten sich erst ein, wenn alle 24 Stunden weg sind. Dann bleibt das Haus am ersten Abend dunkel. Dieser Blueprint prüft deshalb jeden Abend, wie weit ihr von zu Hause weg seid. Sind alle weit genug weg, geht der Urlaubsmodus sofort an. Der 24-Stunden-Weg bleibt als Rückfall, etwa wenn ein Handy keinen Standort liefert. Kommt jemand heim, geht der Urlaubsmodus wieder aus.

Der Blueprint schaltet nur einen Schalter-Helfer. Was im Urlaub passieren soll (Licht an und aus, Rollos, Saugroboter), hängt ihr an diesen Schalter. So bleibt die Simulation so, wie sie zu eurem Haus passt.

## Was du brauchst

| | |
|---|---|
| **Anwesenheit** | Je Person ein Handy mit der Home-Assistant-App, Standortfreigabe an. Unter *Einstellungen → Personen* muss jeder Person ihr Gerät zugeordnet sein. |
| **Schalter-Helfer „Urlaubsmodus“** | *Einstellungen → Geräte & Dienste → Helfer → Helfer erstellen → Schalter* |
| **Schalter-Helfer „Besuch im Haus“** *(empfohlen)* | genauso angelegt, für Haussitter oder Gäste |
| **Handy** | für die Nachricht: die Home-Assistant-App |

## 1. Blueprint importieren

[![Importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fjohnkily%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsicherheit%2Furlaubsmodus.yaml)

## 2. Automation anlegen

*Einstellungen → Automationen & Szenen → Blueprints* → **Urlaubsmodus automatisch einschalten**.

| Feld | Was eintragen |
|---|---|
| Wer muss weg sein | alle Personen, die hier wohnen |
| Urlaubsmodus | euer Schalter-Helfer „Urlaubsmodus“ |
| Weit weg ab | Vorgabe 150 km. Weiter als der Weg zur Arbeit oder zu den Eltern, sonst geht der Urlaubsmodus schon beim Familienbesuch an. |
| Abends prüfen um | Vorgabe 21:00 |
| Nachricht an | wessen Handy Bescheid bekommt; leer = keine Nachricht |
| Auch einschalten nach *(aufklappen)* | Vorgabe 24 Stunden; 0 schaltet diesen Weg ab |
| Nicht einschalten, solange eingeschaltet | der Schalter „Besuch im Haus“ |
| Ausschalten, wenn jemand heimkommt | Vorgabe an |

## 3. Simulation an den Schalter hängen

Eure Automationen für die Anwesenheitssimulation bekommen die Bedingung *Zustand: Urlaubsmodus ist an*. Unser Rat: Nehmt Räume und Zeiten, die zu eurem echten Abend passen, und lasst die Zeiten jeden Tag ein paar Minuten schwanken.

## Was du aufs Handy bekommst

| Fall | Nachricht |
|---|---|
| Abends alle weit weg | 🏖️ **Urlaubsmodus an**: Alle sind weit weg von zu Hause. |
| Lange niemand da | 🏖️ **Urlaubsmodus an**: Seit 24 Stunden ist niemand zu Hause. |
| Jemand kommt heim | 🏡 **Urlaubsmodus aus**: Anna ist wieder zu Hause. |

## Gut zu wissen

- **Die Entfernung kommt aus dem GPS der App.** Home Assistant rechnet sie in der Einheit eures Systems, bei metrisch also in Kilometern.
- **Fehlt einer Person der Standort,** zählt sie abends nicht als weit weg. Der 24-Stunden-Weg greift trotzdem.
- **Neustart von Home Assistant:** Fällt ein Update in den Urlaub, beginnt die Wartezeit für den 24-Stunden-Weg nach dem Neustart von vorn. Die abendliche Prüfung läuft ganz normal weiter.
- **Von Hand geht immer:** Ihr könnt den Schalter auch selbst einschalten, etwa schon beim Losfahren. Der Blueprint schaltet ihn dann nicht noch einmal ein, sondern erst beim Heimkommen wieder aus.

## Klappt nicht?

| Problem | Lösung |
|---|---|
| Geht abends nicht an | *Einstellungen → Personen*: Hat jede Person einen Standort? In *Entwicklerwerkzeuge → Template* zeigt `{{ distance('person.anna') }}` die Entfernung. Ist sie leer, liefert die App keinen Standort. |
| Geht beim Familienbesuch an | *Weit weg ab* höher setzen. |
| Geht nicht an, obwohl alle weg sind | Steht der Schalter „Besuch im Haus“ noch an? |
| Keine Nachricht | Handy unter *Nachricht an* ausgewählt? Im Zweifel unter *Automation → Traces* nachsehen, ob sie gelaufen ist. |

**Klappt es nicht?** [Hier melden](https://github.com/johnkily/ha-blueprints/issues/new?template=fehler.yml&baustein=Urlaubsmodus%20automatisch%20einschalten) – mit Home-Assistant-Version und Trace kann ich am schnellsten helfen. <!-- melden -->


**Gefällt dir der Blueprint?** Ein ⭐ auf [GitHub](https://github.com/johnkily/ha-blueprints) hilft anderen, ihn zu finden – und Fragen oder Wünsche gern als [Issue](https://github.com/johnkily/ha-blueprints/issues) oder unter [Ideen](https://github.com/johnkily/ha-blueprints/discussions/categories/ideas).

---

**Hat's geklappt?** Dann freue ich mich über einen [Kaffee oder Tee auf Ko-fi 🍵](https://ko-fi.com/johnkily).
