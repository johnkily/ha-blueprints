# Vacation mode – turn on automatically

*[Deutsche Fassung](../urlaubsmodus.md)*

*📰 From our house: [Kily's World in English](https://kilysworld.com/in-english/) – what our smart home looks like day to day*

<!-- getestet -->*✅ Tested on our test instance (Home Assistant 2026.12.0) on 2026-12-09*<!-- /getestet -->

Many vacation modes only turn on once everybody has been away for 24 hours. So the house stays dark on the first evening. This blueprint checks every evening how far from home you are. If everybody is far enough away, vacation mode turns on right away. The 24 hour way stays as a fallback, for example when a phone doesn't report a location. When someone comes home, vacation mode turns off again.

The blueprint only switches a toggle helper. What should happen on vacation (lights on and off, blinds, robot vacuum) you hang on that helper. That way the simulation stays the way it fits your house.

> **English version** with English labels and notifications. The original German blueprint works the same – see the [German guide](../urlaubsmodus.md).

## What you need

| | |
|---|---|
| **Presence** | One phone per person with the Home Assistant app, location sharing on. Under *Settings → People* each person needs their device assigned. |
| **Toggle helper "Vacation mode"** | *Settings → Devices & services → Helpers → Create helper → Toggle* |
| **Toggle helper "Guests in the house"** *(recommended)* | created the same way, for house sitters or guests |
| **Phone** | for the notification: the Home Assistant app |

## 1. Import the blueprint

[![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fjohnkily%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fen%2Fsecurity%2Fvacation_mode.yaml)

## 2. Create the automation

*Settings → Automations & scenes → Blueprints* → **Vacation mode – turn on automatically**.

| Field | What to enter |
|---|---|
| Who has to be away | everybody who lives here |
| Vacation mode | your "Vacation mode" toggle helper |
| Far away from | default 150 km. Further than the way to work or to your parents, otherwise vacation mode turns on during a family visit. |
| Evening check at | default 21:00 |
| Notify | whose phone gets a message; empty = no message |
| Also turn on after *(expand)* | default 24 hours; 0 turns this way off |
| Don't turn on while this is on | the "Guests in the house" helper |
| Turn off when someone comes home | default on |

## 3. Hang your simulation on the helper

Give your presence simulation automations the condition *State: Vacation mode is on*. Our tip: use rooms and times that match your real evening, and let the times vary by a few minutes every day.

## What your phone gets

| Case | Notification |
|---|---|
| Everybody far away in the evening | 🏖️ **Vacation mode on**: Everybody is far away from home. |
| Nobody home for a long time | 🏖️ **Vacation mode on**: Nobody has been home for 24 hours. |
| Someone comes home | 🏡 **Vacation mode off**: Anna is back home. |

## Good to know

- **The distance comes from the app's GPS.** Home Assistant uses your system's unit, so kilometres for metric and miles for US customary.
- **If a person has no location,** they don't count as far away in the evening. The 24 hour way still works.
- **Home Assistant restart:** if an update happens during your vacation, the waiting time for the 24 hour way starts again after the restart. The evening check keeps working as usual.
- **Manual always works:** you can switch the helper on yourself, for example when you leave. The blueprint won't switch it on again, only off when you come home.

## Not working?

| Problem | Fix |
|---|---|
| Doesn't turn on in the evening | *Settings → People*: does every person have a location? In *Developer tools → Template*, `{{ distance('person.anna') }}` shows the distance. If it's empty, the app doesn't report a location. |
| Turns on during a family visit | Raise *Far away from*. |
| Doesn't turn on although everybody is away | Is the "Guests in the house" helper still on? |
| No notification | Phone selected under *Notify*? If in doubt, check *Automation → Traces* to see whether it ran. |

**Still stuck?** [Report it here](https://github.com/johnkily/ha-blueprints/issues/new?template=fehler.yml&baustein=Vacation%20mode) – with your Home Assistant version and a trace I can help fastest. <!-- melden -->

**Want the next one?** On [GitHub](https://github.com/johnkily/ha-blueprints) click **Watch → Custom → Releases**, then you get a message for every new or improved blueprint. <!-- folgen -->

---

**Like it?** A ⭐ on [GitHub](https://github.com/johnkily/ha-blueprints) helps others find it – questions and wishes welcome as an [issue](https://github.com/johnkily/ha-blueprints/issues) or under [Ideas](https://github.com/johnkily/ha-blueprints/discussions/categories/ideas).

**Did it work?** Then I'd be happy about a [coffee or tea on Ko-fi 🍵](https://ko-fi.com/johnkily).
