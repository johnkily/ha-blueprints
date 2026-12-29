# Müll: Kachel-Karte, Erinnerung und Ampel

*[English version](en/muell.md)*

*📰 Im Blog: [Müllkalender in Home Assistant: Karte und Erinnerung](https://kilysworld.com/2026/10/28/welche-tonne-muss-raus-muell-karte-und-erinnerung-fuer-home-assistant/) – wie wir das im Alltag nutzen, mit Fotos*

<!-- getestet -->*✅ Getestet auf unserer Test-Instanz (Home Assistant 2026.12.3) am 22.12.2026*<!-- /getestet -->

Alles aus einem Abfallkalender, ohne `configuration.yaml`. Die Kachel-Karte gibt es fertig aus dem Marketplace (früher HACS), es geht aber auch ganz ohne Erweiterungen:

- **Kachel-Karte** fürs Dashboard: vier Tonnen mit „in 6 Tagen“, darunter zwei Wochen als Mini-Kalender mit farbigen Punkten und „Als Nächstes“ – wahlweise als [Profi-Variante](#profi-variante-unsere-karte-mit-button-card) mit farbigen Kacheln (button-card).
- **Erinnerung am Vorabend** (Blueprint): „🟦 Papier, 🟨 Gelber Sack – bitte heute Abend rausstellen.“
- **Müll-Ampel** auf der AWTRIX-Pixeluhr (Blueprint): siehe [AWTRIX-Anleitung](awtrix.md#müll-ampel).

![Müll-Kachel-Karte](bilder/muell_kacheln.png)

## 1. Abfallkalender einbinden

Fast jede Stadt oder jeder Entsorger bietet den Abfuhrkalender als **ICS-Datei** oder **Kalender-Abo** an (Suchbegriffe: „Abfallkalender ICS“ + Stadtname).

1. Den Link zur ICS-Datei kopieren (er endet meist auf `.ics`). **Nicht anklicken** – sonst lädt der Browser die Datei nur herunter. Am PC mit der rechten Maustaste auf den Link → „Link-Adresse kopieren“, am Handy den Link lange gedrückt halten → „Link kopieren“.
2. In Home Assistant: *Einstellungen → Geräte & Dienste → Integration hinzufügen* → **Remote Calendar**.
3. Name „Abfall“ eintragen und den Link einfügen. Der Kalender heißt dann `calendar.abfall`.

Alternativ liefert die Integration [Waste Collection Schedule](https://github.com/mampfes/hacs_waste_collection_schedule) aus dem Marketplace (früher HACS) für sehr viele Städte direkt einen Kalender.

**Neues Jahr, neuer Link?** Manche Entsorger stellen jedes Jahr einen neuen Kalender-Link bereit. Dann zeigt die Karte ab Januar keine Termine mehr. Neuen Link holen, die Remote-Calendar-Integration löschen und mit demselben Namen neu anlegen – der Kalender heißt dann wieder `calendar.abfall`, Karte und Blueprints laufen ohne Änderung weiter. Waste Collection Schedule holt die Termine fürs neue Jahr dagegen von selbst.

## 2. Kachel-Karte

### Am einfachsten: die fertige Karte

Die [Müll-Kacheln-Karte](https://github.com/johnkily/bin-tiles-card#deutsch) liest den Abfallkalender selbst. Du brauchst dafür keinen Helfer, keinen Blueprint und keinen Code.

![Fertige Müllkarte: Papier steht schon draußen, Gelb ist morgen dran, Bio und Rest in 5 Tagen](bilder/muell_fertige_karte.png)

[![Im Marketplace öffnen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=johnkily&repository=bin-tiles-card&category=plugin)

1. Auf den Knopf tippen. Beim ersten Mal den Hinweis zu Erweiterungen aus der Community bestätigen.
2. **Installieren**, danach **Neu laden**.

Die Karte steht in der offiziellen Liste, du findest sie im Marketplace also auch über die Suche nach „Bin Tiles“.

**Einrichten:** Dashboard → **Bearbeiten** → **Karte hinzufügen** → **Nach Karte** → **Müll-Kacheln / Bin Tiles**, Abfallkalender auswählen, speichern. Andere Tonnen, der Helfer für „✓ Draußen“ und alle Optionen stehen in der [Anleitung der Karte](https://github.com/johnkily/bin-tiles-card#deutsch).

### Ohne Marketplace: die Karte mit Bordmitteln

Die Karte braucht die Termine **je Tonne**. Die sammelt ein Blueprint in einem Text-Helfer.

**a) Helfer anlegen:** *Einstellungen → Geräte & Dienste → Helfer → Helfer erstellen → **Text***. Name **Müll-Plan**, maximale Länge **255** – unter *Erweiterte Einstellungen*, voreingestellt sind nur 100. (Home Assistant nennt ihn dann `input_text.mull_plan` – das „ü“ wird zu „u“.)

**b) Blueprint „Müll – Plan für die Kachel-Karte“:**

[![Importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fjohnkily%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fmuell%2Fmuell_plan.yaml)

Unter *Einstellungen → Automationen & Szenen → Blueprints* öffnen, **Abfallkalender** und den Helfer **Müll-Plan** auswählen, speichern. Er aktualisiert sich alle drei Stunden, nach Mitternacht und beim Start von Home Assistant.

**c) Karte einfügen:** Dashboard → **Bearbeiten** → **Karte hinzufügen** → ganz unten **Manuell** → alles hineinkopieren → **Speichern**.

```yaml
# Müll-Kachel-Karte für Home Assistant – nur die eingebaute Markdown-Karte, nichts aus dem Marketplace.
# Braucht den Text-Helfer „Müll-Plan“ (input_text.mull_plan), den der Blueprint
# „Müll – Plan für die Kachel-Karte“ füllt.
# Einfügen: Dashboard bearbeiten → Karte hinzufügen → ganz unten „Manuell“ →
# alles hier hineinkopieren → Speichern. Heißt dein Helfer anders, Zeile 14 anpassen.
# Anleitung: https://github.com/johnkily/ha-blueprints/blob/main/docs/muell.md
type: markdown
content: |
  {%- set tonnen = {
    'p': {'name': 'Papier', 'icon': 'mdi:package-variant', 'farbe': '#42a5f5'},
    'b': {'name': 'Bio', 'icon': 'mdi:leaf', 'farbe': '#66bb6a'},
    'g': {'name': 'Gelb', 'icon': 'mdi:recycle-variant', 'farbe': '#ffb300'},
    'r': {'name': 'Rest', 'icon': 'mdi:trash-can-outline', 'farbe': '#9e9e9e'}} -%}
  {%- set roh = states('input_text.mull_plan') -%}
  {%- set wt = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So'] -%}
  {%- set heute = now().date() -%}
  {%- set teile = roh.split('|') if '|' in roh else ['', ''] -%}
  {%- set ns = namespace(l=[]) -%}
  {%- for x in teile[0].split() if x[0] in tonnen and x[1:] | as_datetime is not none -%}
    {%- set tag = (x[1:] | as_datetime).date() -%}
    {%- set ns.l = ns.l + [{'k': x[0], 'tag': tag, 'tage': (tag - heute).days}] -%}
  {%- endfor -%}
  {%- set liste = ns.l | sort(attribute='tage') -%}
  {%- if liste | count == 0 -%}
  Noch keine Abholtermine – läuft der Blueprint „Müll – Plan für die Kachel-Karte“?
  {%- else -%}
  <table width="100%"><tr>
  {%- for t in liste %}{% set c = tonnen[t.k] %}
  <td align="center" width="25%"><font color="{{ c.farbe }}"><ha-icon icon="{{ c.icon }}"></ha-icon></font><br><b>{{ c.name | upper }}</b><br><font color="{{ c.farbe }}"><b>{% if t.tage <= 0 %}Heute{% elif t.tage == 1 %}Morgen{% else %}{{ t.tage }} Tage{% endif %}</b></font><br><small>{{ wt[t.tag.weekday()] }} {{ t.tag.strftime('%d.%m.') }}</small></td>
  {%- endfor %}
  </tr></table>

  <table width="100%">
  {%- for woche in [0, 7] %}<tr>
  {%- for i in range(woche, woche + 7) %}{% set d = heute + timedelta(days=i) %}
  <td align="center" width="14%"><small>{{ wt[d.weekday()] }}<br>{% if i == 0 %}<b>{{ d.day }}</b>{% else %}{{ d.day }}{% endif %}</small><br>{% for s in teile[1].split() if s[:10] == d.isoformat() and s[10:] in tonnen %}<font color="{{ tonnen[s[10:]].farbe }}">●</font>{% else %}&nbsp;{% endfor %}</td>
  {%- endfor %}</tr>
  {%- endfor %}
  </table>

  {% set n = liste[0] %}{% set nx = namespace(icons='', namen=[]) %}{% for t in liste if t.tage == n.tage %}{% set nx.icons = nx.icons ~ '<ha-icon icon="' ~ tonnen[t.k].icon ~ '"></ha-icon>' %}{% set nx.namen = nx.namen + [tonnen[t.k].name] %}{% endfor -%}
  {{ nx.icons }} Als Nächstes: **{{ nx.namen | join(' + ') }}** · {{ wt[n.tag.weekday()] }} {{ n.tag.strftime('%d.%m.') }} · {% if n.tage <= 0 %}heute{% elif n.tage == 1 %}morgen{% else %}in {{ n.tage }} Tagen{% endif %}
  {%- if n.tage == 1 and now().hour >= 15 %}

  <ha-alert alert-type="warning">Heute Abend rausstellen!</ha-alert>
  {%- endif %}
  {%- endif %}
```

Die Tonnen sind nach der nächsten Abholung sortiert. Nachmittags vor einer Abholung erscheint „Heute Abend rausstellen!“. Werden zwei Tonnen am selben Tag abgeholt, nennt „Als Nächstes“ beide, und im Streifen stehen beide Punkte (in der Profi-Variante ist das Kästchen geteilt):

![Profi-Variante: Gelb und Papier am selben Tag – beide Kacheln leuchten, das Kästchen im Streifen ist geteilt](bilder/muell_zwei_tonnen.png)

### Ohne Helfer: die schlichte Variante

Wer keinen Helfer anlegen möchte: Diese Karte liest den nächsten Termin direkt aus dem Kalender (nur die nächste Tonne, darunter die Wochenliste).

<details><summary>Schlichte Karte anzeigen</summary>

```yaml
# Müll-Karte für Home Assistant – nur eingebaute Karten, nichts aus dem Marketplace.
# Einfügen: Dashboard bearbeiten → Karte hinzufügen → ganz unten „Manuell“ →
# alles hier hineinkopieren → in Zeile 11 und 38 „calendar.abfall“ durch deinen
# Abfallkalender ersetzen → Speichern.
# Anleitung: https://github.com/johnkily/ha-blueprints/blob/main/docs/muell.md
type: vertical-stack
cards:
  - type: markdown
    title: 🗑️ Müllabfuhr
    content: |
      {%- set k = 'calendar.abfall' -%}
      {%- set titel = state_attr(k, 'message') -%}
      {%- set beginn = state_attr(k, 'start_time') -%}
      {%- if titel and beginn -%}
      {%- set tag = as_datetime(beginn).date() -%}
      {%- set tage = (tag - now().date()).days -%}
      {%- set t = titel | lower -%}
      {%- if 'papier' in t or 'blau' in t or 'ppk' in t -%}{%- set z = '🟦' -%}
      {%- elif 'gelb' in t or 'wertstoff' in t or 'verpackung' in t -%}{%- set z = '🟨' -%}
      {%- elif 'bio' in t or 'grün' in t or 'braun' in t or 'kompost' in t -%}{%- set z = '🟫' -%}
      {%- elif 'rest' in t or 'grau' in t or 'schwarz' in t -%}{%- set z = '⬛' -%}
      {%- else -%}{%- set z = '🗑️' -%}{%- endif -%}
      {%- set wt = ['Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag', 'Sonntag'][tag.weekday()] %}
      ## {{ z }} {{ titel }}

      **{% if tage <= 0 %}Heute{% elif tage == 1 %}Morgen{% else %}In {{ tage }} Tagen{% endif %}** · {{ wt }}, {{ tag.strftime('%d.%m.') }}
      {% if tage == 1 and now().hour >= 15 %}
      <ha-alert alert-type="warning">Heute Abend rausstellen!</ha-alert>
      {% elif tage <= 0 %}
      <ha-alert alert-type="info">Heute ist Abholung.</ha-alert>
      {% endif %}
      {%- else -%}
      Kein Termin im Kalender.
      {%- endif %}
  - type: calendar
    initial_view: listWeek
    entities:
      - calendar.abfall
```

</details>

### Profi-Variante: unsere Karte mit button-card

So sieht die Karte bei uns zu Hause aus – farbige Kacheln, die nächste Tonne leuchtet, bei „Morgen“ wackelt sie, darunter zwei Wochen als farbige Kästchen:

![Müll-Karte, Profi-Variante in Bewegung](bilder/muell_karte.gif)

![Müll-Karte, Profi-Variante](bilder/muell_profi.png)

Sie nutzt **dieselben Daten** wie die Kachel-Karte oben (Helfer *Müll-Plan* + Blueprint *Müll – Plan*), braucht aber die Frontend-Erweiterung **button-card** aus dem Marketplace (früher HACS). Einen Template-Sensor oder YAML-Dateien braucht sie nicht.

1. Den **Marketplace** öffnen: ab Home Assistant 2026.11 eingebaut unter *Einstellungen → Marketplace* (beim ersten Mal den Hinweis bestätigen). Ältere Versionen: [HACS installieren](https://hacs.xyz/docs/use/download/download/).
2. **button-card** installieren: [![Im Marketplace öffnen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=custom-cards&repository=button-card&category=plugin) → **Herunterladen** → danach die Seite im Browser neu laden (bzw. die App neu starten).
3. Helfer **Müll-Plan** und Blueprint **Müll – Plan** wie in Schritt 2a und 2b einrichten (falls noch nicht geschehen).
4. Karte einfügen: Dashboard → **Bearbeiten** → **Karte hinzufügen** → **Manuell** → den Code unten hineinkopieren → **Speichern**.

<details><summary>Code der Profi-Karte anzeigen</summary>

```yaml
# Müll-Kachel-Karte – Profi-Variante (so sieht sie bei uns aus)
# Braucht: Frontend-Erweiterung „button-card“ (Marketplace, früher HACS) und den Text-Helfer
# „Müll-Plan“ (input_text.mull_plan), gefüllt vom Blueprint
# „Müll – Plan für die Kachel-Karte“. Keine YAML-Dateien, kein Template-Sensor.
# Einfügen: Dashboard bearbeiten → Karte hinzufügen → „Manuell“ → hineinkopieren.
# Heißt dein Helfer anders, Zeile 9 anpassen.
# Optional: Datums-Helfer „Müll rausgestellt“ (input_datetime.mull_rausgestellt) aus dem
# Blueprint „Müll – Erinnerung“ – nach dem Tippen auf „Rausgestellt“ zeigt die Tonne „✓ Draußen“.
# Mit diesem Helfer lässt sich die Karte auch antippen, wenn die Tonne heute oder morgen dran ist:
# Nach einer Rückfrage gilt sie als rausgestellt, und die Erinnerung hört auf.
# Anleitung: https://github.com/johnkily/ha-blueprints/blob/main/docs/muell.md#profi-variante
type: custom:button-card
entity: input_text.mull_plan
# sun.sun ändert sich alle paar Minuten – so zählt die Karte auch nach Mitternacht richtig weiter
triggers_update:
  - sun.sun
  - input_datetime.mull_rausgestellt
show_name: false
show_icon: false
show_state: false
# Tonne heute oder morgen dran und noch nicht bestätigt? Dann { iso, namen }, sonst nichts.
variables:
  faellig: |
    [[[
      const NAMEN = { p: 'Papier', b: 'Bio', g: 'Gelber Sack', r: 'Restmüll' };
      const helfer = states['input_datetime.mull_rausgestellt'];
      const roh = (entity && entity.state) || '';
      if (!helfer || !roh.includes('|')) return null;
      const heute = new Date(); heute.setHours(0, 0, 0, 0);
      const liste = roh.split('|')[0].trim().split(/\s+/).filter(x => NAMEN[x[0]])
        .map(x => ({ k: x[0], iso: x.slice(1), tage: Math.round((new Date(x.slice(1) + 'T00:00:00') - heute) / 86400000) }))
        .filter(t => t.tage >= 0).sort((a, b) => a.tage - b.tage);
      // Der Helfer merkt sich das letzte bestätigte Abholdatum – alles bis dahin war draußen, auch die Tonne vom Vortag
      const raus = /^\d{4}-\d{2}-\d{2}/.test(helfer.state) ? helfer.state.slice(0, 10) : '';
      const n = liste.find(t => t.iso > raus);
      if (!n || n.tage > 1) return null;
      const gleich = liste.filter(t => t.tage === n.tage).map(t => NAMEN[t.k]);
      return { iso: n.iso, namen: gleich.join(' und ') };
    ]]]
# Antippen nur, solange eine Tonne fällig ist – sonst passiert nichts
tap_action:
  action: "[[[ return variables.faellig ? 'perform-action' : 'none' ]]]"
  perform_action: input_datetime.set_datetime
  target:
    entity_id: input_datetime.mull_rausgestellt
  data:
    date: "[[[ return variables.faellig ? variables.faellig.iso : '' ]]]"
  confirmation:
    text: "[[[ return variables.faellig ? variables.faellig.namen + ' rausgestellt?' : '' ]]]"
styles:
  card:
    - padding: 0
    - background: none
    - border: none
    - box-shadow: none
  grid:
    - grid-template-areas: '"muell"'
    - grid-template-columns: 1fr
  custom_fields:
    muell:
      - width: 100%
extra_styles: |
  @keyframes muell-wackeln {
    /* beim Drehen leicht verkleinern – sonst schneidet button-card die Ecken ab */
    0% { transform: rotate(0deg) scale(1); } 25% { transform: rotate(-5deg) scale(.88); }
    50% { transform: rotate(5deg) scale(.88); } 75% { transform: rotate(-3deg) scale(.94); } 100% { transform: rotate(0deg) scale(1); }
  }
  @keyframes muell-leuchten {
    0%, 100% { box-shadow: inset 0 0 0 1px rgba(255,255,255,.25), 0 0 2px rgba(255,255,255,.1); }
    50% { box-shadow: inset 0 0 0 1px rgba(255,255,255,.45), 0 0 16px var(--glow-color); }
  }
custom_fields:
  muell: |
    [[[
      const TONNEN = {
        p: { name: 'Papier', icon: 'mdi:package-variant', farbe: '#64b5f6', glow: '100,181,246', pill: '#1565c0',
             bg: 'linear-gradient(145deg, rgba(25,118,210,.4) 0%, rgba(13,71,161,.18) 100%)' },
        b: { name: 'Bio', icon: 'mdi:leaf', farbe: '#81c784', glow: '129,199,132', pill: '#2e7d32',
             bg: 'linear-gradient(145deg, rgba(56,142,60,.4) 0%, rgba(27,94,32,.18) 100%)' },
        g: { name: 'Gelb', icon: 'mdi:recycle-variant', farbe: '#ffd54f', glow: '255,213,79', pill: '#f57f17',
             bg: 'linear-gradient(145deg, rgba(245,127,23,.4) 0%, rgba(230,81,0,.18) 100%)' },
        r: { name: 'Rest', icon: 'mdi:trash-can-outline', farbe: '#e0e0e0', glow: '200,200,200', pill: '#424242',
             bg: 'linear-gradient(145deg, rgba(66,66,66,.4) 0%, rgba(33,33,33,.18) 100%)' }
      };
      const WT = ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'];
      // per Knopf in der Erinnerung als rausgestellt bestätigt (optional, Abholdatum)
      const helfer = (states['input_datetime.mull_rausgestellt'] || {}).state || '';
      const RAUS = /^\d{4}-\d{2}-\d{2}/.test(helfer) ? helfer.slice(0, 10) : '';   // klappt auch mit Uhrzeit im Helfer
      const roh = (entity && entity.state) || '';
      if (!roh.includes('|')) {
        return '<div style="white-space:normal;opacity:.6;padding:12px;">Noch keine Abholtermine – läuft der Blueprint „Müll – Plan für die Kachel-Karte“?</div>';
      }
      const teile = roh.split('|');
      const heute = new Date(); heute.setHours(0, 0, 0, 0);
      const datum = (iso) => new Date(iso + 'T00:00:00');
      const liste = teile[0].trim().split(/\s+/).filter(x => TONNEN[x[0]])
        .map(x => ({ k: x[0], iso: x.slice(1), d: datum(x.slice(1)) }))
        .map(t => ({ ...t, tage: Math.round((t.d - heute) / 86400000) }))
        .sort((a, b) => a.tage - b.tage);
      if (!liste.length) return '<div style="opacity:.6;padding:12px;">Keine Abholtermine.</div>';

      let kacheln = '';
      liste.forEach((t, i) => {
        const c = TONNEN[t.k];
        let label = t.tage + ' Tage';
        let tag = WT[t.d.getDay()] + ' ' + t.d.getDate() + '.' + (t.d.getMonth() + 1) + '.';
        let rand = '1px solid rgba(127,127,127,.25)';
        let extra = '';
        if (t.tage === liste[0].tage) {                // alle Tonnen des nächsten Abholtags
          rand = '1px solid rgba(' + c.glow + ',.9)';
          extra = 'box-shadow:inset 0 0 0 1px rgba(' + c.glow + ',.45),0 0 12px rgba(' + c.glow + ',.4);';
        }
        if (t.tage <= 0) {
          label = 'Heute'; tag = ''; rand = '2px solid rgba(255,255,255,.85)';
          extra = 'animation:muell-wackeln 1s ease-in-out infinite,muell-leuchten 2s infinite;--glow-color:' + c.farbe + ';';
        } else if (t.tage === 1) {
          label = 'Morgen'; tag = '';
          extra += 'animation:muell-wackeln 2.5s ease-in-out infinite;';
        }
        let pill = c.pill, schrift = '#fff';
        if (t.tage <= 1 && t.iso <= RAUS) {            // rausgestellt: Haken statt Wackeln
          label = '✓ Draußen'; tag = '';
          rand = '1px solid rgba(' + c.glow + ',.9)';
          extra = 'box-shadow:inset 0 0 0 1px rgba(' + c.glow + ',.45),0 0 12px rgba(' + c.glow + ',.4);';
          pill = 'rgba(255,255,255,.92)'; schrift = '#1b5e20';
        }
        kacheln += '<div style="flex:1;min-width:0;background:' + c.bg + ';border:' + rand + ';border-radius:18px;'
          + 'display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:8px 2px;'
          + 'height:115px;box-sizing:border-box;' + extra + '">'
          + '<ha-icon icon="' + c.icon + '" style="--mdc-icon-size:36px;color:' + c.farbe + ';margin:0;"></ha-icon>'
          + '<div style="font-size:10px;font-weight:700;letter-spacing:.5px;text-transform:uppercase;opacity:.8;line-height:1;">' + c.name + '</div>'
          + '<div style="background:' + pill + ';color:' + schrift + ';font-size:11px;font-weight:800;padding:2px 9px;border-radius:12px;line-height:1.3;">' + label + '</div>'
          + '<div style="font-size:9px;opacity:.55;line-height:1.2;min-height:11px;">' + tag + '</div></div>';
      });

      const termine = (teile[1] || '').trim().split(/\s+/).filter(Boolean);
      let band = '';
      for (let i = 0; i < 14; i++) {
        const d = new Date(heute); d.setDate(d.getDate() + i);
        const iso = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
        // mehrere Tonnen am selben Tag: Kästchen in gleich breite Farbstreifen teilen
        const treffer = termine.filter(s => s.slice(0, 10) === iso && TONNEN[s.slice(10)]).map(s => TONNEN[s.slice(10)].pill);
        const fuellung = treffer.length > 1
          ? 'linear-gradient(90deg,' + treffer.map((f, j) => f + ' ' + Math.round(j * 100 / treffer.length) + '% '
            + Math.round((j + 1) * 100 / treffer.length) + '%').join(',') + ')'
          : (treffer[0] || 'rgba(127,127,127,.12)');
        const we = d.getDay() === 0 || d.getDay() === 6;
        band += '<div style="flex:1;min-width:0;text-align:center;">'
          + '<div style="font-size:9px;opacity:' + (we ? .65 : .4) + ';line-height:1;">' + WT[d.getDay()] + '</div>'
          + '<div style="height:19px;margin-top:2px;border-radius:5px;background:' + fuellung + ';'
          + (i === 0 ? 'border:1px solid rgba(127,127,127,.6);' : '')
          + 'display:flex;align-items:center;justify-content:center;font-size:9px;font-weight:' + (treffer.length ? 700 : 400) + ';'
          + 'color:' + (treffer.length ? '#fff' : 'var(--secondary-text-color)') + ';">' + d.getDate() + '</div></div>';
      }

      // steht die Tonne von heute schon draußen und morgen ist die nächste dran, geht es in der Zeile um die nächste
      const n = (variables.faellig && liste.find(t => t.iso === variables.faellig.iso)) || liste[0];
      const gleich = liste.filter(t => t.tage === n.tage);   // zwei Tonnen am selben Tag
      const wann = n.tage <= 0 ? 'heute' : (n.tage === 1 ? 'morgen' : 'in ' + n.tage + ' Tagen');
      const draussen = n.tage <= 1 && n.iso <= RAUS;
      const hinweis = (draussen ? ' · <b style="color:#66bb6a;">✓ steht draußen</b>'
        : ((n.tage === 1 && new Date().getHours() >= 15) ? ' · <b>heute Abend rausstellen!</b>' : ''))
        + (variables.faellig ? ' <span style="opacity:.6;">· antippen, wenn sie draußen ist</span>' : '');
      const zeile = '<div style="display:flex;align-items:center;gap:10px;margin-top:10px;padding:10px 14px;border-radius:14px;'
        + 'background:rgba(127,127,127,.1);font-size:13px;text-align:left;">'
        + gleich.map(t => '<ha-icon icon="' + TONNEN[t.k].icon + '" style="--mdc-icon-size:20px;color:' + TONNEN[t.k].farbe
          + ';margin:0;"></ha-icon>').join('')
        + '<span>Als Nächstes: <b>' + gleich.map(t => TONNEN[t.k].name).join(' + ') + '</b> · ' + WT[n.d.getDay()] + ' ' + n.d.getDate() + '.' + (n.d.getMonth() + 1) + '. · ' + wann + hinweis + '</span></div>';

      return '<div style="white-space:normal;width:100%;">'
        + '<div style="display:flex;gap:8px;">' + kacheln + '</div>'
        + '<div style="margin-top:7px;display:flex;gap:3px;">' + band + '</div>' + zeile + '</div>';
    ]]]
```

</details>

Farben, Icons und Namen stehen oben im Code im Block `TONNEN` – dort lassen sie sich anpassen. Die Karte funktioniert im hellen und im dunklen Design.

## 3. Erinnerung am Vorabend

[![Importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fjohnkily%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fmuell%2Fmuell_erinnerung.yaml)

*Einstellungen → Automationen & Szenen → Blueprints* → **Müll – Erinnerung am Vorabend**.

| Feld | Was eintragen |
|---|---|
| Abfallkalender | `calendar.abfall` |
| Uhrzeit | Vorgabe 19:00 |
| Handys | wer erinnert werden soll |
| Nur Handys, die zu Hause sind | Vorgabe aus. An: nur wer zu Hause ist – ist gerade niemand da, bekommen alle Bescheid |
| Erinnern, bis jemand „Rausgestellt“ tippt *(aufklappen)* | siehe unten |
| Tonnen *(aufklappen)* | Stichwörter je Tonne, falls dein Kalender die Tonnen anders nennt |

Stehen mehrere Tonnen an, kommen alle in eine Nachricht. Einträge, die zu keiner Tonne passen (z. B. „Sperrmüll“), erscheinen mit ihrem eigenen Namen.

### Erinnern, bis die Tonne draußen ist

Eine Nachricht am Abend ist schnell weggewischt. Mit **„Wiederholen, bis bestätigt“** bekommt sie einen Knopf **„Rausgestellt ✅“** und kommt im eingestellten Abstand wieder (Vorgabe stündlich), bis jemand tippt – längstens bis zur **letzten Erinnerung** (Vorgabe 21 Uhr). Wer tippt, beendet die Erinnerungen für alle; die Nachricht verschwindet auf allen Handys.

| Feld | Was eintragen |
|---|---|
| Wiederholen, bis bestätigt | an |
| Abstand / Letzte Erinnerung um | Vorgabe 60 Minuten / 21:00 |
| Datums-Helfer fürs Dashboard *(optional)* | einen Helfer *Datum und/oder Uhrzeit* (nur Datum) namens **Müll rausgestellt** anlegen und hier auswählen – die Profi-Karte zeigt die Tonne dann mit **„✓ Draußen“** statt zu wackeln |
| Nicht erinnern, solange eingeschaltet *(optional)* | z. B. euer Urlaubsmodus-Schalter |

![Profi-Karte nach „Rausgestellt“: die Tonne von morgen mit „✓ Draußen“](bilder/muell_draussen.png)

**Auch auf dem Dashboard bestätigen:** Mit dem Datums-Helfer lässt sich die Profi-Karte antippen, sobald eine Tonne heute oder morgen dran ist. Nach der Rückfrage „Papier rausgestellt?“ zeigt sie „✓ Draußen“, die Erinnerung hört auf und die Nachricht verschwindet von den Handys. Das klappt auch, wenn gar keine Wiederholung läuft. Solange die Tonne noch nicht bestätigt ist, steht in der Zeile darunter „antippen, wenn sie draußen ist“. Ist keine Tonne fällig, passiert beim Antippen nichts.

![Profi-Karte antippen: Rückfrage, danach „✓ Draußen“](bilder/muell_antippen.png)

Ideen von Stefan auf Facebook und NiFu90 auf GitHub – danke!

## Tonnen und Stichwörter

| Tonne | Farbe | erkannt an (Groß-/Kleinschreibung egal) |
|---|---|---|
| Papier | blau | Papier, Blau, PPK |
| Gelber Sack / Wertstoff | gelb | Gelb, Wertstoff, Verpackung, Leichtverpackung |
| Bio | grün | Bio, Grün, Braun, Kompost |
| Restmüll | grau | Rest, Grau, Schwarz |

Heißen die Termine in deinem Kalender anders, die Stichwörter im Blueprint (Abschnitt *Tonnen*) ergänzen.

**Ausschließen mit `!`:** Ein Stichwort mit Ausrufezeichen davor sortiert Termine aus. Kennt dein Entsorger „Restmüll“ und „Restmüll Container“, erkennt `Restmüll, !Container` nur die Tonne. Gilt für *Müll – Plan*, *Müll – Erinnerung* und die AWTRIX-Müll-Ampel. Wunsch aus [Issue #1](https://github.com/johnkily/ha-blueprints/issues/1).

Fragen und Erfahrungen gern im [Home-Assistant-Forum](https://community.home-assistant.io/t/waste-collection-dashboard-from-any-calendar-ics-next-pickup-per-bin-two-week-strip-no-hacs-needed/1030765) (Englisch).

## Klappt nicht?

| Problem | Lösung |
|---|---|
| „Noch keine Abholtermine“ | Läuft der Blueprint *Müll – Plan*? Einmal in der Automation oben rechts auf **Ausführen** tippen. Heißt der Helfer anders als `input_text.mull_plan`, in Zeile 14 der Karte anpassen. |
| Streifen zeigt nur wenige Termine, oder trotz Blueprint und Kalender „Noch keine Abholtermine“ | Beim Helfer *Müll-Plan* → Zahnrad → *Erweiterte Einstellungen* die maximale Länge auf **255** stellen. Mit den voreingestellten 100 Zeichen passen nur ein paar Termine hinein. Fassungen des Blueprints vor dem 28.11.2026 haben dann gar nichts geschrieben – Home Assistant lehnt zu lange Texte still ab, nur mit einer Warnung im Protokoll. Den Blueprint neu importieren, dann kürzt er den Streifen passend. |
| Eine Tonne fehlt | Der Kalender nennt sie anders – Stichwort ergänzen (siehe oben). |
| „Rausgestellt“ wirkt nicht | Der Datums-Helfer muss genau `input_datetime.mull_rausgestellt` heißen (unter *Einstellungen → Geräte & Dienste → Helfer* antippen → Zahnrad → *Entitäts-ID*). Antippen lässt sich die Karte nur, wenn heute oder morgen eine Tonne dran ist. |
| Keine Erinnerung | *Automation → Traces*: Ist morgen ein Termin im Kalender? |

**Klappt es nicht?** [Hier melden](https://github.com/johnkily/ha-blueprints/issues/new?template=fehler.yml&baustein=M%C3%BCll) – mit Home-Assistant-Version und Trace kann ich am schnellsten helfen. <!-- melden -->

**Gefällt dir der Blueprint?** Ein ⭐ auf [GitHub](https://github.com/johnkily/ha-blueprints) hilft anderen, ihn zu finden – und Fragen oder Wünsche gern als [Issue](https://github.com/johnkily/ha-blueprints/issues) oder unter [Ideen](https://github.com/johnkily/ha-blueprints/discussions/categories/ideas).

**Hat's geklappt?** Dann freue ich mich über einen [Kaffee oder Tee auf Ko-fi 🍵](https://ko-fi.com/johnkily).
