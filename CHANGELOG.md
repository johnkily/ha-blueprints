# Änderungen

## Nächstes Release (noch nicht veröffentlicht)

**Behoben: Müll-Karte (Bin Tiles) 1.0.5** – wer das Aussehen der Karte mit card_mod anpasst, behält seine Anpassungen jetzt auch, wenn sich die Karte neu zeichnet. Ohne card_mod ändert sich nichts.

**Ticket-Board 1.9.0** – Gruppen und Links: `gruppen: true` (oder `groups: true`) zeigt die freien Texte aus „Betrifft“ als Knöpfe im Kopf, am Ticket wählst du sie aus, statt sie neu zu tippen (Wunsch von RB im Blog). Links in der Beschreibung lassen sich auf der Karte und im Ticket antippen (Wunsch von jufri99-de). Behoben: Ein getippter, aber nicht abgeschickter Kommentar ging beim Speichern verloren.

**Ticket-Board 1.8.0** – einstellen ohne YAML: Beim Bearbeiten der Karte öffnet sich ein Formular mit allen Optionen, von der Liste über Personen und Spaltennamen bis zur Eingabemaske. Es ändert nur, was du anfasst, YAML geht weiterhin. Bestehende Boards laufen unverändert. Auf der Testinstanz geprüft. Beitrag von MoMa-web (Issue #10 im Karten-Repo).

**Behoben: Müll-Karte (Bin Tiles) 1.0.4 und Profi-Karte** – wird heute eine Tonne geholt und morgen die nächste, bleiben jetzt beide auf „✓ Draußen“. Vorher war nach dem Antippen der zweiten die erste wieder vergessen. Die fertige Karte bekommt das als Update, bei der Profi-Karte den Code neu hineinkopieren. Helfer und Blueprints bleiben, wie sie sind. Gemeldet von NiFu90 (Issue #3).

**Verbessert: Müll-Karte (Bin Tiles) 1.0.3** – steht Home Assistant auf Englisch, schreibt die Karte das Datum als „14 Jan“ statt „14.1.“. Auf Deutsch bleibt alles wie bisher.

**Verbessert: Müll-Karte (Bin Tiles) 1.0.2** – eigene Farben (`color`, `pill`) werden jetzt geprüft, alles, was keine Farbe ist, wird zur Standardfarbe. Bestehende Einstellungen laufen weiter. Hinweis von frenck bei der Prüfung für den Marketplace.

**Ticket-Board 1.7.0** – nur die Eingabemaske: Mit `form_only: true` (oder `nur_eingabe: true`) zeigt die Karte statt des Boards nur das Formular für neue Tickets, zum Beispiel auf dem Dashboard der Kinder. Nach dem Anlegen leert es sich und sagt kurz Bescheid. Bestehende Boards laufen unverändert. Kein Zugriffsschutz, die To-do-Liste bleibt in Home Assistant sichtbar. Auf der Testinstanz geprüft. Wunsch von Dtrieb (Issue #9 im Karten-Repo).

**Verbessert: Ticket-Board 1.6.2** – erledigte Tickets zeigen keine Dringlichkeit und Fälligkeit mehr, auch der farbige Rand ist weg. Gelöscht wird nichts, beim Wiederöffnen ist beides wieder da. Wunsch von Dtrieb (Issue #8 im Karten-Repo).

**Behoben: Ticket-Board 1.6.1** – in der Android-App lag der Ticket-Dialog teilweise unter den Navigationstasten, „Speichern“ und „Löschen“ waren schlecht zu treffen. Jetzt hält er Abstand zu Statusleiste und Tasten, auch im Querformat. Gemeldet auf GitHub.

**Ticket-Board 1.6.0** – mit den eigenen Tickets starten: `filter: meine` (oder `default_filter: mine`) öffnet das Board für jeden angemeldeten Benutzer mit „Meine“, auch Tickets mit mehreren Zuständigen sind dabei. Eine feste Person geht ebenso. Ohne verknüpfte Person startet das Board mit „Alle“, ohne die Option ändert sich nichts. Außerdem versteht die Karte bei `columns` und `hidden_columns` jetzt auch englische Schlüssel (`inbox`, `discussing`, `in_progress`, `review`, `done`). Neu ist auch das Feld „Betrifft“: Mit `betrifft: true` (oder `affects: true`) hält man am Ticket fest, um welche Geräte oder Dashboards es geht, oder schreibt freien Text dazu. Antippen öffnet das Gerät oder Dashboard, die Suche findet das Ticket auch darüber. Ein Tipp auf freien Text wie „Dach“ zeigt nur die Tickets dazu, so lassen sich Aufgaben gruppieren (Wunsch von RB im Blog). Auf der Testinstanz geprüft. Wünsche von hampit (Issues #4 und #6 im Karten-Repo), das Feld „Betrifft“ hat MoMa-web beigesteuert (Issue #5).

## v1.12 – 26.12.2026

**Verbessert: Willkommenslicht** – kommt die zweite Person erst, während die zusätzlichen Lampen noch nachlaufen, wird sie jetzt auch begrüßt. War das Licht vorher aus, zeigt es beim nächsten Einschalten wieder seine normale Farbe statt der Willkommensfarbe, auch bei WLED. Und zusätzliche Lampen bleiben an, wenn sie inzwischen jemand heller, dunkler oder anders gefärbt hat. Neu dazu das optionale Feld *Zusätzliche Lampen anlassen, wenn das hier benutzt wird*, zum Beispiel für den Taster im Flur. Blueprint neu importieren, bestehende Automationen laufen mit ihren Einstellungen weiter. Braucht jetzt Home Assistant 2025.4 (vorher 2024.10).

## v1.11 – 26.12.2026

**Behoben: Müll – „Rausgestellt“ mit Uhrzeit im Helfer** – war der Datums-Helfer mit Datum und Uhrzeit angelegt, blieb die Tonne nach dem Bestätigen auf „Morgen“ stehen und die Erinnerung kam weiter. Jetzt zählt nur noch das Datum. Betrifft die Profi-Karte und den Blueprint *Müll – Erinnerung* (Deutsch und Englisch): Karte neu hineinkopieren, Blueprint erneut importieren. Mit einem Helfer „nur Datum“ ändert sich nichts. Auf der Testinstanz geprüft. Gemeldet auf Facebook.

## v1.10 – 23.12.2026

**Verbessert: Stumme Geräte melden – eigenes Skript** – neues Feld *Eigenes Skript (optional)* für WhatsApp, Telegram, Signal & Co. Das Skript bekommt je Meldung `titel` und `nachricht`, wie bei den Ticket-Board-Erinnerungen. Kommen zwei Meldungen auf einmal, gehen sie nacheinander raus. Die Auswahl der Handys darf jetzt leer bleiben. Englische Fassung genauso. Bestehende Automationen laufen unverändert, auf der Testinstanz geprüft. Wunsch von Sascha (Diskussion #10).

## v1.9 – 22.12.2026

**Behoben: Zigbee-Wächter (Deutsch und Englisch) – Fehlalarm bei schnellen Geräten** – der Wächter hat erst gefragt und dann auf die Antwort gewartet. Antwortet ein Gerät in Millisekunden, war die Antwort schon da, bevor er zuhörte. Trifft das alle Geräte in einem Lauf, startet er Zigbee grundlos neu; bei uns ist das am 22.12.2026 nachts passiert. Jetzt hört er zuerst zu und fragt zwei Sekunden später, auch beim Nachprüfen nach dem Neustart. Eingaben bleiben gleich, bestehende Automationen laufen nach dem erneuten Importieren des Blueprints unverändert weiter. Auf der Testinstanz geprüft.

**Verbessert: Saugroboter-Wochenplan – Plan aus Helfern** – Art (Aus / Saugen / Saugen + Wischen) und Uhrzeit lassen sich je Wochentag aus Helfern holen, damit man den Plan auf dem Dashboard umstellt statt im Blueprint. Tage ohne Helfer laufen wie bisher. Dazu ein optionaler Schalter, der die Feiertagspause ein- und ausschaltet. Bestehende Automationen laufen unverändert. Auf der Testinstanz geprüft. So laufen bei uns zwei Roboter.

**Ticket-Board 1.2.0** – eigene Spaltennamen mit `spalten` (oder `columns`), z. B. `neu: Ideen` statt „Reingerotzt“. Nur die genannten Spalten ändern sich, im Ticket steht weiter nur der Schlüssel. Auf der Testinstanz geprüft. Wunsch von Florian auf Facebook.

**Ticket-Board 1.3.0** – ein Ticket kann mehreren Personen gehören (im Ticket mehrere antippen), die Karte zeigt dann alle Avatare, die Personen-Filter finden es bei jedem. Eine Person wird weiter wie bisher gespeichert, alte Tickets bleiben gültig. Neu außerdem `anordnung: untereinander` (oder `layout: stacked`): auf dem Handy stehen die Spalten untereinander statt zum Wischen. Die **Erinnerungen (Stufe 3)** nennen alle Zuständigen und schicken jedem seine Tickets. Beides auf der Testinstanz geprüft. Wünsche von Daniel auf GitHub (ticket-board-card #1) und MavarioX bei simon42.

**Ticket-Board 1.3.1** – behoben: „Meine“ zeigte auch Tickets, die man selbst angelegt, aber jemand anderem zugewiesen hatte. Jetzt: mir zugewiesen, oder von mir gewünscht und noch ohne Zuständige bzw. wartet auf meine Abnahme. Auf der Testinstanz geprüft. Gemeldet von Daniel (ticket-board-card #2).

**Ticket-Board 1.3.2** – leichter für Einsteiger: Über *Karte hinzufügen* nimmt die Karte jetzt eine vorhandene To-do-Liste statt fest `todo.hausmeisterei` (die Einkaufsliste nie). Fehlt die Liste, steht statt „Entität nicht gefunden“ ein Hinweis, wie man sie anlegt, mit den vorhandenen Listen. Sobald die Liste angelegt ist, erscheint das Board ohne Neuladen. Die Anleitung beginnt mit einem Schnellstart in drei Schritten. Auf der Testinstanz geprüft. Anlass: zwei Einsteiger bei simon42 und Facebook, bei denen „nichts angezeigt“ wurde.

**Ticket-Board 1.4.0** – Französisch. Die Karte folgt der Sprache von Home Assistant, mit `language` (oder `sprache`) lässt sie sich fest auf `de`, `en` oder `fr` stellen; Datumsangaben folgen mit. Außerdem heißt die Integration im Hinweis für Einsteiger jetzt richtig „Lokales To-do“. Auf der Testinstanz geprüft. Wunsch von Manu (ticket-board-card #3), der die Übersetzung auch gegengelesen hat. Neu ist auch das Einklappen: Mit `collapsed` (oder `eingeklappt`) bekommt der Kopf einen Pfeil. Eingeklappt zeigt er die Zahl der Tickets je Spalte, wie viele brennen und wie viele überfällig sind; das Symbol links legt ein Ticket an, ohne das Board zu öffnen. `mobile` (`handy`) startet auf dem Handy eingeklappt und am PC offen. Ohne die Option bleibt alles wie bisher. Idee von Julia (Diskussion #8).

**Ticket-Board 1.5.0** – Spalten ausblenden: `spalten_aus` (oder `hidden_columns`) mit `beredet`, `arbeit` und/oder `abnahme`, z. B. `[beredet, abnahme]` für drei Spalten. „Neu“ und „Erledigt“ bleiben immer. Tickets aus einer ausgeblendeten Spalte stehen in der Spalte davor und behalten ihren Status, auch die Zähler im eingeklappten Kopf und die Auswahl im Ticket richten sich danach. Ohne die Option bleibt alles wie bisher. Auf der Testinstanz geprüft. Wunsch von Matze (Diskussion #9).

## v1.8 – 16.12.2026

**Verbessert: Klingel aufs TV – pausiert auch ohne Wiedergabe-Erkennung** – neue Option *Auch pausieren, wenn keine Wiedergabe erkannt wird* (Standard aus). Gedacht für Android TV Remote, das nie „spielt“ meldet: Ist sie an, geht bei jedem Klingeln „Pause“ raus, und weiter geht es nur mit „Weiterschauen“. Der Hinweis „Film ist pausiert“ steht nur dann in der Meldung, wenn wirklich eine Wiedergabe erkannt wurde. Bestehende Automationen laufen unverändert. Englische Fassung genauso (*Pause even if playback can't be detected*). Beigesteuert von @mikaYX in #6 (Issue #4), auf der Testinstanz in beiden Sprachen geprüft. Die Anleitung erklärt außerdem die UniFi-Protect-Warnung (#5), den Test-Knopf an Bedingungen, Eufy-Klingeln und dass Samsung- und LG-Fernseher nicht gehen.

## v1.7 – 13.12.2026

**Verbessert: Klingel aufs Handy und aufs TV – Video-Türklingeln direkt auswählbar** – Ring, Google Nest, UniFi Protect und Aqara melden das Klingeln als Ereignis-Entität (`event.…_ding`), nicht als Sensor. Beide Klingel-Blueprints nehmen die jetzt direkt, ein Hilfssensor ist nicht mehr nötig. Jedes neue Ereignis klingelt; ein Neustart, ein Verbindungsabbruch oder das Neuladen der Integration klingelt nicht. Vibrationssensoren laufen unverändert weiter. Auf der Testinstanz mit einer nachgebauten Ring-Klingel geprüft. Frage von Danilo auf Facebook.

**Neu: Klingel aufs TV auf Englisch** – eigene englische Fassung (`en/doorbell/doorbell_tv.yaml`) mit englischen Feldern, Meldung und Knöpfen am Fernseher („Continue watching“ / „Close picture“), Logik identisch mit der deutschen, auf der Testinstanz geprüft. Die englische Anleitung verweist jetzt auf diese Datei.

**Verbessert: Müll-Karte antippen, Erinnerung hört auf** – die Profi-Karte lässt sich antippen, sobald eine Tonne heute oder morgen dran ist; nach der Rückfrage „Papier rausgestellt?“ zeigt sie „✓ Draußen“. Die Müll-Erinnerung hört auf, sobald der Datums-Helfer gesetzt wird, egal ob per Knopf in der Nachricht oder auf dem Dashboard, und räumt die Nachricht von den Handys. Englische Fassung genauso. Wunsch aus #3.

## v1.6 – 11.12.2026

**Neu: Anwesenheitssimulation im Urlaub** – solange ein Urlaubsmodus-Helfer an ist: erstes Licht mit einstellbarem Versatz zum Sonnenuntergang, zweites Licht und Rollos später, Licht aus zeitversetzt, Rollos morgens auf (vergessene Lichter aus), Zufall bis zu einstellbaren Minuten je Schritt; geht der Urlaubsmodus erst am Abend an, wird der Abend sofort nachgeholt; Ende des Urlaubsmodus bricht ab und öffnet geschlossene Rollos. Passt zu „Urlaubsmodus automatisch einschalten“. Englische Fassung mit englischen Feldern. Anleitung Deutsch und Englisch.

**Neu: Zigbee-Wächter auf Englisch** – eigene englische Fassung (`en/zigbee/zigbee_watchdog.yaml`) mit englischen Feldern und Meldungen, Logik identisch mit der deutschen; beide auf der Testinstanz geprüft. Die englische Anleitung verweist jetzt auf diese Datei.

**Neu: Urlaubsmodus automatisch einschalten** – prüft jeden Abend, ob alle Personen weiter als eine einstellbare Entfernung weg sind, und schaltet dann einen Urlaubsmodus-Helfer ein; Rückfall nach einstellbaren Stunden ohne jemanden zu Hause (auch nach einem Neustart von Home Assistant), Ausnahme-Schalter für Haussitter, Ausschalten beim Heimkommen, Nachricht ans Handy. Englische Fassung mit englischen Feldern. Anleitung Deutsch und Englisch.

## v1.5 – 28.11.2026

**Verbessert: Willkommenslicht** – bis zu fünf Personen statt drei (Farbe 4 und 5 mit Vorgabe Lila und Grün). Wunsch aus der Diskussion #2. Bestehende Automationen laufen unverändert weiter.

**Behoben: Müll – Plan für die Kachel-Karte (Deutsch und Englisch)** – ist der Text-Helfer nur 100 Zeichen lang (die Voreinstellung), kürzt der Blueprint jetzt den Zwei-Wochen-Streifen passend, statt gar nichts zu schreiben. Vorher blieb der Helfer leer und die Karte zeigte „Noch keine Abholtermine“, ohne Fehler im Trace – Home Assistant lehnt zu lange Texte still ab. Gemeldet auf simon42. Die nächsten Termine je Tonne passen immer hinein; mit 255 Zeichen ändert sich nichts. Anleitung um den Fall ergänzt.

**Neu: AWTRIX NG** – die vier AWTRIX-Blueprints (Strompreis, Akku-Ampel, Müll-Ampel, Tür/Tor offen) und die englischen Fassungen haben die Auswahl *Firmware der Uhr: AWTRIX 3 / AWTRIX NG*. Unter NG gehen die Nachrichten an die neuen `cmd/`-Topics mit den NG-Feldnamen; die Meldung „offen“ trägt den Namen der Automation und wird gezielt weggeräumt. Voreingestellt bleibt AWTRIX 3, bestehende Automationen laufen unverändert. Auf der Testinstanz in beiden Modi geprüft und gegen eine echte Uhr mit AWTRIX NG 1.3.0 (alle Befehle `{"ok":true}`). Hinweis von Andreas auf Facebook.

## v1.4 – 26.11.2026

**Neu: Monthly review – your home's "Wrapped" (Englisch)** – eigene englische Fassung des Monatsrückblicks mit englischen Feldnamen und englischer Nachricht (Zahlenformat 1,667 / 21.5). Logik identisch mit der deutschen, beide auf der Testinstanz geprüft. Die deutsche Fassung behält ihre Sprachauswahl.

**README:** Neben jedem Import-Knopf steht die Anleitung, die Import-Hilfe ist nach oben gerückt, und `docs/README.md` ist jetzt das Inhaltsverzeichnis. Jede Anleitung verweist oben auf ihren Blogbeitrag.

## v1.3 – 25.11.2026

**Neu: Morgenbericht – Was war nachts los?** – schreibt nachts in eine Lokale To-do-Liste, was auffällt: Türen und Fenster, die aufgehen (und am Morgen noch offen sind), Schlösser, die aufgeschlossen werden oder nicht zu sind, Bewegung draußen, Geräte länger als 30 Minuten nicht erreichbar, auf Wunsch Stromverbrauch über einer Grenze. Wiederholungen werden hochgezählt statt doppelt eingetragen. Morgens eine Nachricht nur, wenn etwas war; sonst steht „✓ Nacht ruhig“ in der Liste. Idee von Steffen auf Facebook. Anleitung Deutsch und Englisch.

**Neu: Saugroboter – Wochenplan** – ersetzt den Timer in der App: saugen an gewählten Tagen, saugen und wischen an anderen (Umschalten über zwei freie Aktionsfelder, Beispiel Roborock in der Anleitung). Pausiert mit Urlaubsmodus o. Ä., auf Wunsch an Feiertagen, wartet auf Wunsch, bis niemand mehr zu Hause ist. Nachricht bei „fertig“ und „hängt fest“. Anleitung Deutsch und Englisch.

**Neu: Klingel aufs TV** – klingelt es, während der Fernseher läuft, pausiert der Film, die Kamera an der Tür erscheint als Bild-im-Bild und eine Meldung bietet „Weiterschauen“ und „Bild schließen“. Weiter geht es nur mit „Weiterschauen“. Läuft über die App QuickBars auf Android TV / Google TV, ohne zusätzliche Integration. Anleitung Deutsch und Englisch.

**Neu: Smartladen mit Abfahrtszeit (evcc)** – Abfahrt und Ladeziel als Helfer in Home Assistant, der Plan geht über die evcc-Integration an evcc, das die günstigsten Viertelstunden wählt. Zur Abfahrt oder beim Ausschalten wird der Plan gelöscht (100-%-Pläne bleiben in evcc sonst stehen), wird das Auto später angesteckt, wird er neu übergeben. Nachricht „Plan steht“ / „zu nah“ / „Gute Fahrt“. Anleitung Deutsch und Englisch.

**Wecker: neue Optionen** – Sonnenaufgang vor oder ab der Weckzeit, Endfarbe in Kelvin, Taster neben dem Bett springt sofort zum hellen Endlicht, Helligkeit steigt so, wie das Auge sie wahrnimmt.

**Neu: Licht- und Radiowecker** – Sonnenaufgang vor der Weckzeit (rot → orange → warmweiß, oder nur Weißtöne), zur Weckzeit das Radio (direkt oder über Music Assistant). Nur an gewählten Tagen, auf Wunsch nicht an Feiertagen, pausiert im Urlaub. Licht von Hand aus beendet den Sonnenaufgang, danach geht die Lampe gedimmt aus, und das Radio nur, wenn noch derselbe Sender läuft. Anleitung Deutsch und Englisch.

**Neu: Prognose mit Preisband** – Vorlage `glas_preisband` im Glas-Kit (Strompreis als farbiges Band, Jetzt-Preis, günstigste Stunden, die noch kommen, Solar-Prognose heute/morgen; liest Tibber-, Nord-Pool- und EPEX-Spot-Listen in Euro oder Cent) und die Tageskurve `karten/glas/energie_tageskurve.yaml` für die apexcharts-card. Anleitung Deutsch und Englisch.

**Neu: Glas-Kit** (`karten/glas/glas_vorlagen.yaml`) – unsere Optik zum Nachbauen: button-card-Vorlagen für Glas-Kacheln mit Aurora in der Bedeutungsfarbe, Licht-Kachel in der echten Lampenfarbe, Fenster/Tür mit Puls und „seit …“, und eine Statusleiste, die offene Fenster, Rollos, Lichter und Schlösser selbst zählt. Anleitung Deutsch und Englisch.

**Neu: Haus-Wrapped-Karte** (eigenes Repo johnkily/haus-wrapped-card, über den Marketplace installierbar) – die Profi-Variante zum Monatsrückblick: eigene Karte im Stil unseres Haus-Wrapped mit Monatsname, Highlight, Kacheln mit Vergleich, bestem/schwächstem Tag, Tagesbalken und Herkunfts-Balken, Blättern durch die Monate. Rechnet selbst aus der Langzeitstatistik. Deutsch und Englisch.

**Neu: Monatsrückblick – dein Haus-Wrapped** – am 1. jedes Monats eine Nachricht mit den Zahlen des letzten Monats aus der Langzeitstatistik (`recorder.get_statistics`, ab HA 2026.10): Zähler als Monatssumme, Messwerte als Durchschnitt und Höchstwert, Vergleich zum Vormonat, Highlight des Monats, auf Wunsch Umrechnung in E-Auto-Kilometer. Ohne Hilfszähler. Anleitung Deutsch und Englisch.

**Neu: Gute Nacht per Sprachbefehl** – „Hey Google, gute Nacht“ (oder Alexa, Taster, Dashboard) schaltet einen Helfer, Home Assistant macht den Rest: Szenen, Lichter und Geräte aus, Rollos zu, Schlösser nacheinander abschließen – aber nur, wenn die Türkontakte zu sind. Ein Weglicht bleibt noch ein paar Minuten an. Offene Fenster und nicht abgeschlossene Schlösser kommen als Ansage auf den Lautsprecher und aufs Handy. Der Helfer geht danach wieder aus. Optional Frostwarnung (Rollos bleiben oben), Hitzemodus (Rollos nur auf einen Spalt, ausgewählte ganz offen) und Gästemodus (Gästezimmer bleibt unberührt). Anleitung Deutsch und Englisch.

**Ticket-Board 1.1.0** – die Optionen gehen jetzt auch auf Englisch (`title`, `people`, `archive`). Die Karte bekommt ein eigenes Repo (johnkily/ticket-board-card), damit sie über den Marketplace installiert und aktualisiert werden kann.

**Neu: Ticket-Board – Erinnerungen** – Stufe 3 zum Ticket-Board: einmal am Tag eine Nachricht mit fälligen und überfälligen Tickets, Abnahmen, die seit Tagen warten, und „Brennt“-Tickets, die niemand anfasst (auf Wunsch auch alte Ideen). Neue „Brennt“-Tickets kommen sofort. Zuständige bekommen ihre eigenen Tickets auf ihr Handy, dazu feste Handys, Meldung in HA oder ein eigenes Skript (Telegram, Signal, E-Mail). Meldungen auf Deutsch oder Englisch. Die Anleitung zeigt jetzt alle drei Stufen auf einen Blick.

**Neu: Ticket-Board einfach** – Blueprint für ein Board aus zwei oder drei To-do-Listen mit den eingebauten Karten: Abhaken schiebt einen Eintrag in die nächste Liste, Beschreibung und Fälligkeit wandern mit, auf Wunsch Nachricht bei der letzten Spalte. Anleitung zusammen mit der Profi-Karte.

**Neu: Ticket-Board** – eine eigene Karte (`karten/ticket-board/ticket-board-card.js`): Kanban-Board für alles, was im Haus zu tun ist, mit fünf Spalten, Priorität, Zuständigen mit Foto, Fälligkeit, Herzchen, Verlauf/Kommentaren und Abnahme. Die Daten liegen in einer Lokalen To-do-Liste – keine Skripte, keine configuration.yaml. Deutsch und Englisch. Wunsch aus dem Blog und den Facebook-Gruppen.

**Neu: Willkommenslicht** – kommt jemand heim, leuchtet das Licht im Eingang in seiner Farbe; bis zu drei Personen, bei zweien wechseln die Farben. Ende 20 s nach dem Schließen der Haustür (oder sofort, wenn eine weitere Tür aufgeht), danach wieder wie vorher. Nachts gedimmt, bei Dunkelheit auf Wunsch weitere Lampen. Anleitung Deutsch und Englisch.

**Zigbee-Wächter: Koordinator stromlos schalten** – neues optionales Feld „Steckdose des Koordinators“: Hilft der Neustart nicht, schaltet der Wächter die Steckdose 10 Sekunden aus und wieder an, startet Zigbee2MQTT neu und prüft noch einmal; erst danach kommt „antwortet weiter nicht“. Nur WLAN- oder andere Nicht-Zigbee-Steckdosen. Bestehende Automationen unverändert (Feld leer). Wunsch von Walter auf Facebook.

**Zigbee-Wächter: weitere Benachrichtigungen** – neuer, optionaler Abschnitt: Zusätzlich zu den Handys gehen die Meldungen an notify-Entitäten (Telegram, Pushover, Benachrichtigungsgruppe …) und/oder an ein Skript, das `titel` und `nachricht` bekommt – damit gehen auch Signal, E-Mail (SMTP) und Threema, Vorlage in der Anleitung. Fehlt eine Entität oder das Skript, läuft der Wächter trotzdem weiter. Bestehende Automationen laufen unverändert (Felder leer). Wunsch von Stefan auf Facebook.

**Müll-Erinnerung: erinnern, bis die Tonne draußen ist** – neue Option „Wiederholen, bis bestätigt“: Die Nachricht hat einen Knopf „Rausgestellt ✅“ und kommt stündlich wieder, bis jemand tippt (längstens bis 21 Uhr); Tippen löscht sie auf allen Handys. Optional ein Datums-Helfer – die Profi-Karte zeigt dann „✓ Draußen“ statt zu wackeln – und ein Pause-Schalter (z. B. Urlaubsmodus). „Nur Handys, die zu Hause sind“: Ist niemand zu Hause, bekommen jetzt alle Bescheid. Bestehende Automationen laufen unverändert weiter (Vorgabe aus). Idee von Stefan auf Facebook.

**Neu: Stumme Geräte melden** – prüft stündlich die „Last seen“-Entitäten von Zigbee2MQTT und meldet Geräte, die sich länger als 48 Stunden nicht gemeldet haben (meist leere Batterie), nach dem Tausch „Wieder da“, auf Wunsch eine Wochenübersicht mit fast leeren Batterien. Fällt Zigbee2MQTT ganz aus, gibt es eine einzige Meldung statt vieler. Deutsch und Englisch. Wunsch aus den Blog-Kommentaren zum Batterie-Beitrag.

**Müll-Karte Profi:** Die wackelnde Kachel wird beim Drehen leicht verkleinert – vorher schnitt button-card die Ecken ab (Hinweis von Frank auf Facebook). Karte neu hineinkopieren. In der Anleitung: iCal-Link kopieren statt anklicken, und was beim Jahreswechsel zu tun ist.

**English versions:** Türen abschließen, AWTRIX-Strompreis, AWTRIX-Müll-Ampel, Müll-Plan und Müll-Erinnerung gibt es jetzt auch mit englischen Feldnamen, Stichwörtern und Meldungen (`blueprints/automation/en/…`, Strompreis mit Dezimalpunkt). Erzeugt aus dem deutschen Original mit `tools/englisch.py` – die deutsche Datei bleibt unverändert. Anregung aus dem HA-Forum (danke, fleskefjes).

**Neu:** Zigbee-Wächter – fragt alle 5 Minuten Zigbee-Geräte über Zigbee2MQTT nach ihrem Zustand; antwortet keines, startet er Zigbee-Chip (z. B. SMLIGHT SLZB-06) und Zigbee2MQTT neu und meldet das Ergebnis. Höchstens ein Neustart pro Sperrzeit.

**Müll: Stichwörter ausschließen** – ein `!` davor sortiert Termine aus, z. B. `Restmüll, !Container`, wenn der Entsorger „Restmüll“ und „Restmüll Container“ getrennt führt. In *Müll – Plan*, *Müll – Erinnerung* und der AWTRIX-Müll-Ampel; bestehende Stichwörter funktionieren unverändert. Wunsch aus Issue #1 (danke, RealMunichMan). Blueprint unter *Blueprints → ⋮ → Blueprint erneut importieren* aktualisieren.

**Müll-Karten:** Werden zwei Tonnen am selben Tag abgeholt, nennt „Als Nächstes“ jetzt beide; in der Profi-Variante leuchten beide Kacheln und das Kästchen im Streifen ist in beide Farben geteilt. Hinweis aus dem simon42-Forum (danke, moonsorrox). Karte neu hineinkopieren – der Blueprint bleibt unverändert.

## v1.2 – 03.11.2026

**Neu:** Türen abschließen, wenn niemand zu Hause ist – schließt die smarten Schlösser ab, die noch offen sind, sobald alle ausgewählten Personen eine Weile weg sind. Eine Tür, die laut Kontakt offen steht, wird nicht verriegelt, sondern gemeldet. Mit Ausnahme-Schalter für Gäste.

**Anleitungen auf Englisch** unter `docs/en/` (die Feldnamen in den Blueprints bleiben deutsch, die Anleitungen nennen sie mit Übersetzung) und eine englische Müll-Kachel-Karte.

**Sonst:** README nach den Seiten unseres Dashboards gegliedert, GIFs von AWTRIX-Uhr und Müll-Karte, aktuelle Nuki-Modelle und ein Shelly-Beispiel in den Anleitungen. Die Beschreibungen der Blueprints verlinken die Anleitung und bitten um einen ⭐ – an der Funktion ändert sich nichts.

## v1.1 – 24.10.2026

**Neu:** AWTRIX – Warnung, solange Tür oder Tor offen ist. Eine Ecke blinkt, optional eine Meldung, die bis zum Schließen stehen bleibt; Verzögerung einstellbar. Angeregt durch eine Frage im Home-Assistant-Forum.

Die übrigen Blueprints sind unverändert.

## v1.0 – 23.10.2026

Erste Version. Jeder Baustein ist auf einem frisch installierten Home Assistant (HAOS 18.3, Core 2026.10) mit dem Import-Knopf von GitHub installiert und durchgetestet.

**Blueprints**
- AWTRIX – aktueller Strompreis (grün/gelb/rot, €/kWh und ct/kWh, mehrere Uhren)
- AWTRIX – Akku-Ampel in der Ecke
- AWTRIX – Müll-Ampel in der Ecke (jeder Abfallkalender)
- Klingel – Nachricht mit Kamerabild aufs Handy
- Sonnenschutz je Fassade
- Waschmaschine, Trockner & Co. – fertig melden
- Müll – Erinnerung am Vorabend
- Müll – Plan für die Kachel-Karte

**Karten**
- Müll-Kachel-Karte (nur eingebaute Karten)
- Müll-Kachel-Karte, Profi-Variante (button-card)
- Müll-Karte, schlichte Variante

**Aktualisieren:** In Home Assistant unter *Blueprints* auf die drei Punkte → „Blueprint erneut importieren“. Deine Einstellungen bleiben erhalten.
