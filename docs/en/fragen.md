# Common questions

🇩🇪 [Deutsche Fassung](../fragen.md)

I've been asked these a few times. Every blueprint and card also has its own [guide](../README.md#english).

## Cards

**“Custom element doesn't exist”**
After downloading the card in the Marketplace (formerly HACS), fully reload the app or browser once. Installed by hand: check that the resource is there (*Settings → Dashboards → ⋮ → Resources*).

**I still see the old version after an update**
Reload the app or browser. Installed by hand: increase the number after `?v=` in the resource.

**Can I rename the columns of the ticket board?**
Yes, with `columns:` or, since 1.8.0, in the form when you edit the card. The [guide](ticket_board.md) shows how.

**Can I group tickets, for example by “roof” or “electrics”?**
Yes, since 1.6.0 with `affects: true`. You can then add free text to a ticket. Tap it and you only see what belongs to it. The search finds it too. Since 1.9.0, `groups: true` shows the groups as buttons at the top of the card, and you pick them in the ticket.

**Can the board start with my own tickets?**
Yes, with `default_filter: mine`. Your Home Assistant user has to be linked to your person for that (*Settings → People*).

## Blueprints

**How do I get a new version?**
*Settings → Automations & scenes → Blueprints*, open the three-dot menu and choose **“Re-import blueprint”**. Your settings stay as they are.

**My waste calendar has events I don't need**
Put an exclamation mark in front of the keyword. `Residual, !Container` picks up the bin and leaves out the container. More in the [waste bin guide](muell.md).

**Doorbell on the TV: the film doesn't pause**
Pick the **Android TV Remote** entry as your TV. It never reports “playing” though. Either choose a second entry that does, or turn on the option to pause even if no playback is detected. More in the [guide](klingel_tv.md).

## Bugs and ideas

I look at bugs as soon as I can. I collect ideas and go through them once a week. Not every one gets built, but I read them all. English or German is fine, ideally in the card's own repo: [ticket board](https://github.com/johnkily/ticket-board-card/issues/new/choose), [bin tiles](https://github.com/johnkily/bin-tiles-card/issues/new/choose), [Haus-Wrapped](https://github.com/johnkily/haus-wrapped-card/issues/new/choose), [cooking mode](https://github.com/johnkily/cooking-mode-card/issues/new/choose). Anything about the blueprints goes [here](https://github.com/johnkily/ha-blueprints/issues/new/choose).

**Still stuck?** [Report it here](https://github.com/johnkily/ha-blueprints/issues/new?template=fehler.yml&baustein=Common%20questions) – with your Home Assistant version and a trace I can help fastest. <!-- melden -->

**Want the next one?** On [GitHub](https://github.com/johnkily/ha-blueprints) click **Watch → Custom → Releases**, then you get a message for every new or improved blueprint. <!-- folgen -->
