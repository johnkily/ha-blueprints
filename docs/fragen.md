# Häufige Fragen

🇬🇧 [English version](en/fragen.md)

Das hier wurde ich schon ein paarmal gefragt. Zu jedem Blueprint und jeder Karte gibt es außerdem eine eigene [Anleitung](README.md).

## Karten

**„Custom element doesn't exist“**
Nach dem Herunterladen im Marketplace (früher HACS) die App bzw. den Browser einmal komplett neu laden. Von Hand installiert: Prüf, ob die Ressource eingetragen ist (*Einstellungen → Dashboards → ⋮ → Ressourcen*).

**Nach einem Update sehe ich noch die alte Version**
App bzw. Browser neu laden. Von Hand installiert: in der Ressource die Zahl hinter `?v=` hochzählen.

**Kann ich im Ticket-Board die Spalten umbenennen?**
Ja, mit `spalten:` oder seit 1.8.0 im Formular beim Bearbeiten der Karte. Wie das aussieht, steht in der [Anleitung](ticket_board.md).

**Kann ich Tickets gruppieren, zum Beispiel nach „Dach“ oder „Elektro“?**
Ja, seit 1.6.0 mit `betrifft: true`. Am Ticket gibst du dann einen freien Text ein. Tippst du darauf, siehst du nur noch, was dazugehört. Die Suche findet den Text auch. Seit 1.9.0 stehen die Gruppen mit `gruppen: true` als Knöpfe oben in der Karte, am Ticket wählst du sie dann einfach aus.

**Kann das Board mit meinen eigenen Tickets starten?**
Ja, mit `filter: meine`. Dafür muss dein Home-Assistant-Benutzer mit deiner Person verknüpft sein (*Einstellungen → Personen*).

## Blueprints

**Wie bekomme ich eine neue Version?**
*Einstellungen → Automationen & Szenen → Blueprints*, dort auf die drei Punkte und **„Blueprint erneut importieren“**. Deine Einstellungen bleiben erhalten.

**Mein Abfallkalender hat Termine, die ich nicht brauche**
Setz ein Ausrufezeichen vor das Stichwort. `Restmüll, !Container` erkennt die Tonne und lässt den Container weg. Mehr dazu in der [Müll-Anleitung](muell.md).

**Klingel aufs TV: Der Film pausiert nicht**
Nimm als Fernseher den Eintrag aus **Android TV Remote**. Der meldet allerdings nie „spielt“. Wähl dann unter *Wiedergabe erkennen über* einen zweiten Eintrag oder schalte *Auch pausieren, wenn keine Wiedergabe erkannt wird* ein. Mehr dazu in der [Anleitung](klingel_tv.md).

## Fehler und Ideen

Fehler schaue ich mir so bald wie möglich an. Ideen sammle ich und gehe sie einmal in der Woche durch. Nicht jede wird gebaut, aber ich lese alle. Schreib gern auf Deutsch oder Englisch, am besten direkt im Repo der Karte: [Ticket-Board](https://github.com/johnkily/ticket-board-card/issues/new/choose), [Müll-Karte](https://github.com/johnkily/bin-tiles-card/issues/new/choose), [Haus-Wrapped](https://github.com/johnkily/haus-wrapped-card/issues/new/choose), [Kochmodus](https://github.com/johnkily/cooking-mode-card/issues/new/choose). Alles zu den Blueprints kommt [hier rein](https://github.com/johnkily/ha-blueprints/issues/new/choose).

**Klappt es nicht?** [Hier melden](https://github.com/johnkily/ha-blueprints/issues/new?template=fehler.yml&baustein=H%C3%A4ufige%20Fragen) – mit Home-Assistant-Version und Trace kann ich am schnellsten helfen. <!-- melden -->
