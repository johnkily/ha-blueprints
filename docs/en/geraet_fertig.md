# Washing machine, dryer & co. – done notification

*[Deutsche Fassung](../geraet_fertig.md)*

*📰 From our house: [Kily's World in English](https://kilysworld.com/in-english/) – what our smart home looks like day to day*

<!-- getestet -->*✅ Tested on our test instance (Home Assistant 2026.12.3) on 2026-12-22*<!-- /getestet -->

A plug with power metering detects when the appliance is running and when it's done. Then your phone gets a notification – with the run time and, if you like, the energy used. Works with any washing machine, dryer or dishwasher, however old.

> **Note:** the input labels inside the blueprint are German. This guide gives the German label as it appears in Home Assistant, followed by its meaning. The notification is German for now: *“✅ Waschmaschine ist fertig – Nach 1:12 h, 0,85 kWh.”* – the appliance name in it is whatever you enter (e.g. “Washing machine”).

## What you need

| | |
|---|---|
| **Plug with power metering** | e.g. the [NOUS A7Z (Zigbee, 16 A)](https://www.amazon.de/-/en/dp/B0FL7MQ3MJ?tag=elcamdob-21)\* – behind our washing machine sits its predecessor, the A1Z. Important: **16 A**, washing machines and dryers draw more than 2 kW while heating. Any other plug that provides a power sensor in watts in Home Assistant works just as well, as long as it is rated for 16 A. The Shelly Plug S, for example, is only rated for 12 A and should not go behind a washing machine. |
| **Phone** | The Home Assistant app, logged in to your Home Assistant |

## 1. Add the plug

Put it between the wall socket and the appliance and add it to Home Assistant (Zigbee: *Add device*). You then get a **power** sensor (in W) and usually an **energy** counter (in kWh).

## 2. Import the blueprint

[![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fjohnkily%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fgeraete%2Fgeraet_fertig.yaml)

## 3. Create the automation

*Settings → Automations & scenes → Blueprints* → **Waschmaschine, Trockner & Co. – fertig melden**. One automation per appliance.

| Field (German label) | What to enter |
|---|---|
| Leistung der Steckdose – *power of the plug* | the power sensor in W |
| Name des Geräts – *name of the appliance* | appears in the notification: “✅ Dryer ist fertig” |
| Handys – *phones* | who should be notified |
| Nur Handys, die zu Hause sind – *only phones at home* | default on – the notification is no use when you're out |
| Erkennung – *detection* (expand) | see the table below |
| Extras (optional) (expand) | *Energiezähler der Steckdose* (energy counter → kWh in the notification), *Erinnerung nach* (reminder), *Ausgeschaltet/Tür offen unter* (switched off/door open below), *Zusätzliche Aktionen* (additional actions) |

## Recommended values per appliance

Fields under **Erkennung**: *Läuft ab* (running from) · *… für mindestens* (for at least) · *Fertig unter* (done below) · *… für mindestens* · *Längste Laufzeit* (longest run time).

| Appliance | Läuft ab | … for | Fertig unter | … for | Reminder (*Erinnerung nach*) |
|---|---|---|---|---|---|
| **Washing machine** | 20 W | 2 min | 5 W | 5 min | 30 min (if it isn't switched off afterwards) |
| **Dryer (heat pump)** | 200 W | 2 min | 20 W | 3 min | 30 min, *Ausgeschaltet/Tür offen unter* 1 W |
| **Dishwasher** | 20 W | 2 min | 5 W | 30 min | – |

**Why so different?**

- **Heat pump dryers** keep running for about 20 minutes at around 100 W after drying to cool down – that's still part of the programme. Then the anti-crease phase starts: every few minutes the drum turns briefly, in between the appliance draws a few watts. That's exactly how the **reminder** knows the door is still closed. If the door is opened or the appliance switched off, the power drops to 0 W – then no reminder comes.
- **Dishwashers** dry without heating at the end, ours for about 25 minutes below 5 W, and only then comes the end signal. With 15 minutes the message would arrive in the middle of drying. That's why 30 minutes: the message comes a little after the end, which doesn't matter for dishes.

**Finding your own values:** wait for one run, then open the power sensor and look at the history. *Läuft ab* is clearly above standby, *Fertig unter* just above it; the longest break in the programme determines the second duration.

## Not working?

| Problem | Solution |
|---|---|
| Reports “done” in the middle of the programme | Increase *Fertig unter … für mindestens* – the programme has a longer break. |
| Never reports | *Automation → Traces*: does it start? If not, *Läuft ab* is too high. If it starts but never finishes: *Fertig unter* is below the appliance's standby. |
| No notification although at home | The Home Assistant app needs location access, otherwise Home Assistant doesn't know who is at home – or switch off *Nur Handys, die zu Hause sind*. |
| No notification after a Home Assistant restart | If the appliance is running during the restart, the automation loses that run. Next time it works again. |

**Still stuck?** [Report it here](https://github.com/johnkily/ha-blueprints/issues/new?template=fehler.yml&baustein=Washing%20machine%2C%20dryer%20%26%20co.) – with your Home Assistant version and a trace I can help fastest. <!-- melden -->

**Want the next one?** On [GitHub](https://github.com/johnkily/ha-blueprints) click **Watch → Custom → Releases**, then you get a message for every new or improved blueprint. <!-- folgen -->


**Like it?** A ⭐ on [GitHub](https://github.com/johnkily/ha-blueprints) helps others find it – questions and wishes are welcome as an [issue](https://github.com/johnkily/ha-blueprints/issues) or under [Ideas](https://github.com/johnkily/ha-blueprints/discussions/categories/ideas).

---

*Links marked with \* are affiliate links. If you buy through them, I get a small commission; the price stays the same for you. As an Amazon Associate I earn from qualifying purchases. The links go to amazon.de or your local Amazon store.*

**Did it work?** Then I'd be happy about a [coffee or tea on Ko-fi 🍵](https://ko-fi.com/johnkily).
