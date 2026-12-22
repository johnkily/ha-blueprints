#!/usr/bin/env python3
"""English versions of the blueprints – generated from the German originals.

The German files stay the source of truth and stay untouched (existing imports keep working).
This script copies each listed blueprint to blueprints/automation/en/… and replaces every
user-visible German text (name, description, input labels, notifications) with English.
Input keys stay the same, so both versions behave identically.

Each replacement must match at least once – if the German original changes and a text no
longer matches, the script stops instead of writing a half-translated file.

    python3 tools/englisch.py doorbell  # write only targets whose path contains "doorbell"
    python3 tools/englisch.py --check   # only check that all replacements still match

CAUTION (12.12.2026): the English AWTRIX and waste files got hand edits since (AWTRIX NG firmware
choice, tap-to-confirm) that are NOT in the rules below. Running without a filter overwrites them
with German text in those places. Always pass a filter until the rules have caught up.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = "https://github.com/johnkily/ha-blueprints/blob/main/"


def block(old_start, old_end, new):
    """Replace a multi-line block from old_start up to (excl.) old_end."""
    return ("BLOCK", old_start, old_end, new)


BLUEPRINTS = {
    "blueprints/automation/sicherheit/tueren_abschliessen.yaml": {
        "ziel": "blueprints/automation/en/security/lock_doors_when_away.yaml",
        "ersetzen": [
            ("name: Türen abschließen, wenn niemand zu Hause ist", "name: Lock doors when nobody is home"),
            block("  description: >\n    Sind alle", "  domain: automation",
                  "  description: >\n"
                  "    Once all selected people have been away for a while, Home Assistant locks\n"
                  "    the smart locks that are still unlocked. A door that is actually standing\n"
                  "    open (according to its door contact) is not locked – the bolt would shoot\n"
                  "    into thin air – you get a warning instead. A notification is only sent\n"
                  "    when something happened. Optional exception switch for guests or pet sitters.\n\n\n"
                  "    Guide: https://github.com/johnkily/ha-blueprints/blob/main/docs/en/tueren_abschliessen.md"
                  " – like it? A ⭐ on GitHub helps others find it.\n"),
            ("name: Wer muss weg sein", "name: Who has to be away"),
            ("description: Abgeschlossen wird erst, wenn keine dieser Personen zu Hause ist.",
             "description: Doors are only locked when none of these people is home."),
            ("name: Türschlösser", "name: Door locks"),
            ("name: Abschließen nach", "name: Lock after"),
            ("description: So lange muss niemand zu Hause sein. Fängt das kurze „Ich hab was vergessen“ ab.",
             "description: How long nobody has to be home. Catches the quick “I forgot something”."),
            ("name: Nachricht an", "name: Notify"),
            ("description: Leer lassen = keine Nachricht.", "description: Leave empty for no notification."),
            ("name: Türkontakte und Ausnahme (empfohlen)", "name: Door contacts and exception (recommended)"),
            ("name: Türkontakte\n", "name: Door contacts\n"),
            block("          description: >\n            In derselben Reihenfolge", "          default: []",
                  "          description: >\n"
                  "            In the same order as the locks (first contact belongs to the first\n"
                  "            lock, and so on). A door that is standing open is not locked but\n"
                  "            reported. If a lock has no contact, select fewer contacts – or move\n"
                  "            that lock to the end of the list.\n"),
            ("name: Nicht abschließen, solange eingeschaltet", "name: Don't lock while this is on"),
            block("          description: >\n            Ein Schalter", "          default: \"\"",
                  "          description: >\n"
                  "            A toggle helper you switch on when someone without a phone is in\n"
                  "            the house – guests, pet sitter, grandparents.\n"),
            ("'⚠️ Tür nicht abgeschlossen'", "'⚠️ Door not locked'"),
            ("'🔒 Türen abgeschlossen'", "'🔒 Doors locked'"),
            ("['Abgeschlossen: '", "['Locked: '"),
            ("['Schloss hat nicht reagiert: '", "['Lock did not respond: '"),
            ("['Steht offen, nicht verriegelt: '", "['Standing open, not locked: '"),
            ("Niemand zu Hause. {{", "Nobody home. {{"),
            ("# Für die Dauer im Auslöser (normale Variablen gibt es dort noch nicht)",
             "# For the duration in the trigger (normal variables are not available there yet)"),
            ("  # Nach einem Neustart von Home Assistant fängt die Wartezeit neu an –\n"
             "  # sonst würde nie abgeschlossen, wenn das Update fällt, während alle weg sind.",
             "  # After a Home Assistant restart the waiting time starts again –\n"
             "  # otherwise nothing would be locked if an update happens while everybody is away."),
            ("      # Je Schloss: noch offen? Kontakt (gleiche Position in der Liste) meldet „offen“?",
             "      # Per lock: still unlocked? Does the contact (same position in the list) report “open”?"),
        ],
    },
}


STERN = "like it? A ⭐ on GitHub helps others find it."
MQTT_UHREN = [
    ("name: MQTT-Name der Uhr(en)", "name: MQTT name of the clock(s)"),
    block("      description: >\n        Steht in der AWTRIX-Weboberfläche", "      selector:\n        text:",
          "      description: >\n"
          "        Shown in the AWTRIX web interface under MQTT → Prefix, e.g.\n"
          "        “awtrix_a1b2c3”. Separate several clocks with commas.\n"),
]
# Bins: German defaults → English keywords (the English guide suggests the same words)
TONNEN = [
    block("      description: >-\n        Welche Wörter im Kalendereintrag", "      collapsed: true",
          "      description: >-\n"
          "        Which words in the calendar event belong to which bin. Separate several words with\n"
          "        commas, case doesn't matter. A ! in front excludes: `General, !Bulky` matches\n"
          "        “General waste” but not “Bulky general waste”.\n"),
    ("name: Tonnen\n", "name: Bins\n"),
    ("name: Restmüll – Stichwörter", "name: General waste – keywords"),
    ("default: Rest, Grau, Schwarz", "default: General, Rubbish, Residual, Refuse, Landfill"),
    ("name: Papier – Stichwörter", "name: Paper – keywords"),
    ("default: Papier, Blau, PPK", "default: Paper, Cardboard"),
    ("name: Gelber Sack / Wertstoff – Stichwörter", "name: Recycling – keywords"),
    ("default: Gelb, Wertstoff, Verpackung, Leichtverpackung", "default: Recycling, Plastic, Packaging, Cans"),
    ("name: Bio – Stichwörter", "name: Organic – keywords"),
    ("default: Bio, Grün, Braun, Kompost", "default: Garden, Food, Organic, Compost"),
]

BLUEPRINTS.update({
    "blueprints/automation/awtrix/strompreis.yaml": {
        "ziel": "blueprints/automation/en/awtrix/electricity_price.yaml",
        "ersetzen": [
            ("name: AWTRIX – aktueller Strompreis", "name: AWTRIX – current electricity price"),
            block("  description: >\n    Zeigt den aktuellen", "  domain: automation",
                  "  description: >\n"
                  "    Shows the current electricity price as its own app on one or more AWTRIX\n"
                  "    pixel clocks (e.g. Ulanzi TC001 with AWTRIX 3) – green, yellow or red\n"
                  "    depending on the price. Works with any price sensor (Tibber, Nordpool,\n"
                  "    EPEX Spot …), whether it reports €/kWh or ct/kWh.\n\n\n"
                  "    Requirement: AWTRIX 3 is connected to the same MQTT broker as Home\n"
                  "    Assistant. Guide: https://github.com/johnkily/ha-blueprints/blob/main/docs/en/awtrix.md – " + STERN + "\n"),
            ("name: Strompreis-Sensor", "name: Electricity price sensor"),
            ("description: Der Sensor mit dem aktuellen Preis, z. B. von Tibber.",
             "description: The sensor with the current price, e.g. from Tibber or Nordpool."),
            *MQTT_UHREN,
            ("name: Grün bis (ct/kWh)", "name: Green up to (ct/kWh)"),
            ("description: Bis zu diesem Preis leuchtet die Zahl grün.", "description: Up to this price the number is green."),
            ("name: Rot ab (ct/kWh)", "name: Red from (ct/kWh)"),
            ("description: Ab diesem Preis leuchtet die Zahl rot, dazwischen gelb.",
             "description: From this price on the number is red, in between yellow."),
            ("name: Nachkommastellen", "name: Decimal places"),
            ("name: Icon bei günstigem Preis (optional)", "name: Icon for a low price (optional)"),
            block("      description: >\n        ID oder Name eines Icons", "      default: \"\"",
                  "      description: >\n"
                  "        ID or name of an icon stored on the clock (load it from LaMetric in the\n"
                  "        AWTRIX web interface under “Icons”). Empty = no icon.\n"),
            ("name: Icon bei mittlerem und hohem Preis (optional)", "name: Icon for a medium or high price (optional)"),
            ("name: Anzeigedauer (Sekunden)", "name: Display time (seconds)"),
            ("description: Wie lange die App bei jedem Durchlauf zu sehen ist.",
             "description: How long the app is shown in each cycle."),
            ("name: Name der App auf der Uhr", "name: Name of the app on the clock"),
            ("description: Nur ändern, wenn du den Blueprint mehrfach nutzt.",
             "description: Only change this if you use the blueprint more than once."),
            ("default: strompreis", "default: electricity_price"),
            ("  # €/kWh -> ct/kWh; Sensoren in ct (oder Cent) bleiben, wie sie sind.",
             "  # €/kWh -> ct/kWh; sensors in ct (or cent) stay as they are."),
            ("            # Text, Farbe und Icon erst hier: als eigene Variable würde HA „24,1“\n"
             "            # als Zahlenpaar (24, 1) lesen.",
             "            # Text, colour and icon are built here: as a separate variable HA would\n"
             "            # read a number like “24,1” as a pair (24, 1)."),
            ("{# lifetime: kommt 30 min kein neuer Preis, verschwindet die App, statt einen alten Preis zu zeigen #}",
             "{# lifetime: if no new price arrives for 30 min, the app disappears instead of showing an old price #}"),
            # decimal point instead of the German comma
            ("| format(ct | float)) | replace('.', ',') %}", "| format(ct | float)) %}"),
        ],
    },
    "blueprints/automation/awtrix/muell_ampel.yaml": {
        "ziel": "blueprints/automation/en/awtrix/waste_bin_indicator.yaml",
        "ersetzen": [
            ("name: AWTRIX – Müll-Ampel in der Ecke", "name: AWTRIX – waste bin indicator in the corner"),
            block("  description: >\n    Eine Ecke", "  domain: automation",
                  "  description: >\n"
                  "    A corner of the AWTRIX pixel clock lights up in the colour of the bin that\n"
                  "    is collected tomorrow – from the evening before, blinking in the morning of\n"
                  "    collection day. Reads any waste calendar that exists in Home Assistant as a\n"
                  "    calendar: your city's ICS link via the “Remote Calendar” integration, Waste\n"
                  "    Collection Schedule or your own calendar.\n\n\n"
                  "    Requirement: AWTRIX 3 is connected to the same MQTT broker as Home\n"
                  "    Assistant. Guide: https://github.com/johnkily/ha-blueprints/blob/main/docs/en/awtrix.md – " + STERN + "\n"),
            ("name: Abfallkalender", "name: Waste calendar"),
            *MQTT_UHREN,
            ("name: Ecke\n", "name: Corner\n"),
            ("label: Oben rechts (1)", "label: Top right (1)"),
            ("label: Mitte rechts (2)", "label: Middle right (2)"),
            ("label: Unten rechts (3)", "label: Bottom right (3)"),
            ("name: Anzeigen ab (Vortag)", "name: Show from (day before)"),
            ("name: Anzeigen bis (Abholtag)", "name: Show until (collection day)"),
            ("name: Am Abholtag blinken", "name: Blink on collection day"),
            *TONNEN,
            ("description: Mehrere mit Komma trennen. Groß-/Kleinschreibung egal.",
             "description: Separate several with commas. Case doesn't matter."),
            ("name: Restmüll – Farbe", "name: General waste – colour"),
            ("name: Papier – Farbe", "name: Paper – colour"),
            ("name: Gelber Sack – Farbe", "name: Recycling – colour"),
            ("name: Bio – Farbe", "name: Organic – colour"),
            ("      # Vorabend: Termine von morgen; am Abholtag bis „bis“: Termine von heute",
             "      # Evening before: tomorrow's events; on collection day until “until”: today's events"),
        ],
    },
    "blueprints/automation/muell/muell_plan.yaml": {
        "ziel": "blueprints/automation/en/waste/waste_plan.yaml",
        "ersetzen": [
            ("name: Müll – Plan für die Kachel-Karte", "name: Waste – plan for the tile card"),
            block("  description: >\n    Liest den Abfallkalender", "  domain: automation",
                  "  description: >\n"
                  "    Reads the waste calendar and writes the next pickup per bin into a text\n"
                  "    helper. The waste tile card draws the four bins with “in 6 days” and the\n"
                  "    two-week strip from it.\n\n\n"
                  "    Create a text helper first (Settings → Devices & services → Helpers →\n"
                  "    Text, name “Waste plan”, maximum length 255).\n\n"
                  "    Guide: https://github.com/johnkily/ha-blueprints/blob/main/docs/en/muell.md – " + STERN + "\n"),
            ("name: Abfallkalender", "name: Waste calendar"),
            ("name: Text-Helfer „Müll-Plan“", "name: Text helper “Waste plan”"),
            ("description: Maximale Länge 255.", "description: Maximum length 255."),
            *TONNEN,
            ("      # Schlichtes Textformat (JSON würde HA beim Schreiben in ein Objekt umdeuten):\n"
             "      #   „p2026-10-29 b2026-11-05 g2026-11-09 r2026-12-12 | 2026-10-29p 2026-11-05b“\n"
             "      #   vorn der nächste Termin je Tonne (p Papier, b Bio, g Gelb, r Rest),\n"
             "      #   hinten alle Termine der nächsten 14 Tage für den Streifen.",
             "      # Plain text format (HA would turn JSON into an object when writing it):\n"
             "      #   “p2026-10-29 b2026-11-05 g2026-11-09 r2026-12-12 | 2026-10-29p 2026-11-05b”\n"
             "      #   first the next pickup per bin (p paper, b organic, g recycling, r general),\n"
             "      #   then all pickups of the next 14 days for the strip."),
        ],
    },
    "blueprints/automation/muell/muell_erinnerung.yaml": {
        "ziel": "blueprints/automation/en/waste/waste_reminder.yaml",
        "ersetzen": [
            ("name: Müll – Erinnerung am Vorabend", "name: Waste – reminder the evening before"),
            block("  description: >\n    Schickt am Vorabend", "  domain: automation",
                  "  description: >\n"
                  "    Sends a notification to your phones the evening before, telling which bin\n"
                  "    is collected tomorrow – for example “🟦 Paper – please put it out tonight”.\n"
                  "    Reads any waste calendar that exists in Home Assistant as a calendar\n"
                  "    (your city's ICS link via “Remote Calendar”, Waste Collection Schedule,\n"
                  "    your own calendar). Several bins on the same day go into one notification.\n\n\n"
                  "    Guide: https://github.com/johnkily/ha-blueprints/blob/main/docs/en/muell.md – " + STERN + "\n"),
            ("name: Abfallkalender", "name: Waste calendar"),
            ("name: Uhrzeit der Erinnerung", "name: Time of the reminder"),
            ("name: Handys\n", "name: Phones\n"),
            ("name: Nur Handys, die zu Hause sind", "name: Only phones that are at home"),
            block("      description: >-\n        Unterwegs kann niemand", "      default: false",
                  "      description: >-\n"
                  "        Nobody can put the bin out while away. If nobody is home right now,\n"
                  "        everybody gets it. Off = always all phones.\n"),
            ("name: Erinnern, bis jemand „Rausgestellt“ tippt", "name: Remind until someone taps “Put out”"),
            ("name: Wiederholen, bis bestätigt", "name: Repeat until confirmed"),
            block("          description: >-\n            Die Nachricht bekommt", "          default: false",
                  "          description: >-\n"
                  "            The notification gets a “Put out ✅” button. Until someone taps it, it comes\n"
                  "            back at the set interval – at the latest until the last reminder (same evening).\n"),
            ("name: Abstand", "name: Interval"),
            ("name: Letzte Erinnerung um", "name: Last reminder at"),
            ("name: Datums-Helfer fürs Dashboard (optional)", "name: Date helper for the dashboard (optional)"),
            block("          description: >-\n            Helfer „Datum", "          default: \"\"\n          selector:\n            entity:\n              filter:\n                - domain: input_datetime",
                  "          description: >-\n"
                  "            A “Date and/or time” helper with date only. After tapping it holds the\n"
                  "            pickup date – a waste card can then show the bin as put out.\n"),
            ("name: Nicht erinnern, solange eingeschaltet (optional)", "name: Don't remind while this is on (optional)"),
            ("description: Zum Beispiel der Schalter für den Urlaubsmodus.", "description: For example your vacation mode toggle."),
            ("  # Tippen auf „Rausgestellt“, nachdem die Erinnerungen schon vorbei sind",
             "  # Tapping “Put out” after the reminders have already ended"),
            ("      - stop: Bestätigt", "      - stop: Confirmed"),
            ("  # Schon bestätigt (z. B. früher am Abend per Knopf)? Dann Ruhe.",
             "  # Already confirmed (e.g. earlier this evening)? Then stay quiet."),
            ("'title': 'Rausgestellt ✅'", "'title': 'Put out ✅'"),
            ("            # Wer jetzt unterwegs ist, bekommt die nächste Erinnerung nicht mehr",
             "            # Whoever has left in the meantime doesn't get the next reminder"),
            *TONNEN,
            ("    - name: Restmüll\n", "    - name: General waste\n"),
            ("    - name: Papier\n", "    - name: Paper\n"),
            ("    - name: Gelber Sack\n", "    - name: Recycling\n"),
            ("    - name: Bio\n", "    - name: Organic\n"),
            ("      # Jede Tonne nur einmal; unbekannte Einträge mit ihrem eigenen Titel",
             "      # Each bin only once; unknown events with their own title"),
            ('title: "Morgen ist Abholung"', 'title: "Waste collection tomorrow"'),
            ("– bitte heute Abend rausstellen.", "– please put out tonight."),
        ],
    },
    "blueprints/automation/zigbee/stumme_geraete.yaml": {
        "ziel": "blueprints/automation/en/zigbee/silent_devices.yaml",
        "ersetzen": [
            ("name: Stumme Geräte melden (leere Batterie)", "name: Report silent devices (empty battery)"),
            block("  description: >\n    Findet Zigbee-Geräte", "  domain: automation",
                  "  description: >\n"
                  "    Finds Zigbee devices that stopped reporting – usually the battery is empty.\n"
                  "    Home Assistant just keeps showing their last value (“closed”, “80 %”), so\n"
                  "    nobody notices. Notifies about newly silent devices, says “Back again” after\n"
                  "    the battery swap and optionally sends a weekly overview of silent devices and\n"
                  "    nearly empty batteries.\n\n\n"
                  "    Requirement: Zigbee2MQTT with the “Last seen” entity (in Zigbee2MQTT under\n"
                  "    Settings → Advanced → “Last seen” = ISO_8601, then enable the entities in Home\n"
                  "    Assistant). Guide: https://github.com/johnkily/ha-blueprints/blob/main/docs/en/stumme_geraete.md – " + STERN + "\n"),
            ("name: Nachricht an", "name: Notify"),
            ("name: Eigenes Skript (optional)", "name: Your own script (optional)"),
            block("      description: >\n        Für WhatsApp, Telegram", "      default: []\n      selector:\n        entity:",
                  "      description: >\n"
                  "        For WhatsApp, Telegram, Signal & co. The script receives the variables\n"
                  "        `titel` (title) and `nachricht` (message) for each notification. The phones\n"
                  "        above may stay empty then.\n"),
            ("        # Direkt aufrufen statt script.turn_on: so wartet die zweite Meldung, bis die erste raus ist.",
             "        # Called directly instead of script.turn_on: the second message waits until the first one is out."),
            ("name: Still ab", "name: Silent after"),
            block("      description: >\n        So lange darf", "      default: 48",
                  "      description: >\n"
                  "        How long a device may stay quiet. Window contacts and buttons often only\n"
                  "        report every few hours – 48 hours works well for us.\n"),
            ("name: Nur Geräte mit Batterie", "name: Only devices with a battery"),
            ("description: Aus = auch Steckdosen, Lampen und andere Geräte mit Netzstrom prüfen.",
             "description: Off = also check plugs, lights and other mains-powered devices."),
            ("name: Text-Helfer „Stumme Geräte“ (empfohlen)", "name: Text helper “Silent devices” (recommended)"),
            block("      description: >\n        Damit sich der Blueprint merkt", "      default: \"\"",
                  "      description: >\n"
                  "        So the blueprint remembers what it has already reported. Only with a helper\n"
                  "        you get “Back again” after the battery swap and a single notification if\n"
                  "        Zigbee2MQTT fails completely. Create it under Helpers → Text, maximum length 255.\n"),
            ("name: Wochenübersicht und Ausnahmen", "name: Weekly overview and exceptions"),
            ("name: Wochenübersicht am", "name: Weekly overview on"),
            ("description: Listet alle stummen Geräte und fast leeren Batterien – nur wenn es etwas gibt.",
             "description: Lists all silent devices and nearly empty batteries – only if there is something."),
            ("label: Keine Wochenübersicht", "label: No weekly overview"),
            ("label: Montag", "label: Monday"), ("label: Dienstag", "label: Tuesday"), ("label: Mittwoch", "label: Wednesday"),
            ("label: Donnerstag", "label: Thursday"), ("label: Freitag", "label: Friday"), ("label: Samstag", "label: Saturday"),
            ("label: Sonntag", "label: Sunday"),
            ("name: Wochenübersicht um (Uhr)", "name: Weekly overview at (hour)"),
            ("unit_of_measurement: Uhr", "unit_of_measurement: h"),
            ("name: Batterie fast leer unter", "name: Battery nearly empty below"),
            ("description: Für die Wochenübersicht. 0 = Batteriestand nicht prüfen.",
             "description: For the weekly overview. 0 = don't check battery levels."),
            ("name: Nicht prüfen", "name: Don't check"),
            ("description: „Last seen“-Entitäten von Geräten, die bewusst lange schweigen dürfen.",
             "description: “Last seen” entities of devices that are allowed to stay quiet for long."),
            ("# Jede Stunde zur Minute 7 – keine Liste von Geräten nötig, neue Geräte kommen von selbst dazu.",
             "# Every hour at minute 7 – no device list needed, new devices are included automatically."),
            ("  # Alle „Last seen“-Sensoren durchgehen. Still = Zeitstempel älter als die Grenze oder\n"
             "  # seit mindestens 15 Minuten „nicht verfügbar“ (Zigbee2MQTT-Verfügbarkeit). Direkt nach\n"
             "  # einem Neustart ist alles kurz nicht verfügbar – deshalb die 15 Minuten.",
             "  # Check all “Last seen” sensors. Silent = timestamp older than the limit or\n"
             "  # “unavailable” for at least 15 minutes (Zigbee2MQTT availability). Right after a\n"
             "  # restart everything is briefly unavailable – hence the 15 minutes."),
            ("      # Fällt mehr als die Hälfte gleichzeitig aus, liegt es an Zigbee2MQTT, nicht an Batterien.",
             "      # If more than half go silent at once, it's Zigbee2MQTT, not batteries."),
            ("'⚠️ Viele Zigbee-Geräte still'", "'⚠️ Many Zigbee devices silent'"),
            ("' von ' ~ pruef.alle ~ ' Geräten melden sich nicht. Läuft Zigbee2MQTT?'",
             "' of ' ~ pruef.alle ~ ' devices are not reporting. Is Zigbee2MQTT running?'"),
            ("'✅ Zigbee wieder normal', 'text': 'Die Geräte melden sich wieder.'",
             "'✅ Zigbee back to normal', 'text': 'The devices are reporting again.'"),
            ("('Gerät meldet' if neu | count == 1 else neu | count ~ ' Geräte melden') ~ ' sich nicht mehr'",
             "('Device stopped' if neu | count == 1 else neu | count ~ ' devices stopped') ~ ' reporting'"),
            ("' – vermutlich ist die Batterie leer.'", "' – probably the battery is empty.'"),
            ("'✅ Wieder da'", "'✅ Back again'"),
            ("('meldet' if wieder | count == 1 else 'melden') ~ ' sich wieder. Danke fürs Batterietauschen!'",
             "('reports' if wieder | count == 1 else 'report') ~ ' again. Thanks for changing the battery!'"),
            ("'Still: '", "'Silent: '"),
            ("'Batterie fast leer: '", "'Battery nearly empty: '"),
            ("'📋 Wochenübersicht Batterien'", "'📋 Weekly battery overview'"),
            ("  # Merken, was gerade still ist (passt bis etwa 15 gleichzeitig stumme Geräte).",
             "  # Remember what is silent right now (fits about 15 silent devices at the same time)."),
        ],
    },
})


BLUEPRINTS.update({
    "blueprints/automation/zigbee/zigbee_waechter.yaml": {
        "ziel": "blueprints/automation/en/zigbee/zigbee_watchdog.yaml",
        "ersetzen": [
            ("name: Zigbee-Wächter – Koordinator hängt, automatisch neu starten",
             "name: Zigbee watchdog – restart a stuck coordinator automatically"),
            block("  description: >\n    Fragt alle 5 Minuten", "  domain: automation",
                  "  description: >\n"
                  "    Every 5 minutes asks a Zigbee device via Zigbee2MQTT for its state and\n"
                  "    waits for the answer. If none of the selected devices answers, the Zigbee\n"
                  "    coordinator is usually stuck: Home Assistant restarts the Zigbee chip (if\n"
                  "    your coordinator has a restart button, e.g. SMLIGHT SLZB-06) and\n"
                  "    Zigbee2MQTT, checks whether Zigbee answers again and notifies you. At most\n"
                  "    one restart per lock time.\n\n\n"
                  "    Guide: https://github.com/johnkily/ha-blueprints/blob/main/docs/en/zigbee_waechter.md – " + STERN + "\n"),
            ("name: Zigbee-Geräte zum Nachfragen", "name: Zigbee devices to ask"),
            block("      description: >\n        Namen der Geräte, wie sie in Zigbee2MQTT", "      selector:\n        text: {}\n    handys:",
                  "      description: >\n"
                  "        Device names as they are called in Zigbee2MQTT (friendly name),\n"
                  "        separated by commas – e.g. “Plug washing machine, Plug hallway”.\n"
                  "        Plugs or other mains-powered devices work best: they answer even\n"
                  "        when switched off. Battery devices sleep and don't work, pure repeaters (range extenders) have no state and don't answer either.\n"
                  "        Enter several so that a single unplugged device doesn't cause a\n"
                  "        false alarm.\n"),
            ("name: Nachricht an", "name: Notify"),
            ("description: Leer lassen = keine Handy-Nachricht.", "description: Leave empty = no phone notification."),
            ("name: Weitere Benachrichtigungen (optional)", "name: Further notifications (optional)"),
            ("name: Zusätzlich an notify-Entitäten", "name: Also send to notify entities"),
            block("          description: >\n            Benachrichtigungs-Entitäten", "          default: []\n          selector:\n            entity:\n              multiple: true",
                  "          description: >\n"
                  "            Notification entities from Home Assistant (notify.…), e.g. from\n"
                  "            Telegram, Pushover or a notification group. Empty = none.\n"),
            ("name: Zusätzlich ein Skript ausführen", "name: Also run a script"),
            block("          description: >\n            Für alles andere", "          default: \"\"\n          selector:\n            entity:\n              filter:\n                - domain: script",
                  "          description: >\n"
                  "            For everything else – Signal, e-mail (SMTP), Threema …: a script that passes\n"
                  "            on the variables “titel” (title) and “nachricht” (message). Template in the guide.\n"
                  "            Empty = no script.\n"),
            ("      name: Neustart\n", "      name: Restart\n"),
            ("name: Neustart-Knopf des Zigbee-Chips (empfohlen)", "name: Restart button of the Zigbee chip (recommended)"),
            block("          description: >\n            Bei SMLIGHT-Koordinatoren", "          default: \"\"\n          selector:\n            entity:\n              filter:\n                - domain: button",
                  "          description: >\n"
                  "            For SMLIGHT coordinators the SMLIGHT integration provides a\n"
                  "            “Zigbee restart” button. Restarting Zigbee2MQTT alone doesn't reliably\n"
                  "            reach a stuck chip. Leave empty if your coordinator has no such button.\n"),
            ("name: Steckdose des Koordinators (optional)", "name: Coordinator's power plug (optional)"),
            block("          description: >\n            Hilft der Neustart nicht", "          default: \"\"\n          selector:\n            entity:\n              filter:\n                - domain: switch",
                  "          description: >\n"
                  "            If the restart doesn't help, the watchdog switches this plug off for\n"
                  "            10 seconds and on again, then checks once more. Only use a Wi-Fi or\n"
                  "            other non-Zigbee plug – a Zigbee plug can't be reached while the\n"
                  "            coordinator is stuck. Empty = no power cycle.\n"),
            ("name: Zigbee2MQTT-App (Slug)", "name: Zigbee2MQTT app (slug)"),
            block("          description: >\n            Kennung der Zigbee2MQTT-App", "          default: 45df7312_zigbee2mqtt",
                  "          description: >\n"
                  "            ID of the Zigbee2MQTT app that gets restarted. It's in the address bar\n"
                  "            under Settings → Apps → Zigbee2MQTT. The default fits the official\n"
                  "            Zigbee2MQTT app. Leave empty if Zigbee2MQTT doesn't run as an app.\n"),
            ("name: Verbindungsstatus von Zigbee2MQTT (empfohlen)", "name: Zigbee2MQTT connection state (recommended)"),
            block("          description: >\n            Der Binärsensor „Connection state“", "          default: \"\"\n          selector:\n            entity:\n              filter:\n                - domain: binary_sensor",
                  "          description: >\n"
                  "            The binary sensor “Connection state” of the Zigbee2MQTT Bridge device.\n"
                  "            The watchdog only checks once Zigbee2MQTT has been connected for 5 minutes –\n"
                  "            so it doesn't restart anything while Zigbee2MQTT is starting up or updating.\n"),
            ("name: Höchstens ein Neustart pro", "name: At most one restart per"),
            ("      name: Feinheiten\n", "      name: Fine-tuning\n"),
            ("name: Auf Antwort warten", "name: Wait for answer"),
            ("description: So lange wartet der Wächter je Gerät auf eine Antwort.",
             "description: How long the watchdog waits for an answer from each device."),
            ("name: Basis-Topic von Zigbee2MQTT", "name: Zigbee2MQTT base topic"),
            ("name: Meldung auch in Home Assistant anzeigen", "name: Also show in Home Assistant"),
            ("description: Als Benachrichtigung in der Seitenleiste von Home Assistant.",
             "description: As a notification in the Home Assistant sidebar."),
            ("# single + Sperrzeit am Ende: Solange der Wächter nach einem Neustart wartet,\n"
             "# laufen keine weiteren Prüfungen (und damit keine weiteren Neustarts).",
             "# single + lock time at the end: while the watchdog waits after a restart,\n"
             "# no further checks run (and therefore no further restarts)."),
            ("  # 1) Nachfragen – das erste Gerät, das antwortet, beendet den Lauf.",
             "  # 1) Ask – the first device that answers ends the run."),
            ("stop: Zigbee antwortet", "stop: Zigbee answers"),
            ("  # 2) Keiner hat geantwortet: melden, Chip und Zigbee2MQTT neu starten.",
             "  # 2) Nobody answered: notify, restart chip and Zigbee2MQTT."),
            ("titel: ⚠️ Zigbee hängt – Neustart", "titel: ⚠️ Zigbee stuck – restarting"),
            ("Keines der Geräte ({{ geraete | join(', ') }}) hat geantwortet.",
             "None of the devices ({{ geraete | join(', ') }}) answered."),
            ("{{ 'Zigbee-Chip und Zigbee2MQTT' if chip_knopf != '' else 'Zigbee2MQTT' }} werden neu gestartet.",
             "Restarting {{ 'the Zigbee chip and Zigbee2MQTT' if chip_knopf != '' else 'Zigbee2MQTT' }}."),
            ("  # 3) Nachprüfen: Das erste Gerät, das antwortet, meldet „läuft wieder“ und beendet den Lauf\n"
             "  #    nach der Sperrzeit. (Ergebnis bewusst in der Schleife – Variablen aus einer Schleife\n"
             "  #    heraus zu ändern, klappt erst ab HA 2025.4.)",
             "  # 3) Check again: the first device that answers reports “running again” and ends the run\n"
             "  #    after the lock time. (Result handled inside the loop on purpose – changing variables\n"
             "  #    from inside a loop only works from HA 2025.4.)"),
            ("✅ Zigbee läuft wieder", "✅ Zigbee running again"),
            ("Nach dem Neustart antwortet Zigbee wieder.", "Zigbee answers again after the restart."),
            ("stop: Zigbee läuft wieder", "stop: Zigbee running again"),
            ("  # 3b) Optional: Koordinator über seine (Nicht-Zigbee-)Steckdose stromlos schalten,\n"
             "  #     Zigbee2MQTT neu starten und noch einmal nachprüfen. Wunsch von Walter auf Facebook.",
             "  # 3b) Optional: power-cycle the coordinator through its (non-Zigbee) plug,\n"
             "  #     restart Zigbee2MQTT and check once more. Requested by Walter on Facebook."),
            ("Nach dem Stromlos-Schalten des Koordinators antwortet Zigbee wieder.",
             "Zigbee answers again after power-cycling the coordinator."),
            ("  # 4) Niemand antwortet: melden. Danach Sperrzeit – der Lauf bleibt aktiv,\n"
             "  #    neue Prüfungen werden still verworfen (mode: single).",
             "  # 4) Nobody answers: notify. Then the lock time – the run stays active,\n"
             "  #    new checks are silently dropped (mode: single)."),
            block("      fehltext: >-\n", "  - repeat:\n      for_each: \"{{ handys }}\"\n      sequence:\n        - action: \"notify.mobile_app_{{ device_attr(repeat.item, 'name') | slugify }}\"\n          continue_on_error: true\n          data:\n            title: ❌",
                  "      fehltext: >-\n"
                  "        {% if strom_schalter not in ['', none] %}Restart and power cycle didn't help\n"
                  "        either. Please check the Zigbee coordinator and its plug.{% else %}The restart\n"
                  "        didn't help. Please unplug the Zigbee coordinator briefly (pull the cable or\n"
                  "        PoE and plug it back in).{% endif %}\n"),
            ("❌ Zigbee antwortet weiter nicht", "❌ Zigbee still not answering"),
        ],
    },
})


# Doorbell on the TV (12.12.2026, for the Reddit post – the German input labels were the weak spot)
BLUEPRINTS.update({
    "blueprints/automation/klingel/klingel_tv.yaml": {
        "ziel": "blueprints/automation/en/doorbell/doorbell_tv.yaml",
        "ersetzen": [
            ("name: Klingel aufs TV – Kamerabild als Bild-im-Bild (QuickBars)",
             "name: Doorbell on the TV – camera as picture-in-picture (QuickBars)"),
            block("  description: >\n    Klingelt es, während", "  domain: automation",
                  "  description: >\n"
                  "    When someone rings while the TV is on, playback pauses, the door camera\n"
                  "    appears as picture-in-picture in a corner, next to a notification with the\n"
                  "    buttons \"Continue watching\" and \"Close picture\". Playback only resumes\n"
                  "    when you press \"Continue watching\", so whoever goes to the door doesn't\n"
                  "    miss anything.\n\n\n"
                  "    Works with a doorbell sensor (e.g. a vibration sensor on the chime) or\n"
                  "    directly with a video doorbell that reports a ring as an event entity\n"
                  "    (Ring, Google Nest, UniFi Protect, Aqara).\n\n\n"
                  "    Needs the free app \"QuickBars for Home Assistant\" on the TV (Android TV /\n"
                  "    Google TV, e.g. Nvidia Shield, Chromecast with Google TV) with \"Background\n"
                  "    Connection\" turned on. No integration is needed in Home Assistant.\n\n\n"
                  "    Guide: https://github.com/johnkily/ha-blueprints/blob/main/docs/en/klingel_tv.md\n"
                  "    – like it? A ⭐ on GitHub helps others find it.\n"),
            ("      name: Klingel-Sensor\n", "      name: Doorbell\n"),
            block("      description: >-\n        Springt auf „an“, wenn es klingelt", "      selector:\n        entity:\n          filter:\n            - domain: binary_sensor",
                  "      description: >-\n"
                  "        Turns \"on\" when someone rings – e.g. a vibration sensor on the chime.\n"
                  "        Video doorbells like Ring, Google Nest, UniFi Protect or Aqara report a\n"
                  "        ring as an event (event.…) – you can pick that here directly.\n"),
            ("      name: Kamera\n      description: Diese Kamera erscheint als Bild-im-Bild.",
             "      name: Camera\n      description: This camera appears as picture-in-picture."),
            block("      name: Fernseher\n", "      selector:\n        entity:\n          filter:\n            - domain: media_player\n    wiedergabe:",
                  "      name: TV\n"
                  "      description: >\n"
                  "        The media player of your TV or TV box. Ideally the one from the\n"
                  "        \"Android TV Remote\" integration: it pauses playback in any app.\n"
                  "        If it is \"off\", nothing happens.\n"),
            block("      name: Wiedergabe erkennen über (optional)\n", "      default: \"\"\n",
                  "      name: Detect playback via (optional)\n"
                  "      description: >\n"
                  "        Some media players don't show whether something is playing (Android TV\n"
                  "        Remote only shows \"on\"). Then pick a second one here that reports\n"
                  "        \"playing\" – e.g. the Chromecast entry of the same box. Empty = the TV\n"
                  "        above.\n"),
            ("      name: Film pausieren\n      description: Läuft gerade etwas, wird es pausiert und erst mit „Weiterschauen“ fortgesetzt.",
             "      name: Pause playback\n      description: If something is playing, it pauses and only resumes with \"Continue watching\"."),
            ("      name: Bild und Meldung\n", "      name: Picture and notification\n"),
            ("          name: Titel über dem Kamerabild\n          default: Haustür",
             "          name: Title above the camera picture\n          default: Front door"),
            ("          name: Ecke für das Kamerabild", "          name: Corner for the camera picture"),
            ("label: oben rechts", "label: top right"),
            ("label: oben links", "label: top left"),
            ("label: unten rechts", "label: bottom right"),
            ("label: unten links", "label: bottom left"),
            ("          name: Größe des Kamerabilds", "          name: Size of the camera picture"),
            ("label: klein", "label: small"),
            ("label: mittel", "label: medium"),
            ("label: groß", "label: large"),
            ("          name: Kamerabild anzeigen für", "          name: Show camera picture for"),
            ("          name: Titel der Meldung\n          default: 🔔 Es klingelt",
             "          name: Notification title\n          default: 🔔 Someone's at the door"),
            ("          name: Text der Meldung\n          description: Läuft ein Film, steht davor automatisch „Film ist pausiert – “.\n          default: die Haustür siehst du im Bild.",
             "          name: Notification text\n          description: If something was playing, \"Playback paused – \" is added in front automatically.\n          default: the front door is in the picture."),
            ("          name: Meldung anzeigen für\n          description: So lange stehen auch die Knöpfe zur Auswahl.",
             "          name: Show notification for\n          description: The buttons are available for this long, too."),
            ("          name: Knopf „Weiterschauen“\n          default: Weiterschauen",
             "          name: Button \"Continue watching\"\n          default: Continue watching"),
            ("          name: Knopf „Bild schließen“\n          default: Bild schließen",
             "          name: Button \"Close picture\"\n          default: Close picture"),
            ("      name: Für Fortgeschrittene\n", "      name: Advanced\n"),
            block("          name: Nur wenn (optional)\n", "          default: []\n",
                  "          name: Only if (optional)\n"
                  "          description: >\n"
                  "            Extra condition, e.g. a specific Harmony activity or \"nobody in the\n"
                  "            living room = don't disturb\".\n"),
            ("          name: Sperrzeit\n          description: So lange wird nach einem Klingeln nicht noch einmal gemeldet.",
             "          name: Lock time\n          description: No new alert for this long after a ring."),
            block("          name: Kennung der Knöpfe\n", "          default: klingel_tv\n",
                  "          name: Button ID\n"
                  "          description: >\n"
                  "            Only change it if you use the blueprint for several TVs – then use\n"
                  "            one per TV, e.g. \"doorbell_living_room\".\n"),
            ("  # Sensor: auf „an“. Ereignis-Entität: jedes neue Ereignis (der Zustand ist dessen Zeitpunkt).\n"
             "  # Nicht aus „nicht verfügbar“ heraus, damit ein Neustart oder Verbindungsabbruch nicht klingelt.",
             "  # Sensor: to \"on\". Event entity: every new event (its state is the event's time).\n"
             "  # Not from \"unavailable\", so a restart or lost connection doesn't ring."),
            ("  # Entität entfernt oder neu angelegt, z. B. beim Neuladen der Integration: kein Klingeln.\n"
             "  # Holt eine Ereignis-Entität dabei ihren alten Zeitpunkt zurück, zählt das nicht – nur ein frisches Ereignis.",
             "  # Entity removed or re-created, e.g. when the integration reloads: no ring.\n"
             "  # If an event entity restores its old time on the way, that doesn't count – only a fresh event."),
            ("  # Pausieren über den Fernseher selbst (bei Android TV Remote: Pause-Taste,\n  # geht in jeder App).",
             "  # Pause through the TV itself (with Android TV Remote: the pause key,\n  # works in any app)."),
            ("  # Die QuickBars-App hört selbst auf diese Events – keine Integration nötig.",
             "  # The QuickBars app listens to these events itself – no integration needed."),
            ("'Film ist pausiert – '", "'Playback paused – '"),
            # PR #6 (mikaYX, 16.12.2026): pause even without playback detection
            block("    pause_always:\n      name: Auch pausieren", "      default: false\n",
                  "    pause_always:\n"
                  "      name: Pause even if playback can't be detected\n"
                  "      description: >\n"
                  "        For players that never report \"playing\" (Android TV Remote only shows\n"
                  "        \"on\"): send \"pause\" on every ring, even if nothing is known to be\n"
                  "        playing. Harmless when nothing plays. \"Continue watching\" then resumes\n"
                  "        playback only when you press it. Needs \"Pause playback\" turned on.\n"),
            ("  # Pause wurde geschickt (Wiedergabe erkannt oder „Auch pausieren …“ an).",
             "  # Pausing was sent (playback seen, or \"pause even if not detected\" is on)."),
            ("  # Auf einen Knopf warten. Ohne Knopfdruck bleibt der Film pausiert – mit\n  # Absicht: Wer an der Tür war, soll nichts verpassen.",
             "  # Wait for a button. Without a button press playback stays paused – on\n  # purpose: whoever was at the door shouldn't miss anything."),
            ("      # Noch einmal dieselbe Kamera öffnen = Bild schließen (QuickBars schaltet um).",
             "      # Opening the same camera again = close picture (QuickBars toggles)."),
            ("  # Sperrzeit gegen Mehrfach-Auslösen (ein Vibrationssensor meldet oft mehrmals).",
             "  # Lock time against repeated triggers (a vibration sensor often reports several times)."),
        ],
    },
})


def uebersetzen(quelle, regeln):
    text = open(os.path.join(ROOT, quelle), encoding="utf-8").read()
    fehlt = []
    for r in regeln["ersetzen"]:
        if r[0] == "BLOCK":
            _, start, ende, neu = r
            a = text.find(start)
            e = text.find(ende, a + 1) if a >= 0 else -1
            if a < 0 or e < 0:
                fehlt.append(start[:60])
                continue
            text = text[:a] + neu + text[e:]
        else:
            alt, neu = r
            if alt not in text:
                fehlt.append(alt[:60])
                continue
            text = text.replace(alt, neu)
    text = text.replace(RAW + quelle, RAW + regeln["ziel"])
    return text, fehlt


def main():
    nur_pruefen = "--check" in sys.argv
    ok = True
    filter_ = [a for a in sys.argv[1:] if not a.startswith("--")]
    for quelle, regeln in BLUEPRINTS.items():
        if filter_ and not any(f in regeln["ziel"] for f in filter_):
            continue
        text, fehlt = uebersetzen(quelle, regeln)
        if fehlt:
            ok = False
            print("✗ %s – no match for:\n  %s" % (quelle, "\n  ".join(fehlt)))
            continue
        print("✓", regeln["ziel"])
        if not nur_pruefen:
            ziel = os.path.join(ROOT, regeln["ziel"])
            os.makedirs(os.path.dirname(ziel), exist_ok=True)
            open(ziel, "w", encoding="utf-8").write(text)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
