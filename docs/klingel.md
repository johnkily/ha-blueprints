# Klingel-Blueprint – Schritt für Schritt

*[English version](en/klingel.md)*

*📰 Im Blog: [Smarte Türklingel für 10 € mit Home Assistant](https://kilysworld.com/2025/11/30/die-intelligente-turklingel-fur-unter-10e-wie-ich-mit-einem-vibrationssensor-und-home-assistant-meine-sicherheit-automatisiere/) – wie wir das im Alltag nutzen, mit Fotos*

<!-- getestet -->*✅ Getestet auf unserer Test-Instanz (Home Assistant 2026.12.0) am 06.12.2026*<!-- /getestet -->

Klingelt es, kommt sofort eine Nachricht aufs Handy – mit einem Bild von der Tür, wenn du eine Kamera hast. Dazu braucht es keine neue Video-Klingel: Ein Vibrationssensor am alten Gong reicht.

## Was du brauchst

| | |
|---|---|
| **Sensor** | Irgendetwas, das beim Klingeln „an“ meldet. Am einfachsten: ein **Zigbee-Vibrationssensor**, z. B. ein [Tuya-Vibrationssensor TS0210](https://www.amazon.de/dp/B0G4R5VWXW?tag=elcamdob-21)\* wie bei uns oder der [Vibrationssensor von Aqara](https://www.amazon.de/dp/B07PJT939B?tag=elcamdob-21)\*, mit doppelseitigem Klebeband innen auf den Gong geklebt. Ein smarter Klingeltaster oder ein Kontakt am Klingeltrafo geht genauso. **Schon eine Video-Türklingel?** Ring, Google Nest, UniFi Protect oder Aqara melden das Klingeln als Ereignis (`event.…`, bei Ring z. B. `event.haustuer_ding`). Das kannst du direkt auswählen, ganz ohne Gong-Sensor (Idee von Danilo auf Facebook). |
| **Handy** | Die **Home-Assistant-App** auf jedem Handy, das benachrichtigt werden soll, angemeldet an deinem Home Assistant. |
| **Kamera** *(optional)* | Jede Kamera, die in Home Assistant eingebunden ist. Schwenkbare Kameras kann der Blueprint vorher auf die Tür drehen – bei uns hängt eine [Reolink TrackMix WiFi](https://www.amazon.de/dp/B0B4KB6CTB?tag=elcamdob-21)\* über dem Eingang. |

## 1. Sensor einrichten

1. Sensor in Home Assistant einbinden (Zigbee2MQTT oder ZHA → *Gerät hinzufügen*).
2. Auf den Gong kleben – dort, wo es beim Klingeln am meisten schwingt, meist am Gehäuse neben der Glocke.
3. **Empfindlichkeit** in den Geräteeinstellungen auf *hoch* stellen, falls es sie gibt.
4. Einmal klingeln und unter *Einstellungen → Geräte* prüfen: Der Sensor muss kurz auf **„Erkannt“** springen.

## 2. Blueprint importieren

[![Importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fjohnkily%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fklingel%2Fklingel_handy.yaml)

Knopf antippen → **„Blueprint importieren“**.

## 3. Automation anlegen

*Einstellungen → Automationen & Szenen → Blueprints* → **Klingel – Nachricht mit Kamerabild aufs Handy**.

| Feld | Was eintragen |
|---|---|
| Klingel-Sensor | dein Vibrationssensor (die Entität, die „Erkannt“ meldet) oder das Klingel-Ereignis deiner Video-Türklingel (`event.…`) |
| Handys | ein oder mehrere Handys mit der Home-Assistant-App |
| Kamera | die Kamera über der Tür – oder leer lassen |
| Titel / Text | was in der Nachricht stehen soll |
| Beim Antippen öffnen | z. B. `/lovelace/kamera`, wenn du ein Dashboard mit Livebild hast |
| Kamera schwenken | nur bei schwenkbaren Kameras: die Auswahl der Positionen (bei Reolink „PTZ-Voreinstellung“) und der Name der Position, z. B. `Haustür` |
| Wartezeit | Sekunden, bis die Kamera ausgerichtet ist (Vorgabe 2) |
| Sperrzeit | so lange wird nach einem Klingeln nicht erneut gemeldet (Vorgabe 30 s) – Vibrationssensoren melden ein Klingeln oft mehrfach |
| Zusätzliche Aktionen | alles, was außerdem passieren soll (siehe unten) |

**Speichern** – fertig. Einmal klingeln zum Testen.

Das Bild holt die App direkt bei Home Assistant, im Moment, in dem die Nachricht ankommt. Es wird nichts auf der Festplatte gespeichert.

## Zusätzliche Aktionen – Ideen

Im Feld *Zusätzliche Aktionen* auf **„Aktion hinzufügen“** tippen:

- **Tablet aufwecken:** *Schalter einschalten* → der Bildschirm-Schalter deines Tablets (z. B. aus der Fully-Kiosk-Integration). Bei uns hängt ein [Lenovo Tab M11](https://www.amazon.de/dp/B0CQT8CKNZ?tag=elcamdob-21)\* an der Wand.
- **Livebild als Pop-up auf dem Tablet:** *Browser Mod: Popup* (Integration [Browser Mod](https://github.com/thomasloven/hass-browser_mod) aus dem Marketplace, früher HACS) mit einer Picture-Entity-Karte deiner Kamera.
- **Ansage:** *Text-to-Speech* auf einem Lautsprecher: „Es hat geklingelt.“
- **Licht im Flur an**, wenn es dunkel ist.

## Klappt nicht?

| Problem | Lösung |
|---|---|
| Keine Nachricht | *Automation → Traces* (oben rechts) zeigt, ob sie überhaupt gestartet ist. Startet sie nicht: Springt der Sensor beim Klingeln wirklich auf „an“? |
| Startet, aber keine Nachricht | Unter *Entwicklerwerkzeuge → Aktionen* nach `notify.mobile_app_` suchen. Heißt dein Handy dort anders als in der Geräteliste (weil es in der App umbenannt wurde), die App einmal ab- und wieder anmelden. |
| Nachricht ohne Bild | Ist die Kamera in Home Assistant zu sehen? Auf iPhones das Bild lange drücken, dann erscheint es groß. |
| Meldet ein Klingeln mehrfach | Sperrzeit erhöhen. |
| Meldet ohne Klingeln (Türenknallen, Lkw) | Empfindlichkeit des Sensors senken oder einen anderen Platz am Gong suchen. |

**Klappt es nicht?** [Hier melden](https://github.com/johnkily/ha-blueprints/issues/new?template=fehler.yml&baustein=Klingel-Blueprint) – mit Home-Assistant-Version und Trace kann ich am schnellsten helfen. <!-- melden -->


**Gefällt dir der Blueprint?** Ein ⭐ auf [GitHub](https://github.com/johnkily/ha-blueprints) hilft anderen, ihn zu finden – und Fragen oder Wünsche gern als [Issue](https://github.com/johnkily/ha-blueprints/issues) oder unter [Ideen](https://github.com/johnkily/ha-blueprints/discussions/categories/ideas).

---

*Mit \* gekennzeichnete Links sind Affiliate-Links. Kaufst du darüber, bekomme ich eine kleine Provision, für dich ändert sich am Preis nichts. Als Amazon-Partner verdiene ich an qualifizierten Verkäufen.*

**Hat's geklappt?** Dann freue ich mich über einen [Kaffee oder Tee auf Ko-fi 🍵](https://ko-fi.com/johnkily).
