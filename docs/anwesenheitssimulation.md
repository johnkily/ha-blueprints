# Anwesenheitssimulation im Urlaub

*[English version](en/anwesenheitssimulation.md)*

*📰 Im Blog: [Anwesenheitssimulation im Urlaub mit Home Assistant](https://kilysworld.com/2026/12/11/anwesenheitssimulation-fuer-den-urlaub-mit-home-assistant/) – wie wir das im Alltag nutzen, mit Fotos*

<!-- getestet -->*✅ Getestet auf unserer Test-Instanz (Home Assistant 2026.12.3) am 22.12.2026*<!-- /getestet -->

Solange euer Urlaubsmodus an ist, sieht das Haus abends bewohnt aus. Nach Sonnenuntergang geht ein erstes Licht an, etwas später ein zweites, und die Rollos schließen. Am späten Abend gehen die Lichter zeitversetzt wieder aus, morgens öffnen sich die Rollos. Jeder Schritt kommt jeden Tag ein paar Minuten später, damit es nicht nach Zeitschaltuhr aussieht.

Den Urlaubsmodus selbst schaltet ihr von Hand oder mit dem Blueprint [Urlaubsmodus automatisch einschalten](urlaubsmodus.md). Der schaltet ihn ein, wenn ihr abends alle weit weg seid, und wieder aus, wenn jemand heimkommt.

## Was du brauchst

| | |
|---|---|
| **Schalter-Helfer „Urlaubsmodus“** | *Einstellungen → Geräte & Dienste → Helfer → Helfer erstellen → Schalter*. Habt ihr schon einen, nehmt den. |
| **Ein oder zwei Lichter** | jedes Licht oder jede Steckdose in Home Assistant, z. B. Hue-Lampen oder ein Streifen am [WLED-Controller](https://www.amazon.de/dp/B0D8LKXTTK?tag=elcamdob-21)\* |
| **Rollos** *(optional)* | alles, was in Home Assistant als Rollo erscheint (`cover.…`), z. B. mit einem [Shelly Plus 2PM](https://www.amazon.de/dp/B0B33R523C?tag=elcamdob-21)\* |

## 1. Blueprint importieren

[![Importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fjohnkily%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flicht%2Fanwesenheitssimulation.yaml)

## 2. Automation anlegen

*Einstellungen → Automationen & Szenen → Blueprints* → **Anwesenheitssimulation im Urlaub**.

| Feld | Was eintragen |
|---|---|
| Urlaubsmodus | euer Schalter-Helfer |
| Erstes Licht | ein Raum, in dem ihr abends wirklich sitzt, von der Straße aus sichtbar |
| Erstes Licht an | Minuten nach Sonnenuntergang, Vorgabe 15 |
| Zweites Licht | kommt später dazu, zum Beispiel oben |
| Zweites Licht und Rollos nach | Vorgabe 45 Minuten nach dem ersten Licht |
| Rollos | schließen mit dem zweiten Licht, öffnen morgens |
| Licht aus um | Vorgabe 22:45, das zweite Licht folgt nach *Zweites Licht aus nach* (Vorgabe 20 Minuten) |
| Rollos auf um | Vorgabe 07:30 |
| Zufall | Vorgabe 15 Minuten: Jeder Schritt kommt bis zu so viel später, jeden Tag anders |
| Rollos öffnen, wenn der Urlaubsmodus endet | Vorgabe an |

**Unser Rat:** Nehmt Räume und Zeiten, die zu eurem echten Abend passen. Wer sonst um 22 Uhr ins Bett geht, lässt das Licht nicht bis Mitternacht brennen.

## Gut zu wissen

- **Später Start:** Geht der Urlaubsmodus erst am Abend an, etwa um 21 Uhr durch den Urlaubsmodus-Blueprint, holt die Simulation den Abend sofort nach. Liegt der Start nach *Licht aus um*, bleibt es für diesen Abend dunkel.
- **Urlaub zu Ende:** Die Rollos, die noch zu sind, öffnen sich. Die Lichter bleiben, wie sie sind, wer abends heimkommt, steht also nicht plötzlich im Dunkeln.
- **Endet der Urlaubsmodus mitten in der Simulation,** bricht sie ab. Es geht kein weiteres Licht mehr an.
- **Morgens** gehen auch Lichter aus, die über Nacht an geblieben sind.
- **Licht aus nach Mitternacht?** Geht, zum Beispiel 00:30. Dann gilt die Zeit für die Nacht nach dem Abend.

## Klappt nicht?

| Problem | Lösung |
|---|---|
| Abends passiert nichts | Ist der Urlaubsmodus an? *Automation → Traces* zeigt, ob sie zum Sonnenuntergang gelaufen ist. |
| Rollos schließen nicht | Lassen sie sich in Home Assistant von Hand schließen? Der Blueprint schickt den normalen Befehl „Schließen“. |
| Licht geht zu früh oder zu spät an | *Erstes Licht an* ist relativ zum Sonnenuntergang. Im Sommer ist der viel später als im Winter, das ist Absicht. |

**Klappt es nicht?** [Hier melden](https://github.com/johnkily/ha-blueprints/issues/new?template=fehler.yml&baustein=Anwesenheitssimulation%20im%20Urlaub) – mit Home-Assistant-Version und Trace kann ich am schnellsten helfen. <!-- melden -->


**Gefällt dir der Blueprint?** Ein ⭐ auf [GitHub](https://github.com/johnkily/ha-blueprints) hilft anderen, ihn zu finden – und Fragen oder Wünsche gern als [Issue](https://github.com/johnkily/ha-blueprints/issues) oder unter [Ideen](https://github.com/johnkily/ha-blueprints/discussions/categories/ideas).

---

**Hat's geklappt?** Dann freue ich mich über einen [Kaffee oder Tee auf Ko-fi 🍵](https://ko-fi.com/johnkily).

*Mit \* gekennzeichnete Links sind Affiliate-Links. Kaufst du darüber, bekomme ich eine kleine Provision, für dich ändert sich am Preis nichts. Als Amazon-Partner verdiene ich an qualifizierten Verkäufen.*
