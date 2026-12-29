# Presence simulation while on vacation

*[Deutsche Fassung](../anwesenheitssimulation.md)*

*📰 From our house: [Kily's World in English](https://kilysworld.com/in-english/) – what our smart home looks like day to day*

<!-- getestet -->*✅ Tested on our test instance (Home Assistant 2026.12.3) on 2026-12-22*<!-- /getestet -->

While your vacation mode is on, the house looks lived in at night. After sunset a first light turns on, a bit later a second one, and the blinds close. Late in the evening the lights turn off one after the other, in the morning the blinds open. Every step comes a few minutes later each day, so it doesn't look like a timer.

You switch vacation mode itself by hand or with the blueprint [Vacation mode – turn on automatically](urlaubsmodus.md). It turns on when you're all far away in the evening and off again when someone comes home.

> **English version** with English labels. The original German blueprint works the same – see the [German guide](../anwesenheitssimulation.md).

## What you need

| | |
|---|---|
| **Toggle helper "Vacation mode"** | *Settings → Devices & services → Helpers → Create helper → Toggle*. If you already have one, use it. |
| **One or two lights** | any light or plug in Home Assistant, e.g. Hue lights or a strip on a [WLED controller](https://www.amazon.de/-/en/dp/B0D8LKXTTK?tag=elcamdob-21)\* |
| **Blinds** *(optional)* | anything that shows up as a cover in Home Assistant (`cover.…`), e.g. with a [Shelly Plus 2PM](https://www.amazon.de/-/en/dp/B0B33R523C?tag=elcamdob-21)\* |

## 1. Import the blueprint

[![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fjohnkily%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fen%2Flights%2Fpresence_simulation.yaml)

## 2. Create the automation

*Settings → Automations & scenes → Blueprints* → **Presence simulation while on vacation**.

| Field | What to enter |
|---|---|
| Vacation mode | your toggle helper |
| First light | a room you really sit in at night, visible from the street |
| First light on | minutes after sunset, default 15 |
| Second light | joins later, for example upstairs |
| Second light and blinds after | default 45 minutes after the first light |
| Blinds | close with the second light, open in the morning |
| Lights off at | default 22:45, the second light follows after *Second light off after* (default 20 minutes) |
| Open blinds at | default 07:30 |
| Randomness | default 15 minutes: every step comes up to this much later, different every day |
| Open blinds when vacation mode ends | default on |

**Our tip:** use rooms and times that match your real evening. If you normally go to bed at 10 pm, don't leave the light on until midnight.

## Good to know

- **Late start:** if vacation mode only turns on in the evening, for example at 9 pm through the vacation mode blueprint, the simulation catches up on the evening right away. If the start is after *Lights off at*, it stays dark for that evening.
- **Vacation over:** blinds that are still closed open. The lights stay as they are, so nobody coming home at night suddenly stands in the dark.
- **If vacation mode ends during the simulation,** it stops. No further light turns on.
- **In the morning** lights that stayed on overnight turn off as well.
- **Lights off after midnight?** Works, for example 00:30. The time then applies to the night after the evening.

## Not working?

| Problem | Fix |
|---|---|
| Nothing happens in the evening | Is vacation mode on? *Automation → Traces* shows whether it ran at sunset. |
| Blinds don't close | Can you close them by hand in Home Assistant? The blueprint sends the normal "close" command. |
| Light turns on too early or too late | *First light on* is relative to sunset. In summer that's much later than in winter, on purpose. |

**Still stuck?** [Report it here](https://github.com/johnkily/ha-blueprints/issues/new?template=fehler.yml&baustein=Presence%20simulation%20while%20on%20vacation) – with your Home Assistant version and a trace I can help fastest. <!-- melden -->

**Want the next one?** On [GitHub](https://github.com/johnkily/ha-blueprints) click **Watch → Custom → Releases**, then you get a message for every new or improved blueprint. <!-- folgen -->

---

**Like it?** A ⭐ on [GitHub](https://github.com/johnkily/ha-blueprints) helps others find it – questions and wishes welcome as an [issue](https://github.com/johnkily/ha-blueprints/issues) or under [Ideas](https://github.com/johnkily/ha-blueprints/discussions/categories/ideas).

**Did it work?** Then I'd be happy about a [coffee or tea on Ko-fi 🍵](https://ko-fi.com/johnkily).

*Links marked with \* are affiliate links. If you buy through them I get a small commission, the price stays the same for you. As an Amazon Associate I earn from qualifying purchases. The links go to amazon.de or your local Amazon store.*
