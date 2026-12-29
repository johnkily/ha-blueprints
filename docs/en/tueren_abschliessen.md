# Lock the doors when nobody is home

*[Deutsche Fassung](../tueren_abschliessen.md)*

*📰 From our house: [Kily's World in English](https://kilysworld.com/in-english/) – what our smart home looks like day to day*

<!-- getestet -->*✅ Tested on our test instance (Home Assistant 2026.12.3) on 2026-12-22*<!-- /getestet -->

Once everybody has left, Home Assistant waits a while and then locks the smart locks that are still unlocked. If a door is actually standing open, it is **not** locked – the bolt would shoot into thin air and the door couldn't be pushed shut any more – instead your phone gets a warning. There is only a notification when something happened; if the doors were already locked, it stays quiet.

> **English version** with English labels and notifications (since November 2026). The original German blueprint stays available and works the same – see the [German guide](../tueren_abschliessen.md).

## What you need

| | |
|---|---|
| **Smart lock** | Any lock that shows up in Home Assistant as a lock (`lock.…`) – Nuki, Bosch, Yale, Danalock, a Zigbee or Z-Wave lock. We have two older Nuki locks on the front and back door; Nuki currently offers the [Smart Lock Pro (5th generation)](https://www.amazon.de/-/en/dp/B0DX2FPQFQ?tag=elcamdob-21)\* and the more compact [Smart Lock Ultra](https://www.amazon.de/-/en/dp/B0DN1SZCTL?tag=elcamdob-21)\* – both with Wi-Fi and Matter. |
| **Presence** | A phone with the Home Assistant app (location access on) per person – or another tracker. Under *Settings → People*, each person must have their device assigned. |
| **Door contact** *(recommended)* | A window/door contact on the door leaf, e.g. the [Aqara MCCGQ11LM (Zigbee)](https://www.amazon.de/-/en/dp/B07D37VDM3?tag=elcamdob-21)\* – that's the one on our back door. Many locks also have a built-in door sensor (Nuki “Door Sensor”), which works just as well. |
| **Phone** | For the notification: the Home Assistant app |

## 1. Import the blueprint

[![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fjohnkily%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fen%2Fsecurity%2Flock_doors_when_away.yaml)

## 2. Create an exception switch *(recommended)*

If guests, the pet sitter or the grandparents are in the house but have no phone in Home Assistant, it looks to Home Assistant as if nobody is there. So that they don't get locked in or out:

*Settings → Devices & services → Helpers → Create helper → Toggle*, name e.g. **Guests in the house**. Put the toggle on your dashboard and switch it on while someone is there.

## 3. Create the automation

*Settings → Automations & scenes → Blueprints* → **Lock doors when nobody is home**.

| Field | What to enter |
|---|---|
| Who has to be away | everyone who has a key |
| Door locks | the locks that should be locked |
| Lock after | default 30 minutes – catches the “I forgot something” |
| Notify | whose phone gets the notification; empty = no notification |
| Door contacts (expand *Door contacts and exception*) | **in the same order as the locks** – the first contact belongs to the first lock |
| Don't lock while this is on | the toggle from step 2 |

## What you get on your phone

| Case | Notification | Meaning |
|---|---|---|
| All good | 🔒 **Doors locked** – Nobody home. Locked: Front door, Back door. | Everything locked. |
| Door is open | ⚠️ **Door not locked** – … Standing open, not locked: Back door. | The door is open, so it wasn't bolted. |
| Lock doesn't respond | ⚠️ **Door not locked** – … Lock did not respond: Back door. | Lock didn't respond (after waiting 60 seconds, e.g. battery empty or bolt jammed). |

The door names come from your locks.

## Good to know

- **It locks once.** If somebody unlocks a door via the app afterwards (e.g. for the delivery driver), it stays unlocked until someone comes home and everybody leaves again.
- **Home Assistant restart:** if an update happens while everybody is away, the waiting time starts again after the restart – and the doors are still locked afterwards.
- **The door is only ever locked, never opened.** The blueprint only sends the “lock” command.

## Not working?

| Problem | Solution |
|---|---|
| Never locks | *Settings → People*: does everybody show “Away” or another place? Without location access in the app, a person stays “Home” forever. |
| Locks although someone is home | That person is missing under *Who has to be away* – or doesn't have their phone with them. That's what the exception switch is for. |
| Warns “open” although the door is closed | Contacts and locks are in a different order. Check the order: first contact = first lock. |
| No notification | Phone selected under *Notify*? If in doubt, check under *Automation → Traces* whether it ran. |

**Still stuck?** [Report it here](https://github.com/johnkily/ha-blueprints/issues/new?template=fehler.yml&baustein=Lock%20the%20doors%20when%20nobody%20is%20home) – with your Home Assistant version and a trace I can help fastest. <!-- melden -->

**Want the next one?** On [GitHub](https://github.com/johnkily/ha-blueprints) click **Watch → Custom → Releases**, then you get a message for every new or improved blueprint. <!-- folgen -->


**Like it?** A ⭐ on [GitHub](https://github.com/johnkily/ha-blueprints) helps others find it – questions and wishes are welcome as an [issue](https://github.com/johnkily/ha-blueprints/issues) or under [Ideas](https://github.com/johnkily/ha-blueprints/discussions/categories/ideas).

---

*Links marked with \* are affiliate links. If you buy through them, I get a small commission; the price stays the same for you. As an Amazon Associate I earn from qualifying purchases. The links go to amazon.de or your local Amazon store.*

**Did it work?** Then I'd be happy about a [coffee or tea on Ko-fi 🍵](https://ko-fi.com/johnkily).
