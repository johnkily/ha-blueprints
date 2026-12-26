# Waste bins: tile card, reminder and AWTRIX indicator

*[Deutsche Fassung](../muell.md)*

*📰 From our house: [Kily's World in English](https://kilysworld.com/in-english/) – what our smart home looks like day to day*

<!-- getestet -->*✅ Tested on our test instance (Home Assistant 2026.12.3) on 2026-12-22*<!-- /getestet -->

Everything from one waste collection calendar, no `configuration.yaml`. The tile card is available ready-made from the Marketplace (formerly HACS), but it also works without any add-ons:

- **Tile card** for your dashboard: four bins with “in 6 days”, below them two weeks as a mini calendar with coloured dots, and “Next up”.
- **Reminder the evening before** (blueprint): “🟦 Paper, 🟨 Recycling – please put out tonight.”
- **Waste bin indicator** on the AWTRIX pixel clock (blueprint): see the [AWTRIX guide](awtrix.md#waste-bin-indicator).

![Waste bin tile card (German labels)](../bilder/muell_kacheln.png)

> **English versions** of the blueprints (English labels, keywords and notifications) are linked below. The original German blueprints stay available – see the [German guide](../muell.md).

## 1. Add your waste calendar

Most cities or waste companies offer the collection calendar as an **ICS file** or **calendar subscription** (search for “waste collection ICS” + your city).

1. Copy the link to the ICS file (it usually ends in `.ics`). **Don't click it** – the browser would just download the file. On a computer, right-click the link → “Copy link address”; on a phone, long-press the link → “Copy link”.
2. In Home Assistant: *Settings → Devices & services → Add integration* → **Remote Calendar**.
3. Enter the name “Waste” and paste the link. The calendar is then called `calendar.waste`.

Alternatively, the [Waste Collection Schedule](https://github.com/mampfes/hacs_waste_collection_schedule) integration from the Marketplace (formerly HACS) provides a calendar directly for a great many cities.

**New year, new link?** Some collectors publish a new calendar link every year. The card then shows no pickups from January. Get the new link, delete the Remote Calendar integration and add it again with the same name – the calendar is `calendar.waste` again, and the card and blueprints keep working. Waste Collection Schedule fetches the new year by itself.

## 2. Bins and keywords

The blueprints recognise a bin by **words in the event title**. The defaults of the English versions:

| Bin | Colour | default keywords (case doesn't matter) |
|---|---|---|
| Paper | blue | Paper, Cardboard |
| Recycling | yellow | Recycling, Plastic, Packaging, Cans |
| Organic | green | Garden, Food, Organic, Compost |
| General waste | grey | General, Rubbish, Residual, Refuse, Landfill |

**Adjust them to the words your calendar uses.** You'll find them in each blueprint under **Bins** (expand): *General waste – keywords*, *Paper – keywords*, *Recycling – keywords*, *Organic – keywords*. Several words separated by commas; one matching word is enough. Events that match no bin (e.g. bulky waste) are ignored by the card.

**Exclude with `!`:** a keyword with an exclamation mark in front filters events out. If your collector lists both “General waste” and “General waste container”, `General, !Container` matches only the bin. Works in the plan, reminder and AWTRIX waste blueprints. Requested in [issue #1](https://github.com/johnkily/ha-blueprints/issues/1).

## 3. Tile card

### The easy way: the ready-made card

The [Bin Tiles card](https://github.com/johnkily/bin-tiles-card) reads your waste calendar itself. No helper, no blueprint, no code. Labels are in English or German, depending on your Home Assistant language.

![Ready-made bin tiles card (German labels): paper is already out, recycling is due tomorrow, organic and general waste in 5 days](../bilder/muell_fertige_karte.png)

[![Open in the Marketplace](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=johnkily&repository=bin-tiles-card&category=plugin)

1. Click the button. The first time, confirm the notice about community items.
2. **Connect GitHub:** Home Assistant asks for this with cards that aren't in the official list yet. You need a free GitHub account and enter the code shown once. Then click the button again.
3. **Install**, then **Reload**.

The card has been submitted to the official list. Once it's accepted, step 2 goes away.

**Setup:** dashboard → **Edit** → **Add card** → **By card** → **Müll-Kacheln / Bin Tiles**, pick your waste calendar, save. Other bins, the helper for “✓ Out” and all options are in the [card's guide](https://github.com/johnkily/bin-tiles-card#setup).

### Without the Marketplace: the card with built-in tools

The card needs the dates **per bin**. A blueprint collects them in a text helper.

**a) Create the helper:** *Settings → Devices & services → Helpers → Create helper → **Text***. Name **Waste plan**, maximum length **255** – under *Advanced settings*, the default is only 100. (Home Assistant then calls it `input_text.waste_plan`.)

**b) Blueprint “Waste – plan for the tile card”:**

[![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fjohnkily%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fen%2Fwaste%2Fwaste_plan.yaml)

Open it under *Settings → Automations & scenes → Blueprints*, choose the **Waste calendar** and your *Waste plan* helper under **Text helper “Waste plan”**, adjust the keywords under **Bins**, save. It updates every three hours, after midnight and when Home Assistant starts.

**c) Add the card:** dashboard → **Edit** → **Add card** → at the very bottom **Manual** → paste everything → **Save**.

```yaml
# Waste bin tile card for Home Assistant – core Markdown card only, no HACS.
# Needs the text helper "Waste plan" (input_text.waste_plan), filled by the
# blueprint "Waste – plan for the tile card".
# Add it: edit dashboard → Add card → at the very bottom "Manual" →
# paste everything → Save. If your helper has a different name, change line 14.
# Guide: https://github.com/johnkily/ha-blueprints/blob/main/docs/en/muell.md
type: markdown
content: |
  {%- set bins = {
    'p': {'name': 'Paper', 'icon': 'mdi:package-variant', 'colour': '#42a5f5'},
    'b': {'name': 'Organic', 'icon': 'mdi:leaf', 'colour': '#66bb6a'},
    'g': {'name': 'Recycling', 'icon': 'mdi:recycle-variant', 'colour': '#ffb300'},
    'r': {'name': 'Residual', 'icon': 'mdi:trash-can-outline', 'colour': '#9e9e9e'}} -%}
  {%- set raw = states('input_text.waste_plan') -%}
  {%- set wd = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'] -%}
  {%- set mon = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'] -%}
  {%- set today = now().date() -%}
  {%- set parts = raw.split('|') if '|' in raw else ['', ''] -%}
  {%- set ns = namespace(l=[]) -%}
  {%- for x in parts[0].split() if x[0] in bins and x[1:] | as_datetime is not none -%}
    {%- set day = (x[1:] | as_datetime).date() -%}
    {%- set ns.l = ns.l + [{'k': x[0], 'day': day, 'days': (day - today).days}] -%}
  {%- endfor -%}
  {%- set items = ns.l | sort(attribute='days') -%}
  {%- if items | count == 0 -%}
  No pickups yet – is the blueprint “Waste – plan for the tile card” running?
  {%- else -%}
  <table width="100%"><tr>
  {%- for t in items %}{% set c = bins[t.k] %}
  <td align="center" width="25%"><font color="{{ c.colour }}"><ha-icon icon="{{ c.icon }}"></ha-icon></font><br><b>{{ c.name | upper }}</b><br><font color="{{ c.colour }}"><b>{% if t.days <= 0 %}Today{% elif t.days == 1 %}Tomorrow{% else %}{{ t.days }} days{% endif %}</b></font><br><small>{{ wd[t.day.weekday()] }} {{ t.day.day }} {{ mon[t.day.month - 1] }}</small></td>
  {%- endfor %}
  </tr></table>

  <table width="100%">
  {%- for week in [0, 7] %}<tr>
  {%- for i in range(week, week + 7) %}{% set d = today + timedelta(days=i) %}
  <td align="center" width="14%"><small>{{ wd[d.weekday()] }}<br>{% if i == 0 %}<b>{{ d.day }}</b>{% else %}{{ d.day }}{% endif %}</small><br>{% for s in parts[1].split() if s[:10] == d.isoformat() and s[10:] in bins %}<font color="{{ bins[s[10:]].colour }}">●</font>{% else %}&nbsp;{% endfor %}</td>
  {%- endfor %}</tr>
  {%- endfor %}
  </table>

  {% set n = items[0] %}{% set nx = namespace(icons='', names=[]) %}{% for t in items if t.days == n.days %}{% set nx.icons = nx.icons ~ '<ha-icon icon="' ~ bins[t.k].icon ~ '"></ha-icon>' %}{% set nx.names = nx.names + [bins[t.k].name] %}{% endfor -%}
  {{ nx.icons }} Next up: **{{ nx.names | join(' + ') }}** · {{ wd[n.day.weekday()] }} {{ n.day.day }} {{ mon[n.day.month - 1] }} · {% if n.days <= 0 %}today{% elif n.days == 1 %}tomorrow{% else %}in {{ n.days }} days{% endif %}
  {%- if n.days == 1 and now().hour >= 15 %}

  <ha-alert alert-type="warning">Put it out tonight!</ha-alert>
  {%- endif %}
  {%- endif %}
```

The bins are sorted by their next pickup. In the afternoon before a pickup, “Put it out tonight!” appears. If two bins are collected on the same day, “Next up” names both and the strip shows both dots (in the button-card version the day box is split). Names, icons and colours are at the top of the code (`bins`).

![Button-card version: recycling and paper on the same day – both tiles light up, the day box is split](../bilder/muell_zwei_tonnen.png)

![Advanced variant with button-card: tomorrow's bin wobbles](../bilder/muell_karte.gif)

**More cards:** a simpler card without a helper (reads only the next event from the calendar) and our advanced variant with coloured tiles (needs *button-card* from the Marketplace, formerly HACS, uses the same helper) are in the [German guide](../muell.md#ohne-helfer-die-schlichte-variante) – their labels are German, but the code works the same way; for the advanced card, change `input_text.mull_plan` to `input_text.waste_plan`.

## 4. Reminder the evening before

[![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fjohnkily%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fen%2Fwaste%2Fwaste_reminder.yaml)

*Settings → Automations & scenes → Blueprints* → **Waste – reminder the evening before**.

| Field | What to enter |
|---|---|
| Waste calendar | `calendar.waste` |
| Time of the reminder | default 19:00 |
| Phones | who should be reminded |
| Only phones that are at home | default off. On: only people at home – if nobody is home, everybody gets it |
| Remind until someone taps “Put out” (expand) | see below |
| Bins (expand) | the keywords per bin (see step 2) |

If several bins are due, they all come in one notification. Events that match no bin (e.g. bulky waste) appear with their own name.

The notification: title *“Waste collection tomorrow”*, text e.g. *“🟦 Paper, 🟨 Recycling – please put out tonight.”*

### Remind until the bin is out

A single notification in the evening is easily swiped away. With **“Repeat until confirmed”** it gets a **“Put out ✅”** button and comes back at the set interval (default hourly) until someone taps it – at the latest until the **last reminder** (default 21:00). Whoever taps ends the reminders for everybody; the notification disappears on all phones.

| Field | What to enter |
|---|---|
| Repeat until confirmed | on |
| Interval / Last reminder at | default 60 minutes / 21:00 |
| Date helper for the dashboard *(optional)* | a *Date and/or time* helper (date only). After tapping it holds the pickup date – the button-card variant in the [German guide](../muell.md#erinnern-bis-die-tonne-draußen-ist) then shows “✓ Draußen” instead of wobbling |
| Don't remind while this is on *(optional)* | e.g. your vacation mode toggle |

**Confirming on the dashboard:** whatever sets the date helper to the pickup date counts as confirmed, not only the button in the notification. The reminder stops and the notification disappears from all phones, even if no repetition is running. The button-card variant in the [German guide](../muell.md#erinnern-bis-die-tonne-draußen-ist) does this when you tap it: after “Papier rausgestellt?” (“Paper put out?”) it shows “✓ Draußen”.

Ideas by Stefan on Facebook and NiFu90 on GitHub – thanks!

Questions and feedback are welcome in the [Home Assistant forum](https://community.home-assistant.io/t/waste-collection-dashboard-from-any-calendar-ics-next-pickup-per-bin-two-week-strip-no-hacs-needed/1030765).

## Not working?

| Problem | Solution |
|---|---|
| “No pickups yet” | Is the *Waste – plan* blueprint running? Open the automation and tap **Run** (top right) once. If your helper isn't called `input_text.waste_plan`, change line 14 of the card. |
| The strip shows only a few pickups, or “No pickups yet” although blueprint and calendar are set up | Open the *Waste plan* helper → gear → *Advanced settings* and set the maximum length to **255**. The default 100 characters only fit a few pickups. Versions of the blueprint before 28 Nov 2026 then wrote nothing at all – Home Assistant silently rejects text that is too long, with just a warning in the log. Re-import the blueprint and it shortens the strip to fit. |
| A bin is missing | Your calendar calls it differently – add the keyword (see step 2). |
| No reminder | *Automation → Traces*: is there an event tomorrow in the calendar? |

**Still stuck?** [Report it here](https://github.com/johnkily/ha-blueprints/issues/new?template=fehler.yml&baustein=Waste%20bins) – with your Home Assistant version and a trace I can help fastest. <!-- melden -->

**Want the next one?** On [GitHub](https://github.com/johnkily/ha-blueprints) click **Watch → Custom → Releases**, then you get a message for every new or improved blueprint. <!-- folgen -->

**Like it?** A ⭐ on [GitHub](https://github.com/johnkily/ha-blueprints) helps others find it – questions and wishes are welcome as an [issue](https://github.com/johnkily/ha-blueprints/issues) or under [Ideas](https://github.com/johnkily/ha-blueprints/discussions/categories/ideas).

**Did it work?** Then I'd be happy about a [coffee or tea on Ko-fi 🍵](https://ko-fi.com/johnkily).
