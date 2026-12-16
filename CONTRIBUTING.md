# Contributing

Thanks for wanting to help! Bug reports, ideas and pull requests are all welcome.

## Found a bug or have an idea?

Open an [issue](https://github.com/johnkily/ha-blueprints/issues/new/choose). For a bug, your Home Assistant version and the trace of the automation help me the most (*Automation → ⋮ → Traces → ⋮ → Download trace*).

Bigger ideas are best discussed first under [Ideas](https://github.com/johnkily/ha-blueprints/discussions/categories/ideas), so nobody builds something that doesn't fit.

## Pull requests

**English or German, both is fine.** The German blueprints are the originals. Most English blueprints under `blueprints/automation/en/` are generated from them with `tools/englisch.py`. You don't need to deal with that: send your change for the English file, and I'll port it to the German one and update the translation rules. That's how [#6](https://github.com/johnkily/ha-blueprints/pull/6) went.

**New inputs get English keys**, e.g. `pause_always`. Existing keys stay as they are, even the German ones, because renaming them would break everyone's automations.

**Keep it backward compatible.** A new input needs a default that keeps the old behaviour, so existing automations don't change after an update.

**One topic per PR**, and please write down how you tested it (HA version, which devices).

Before you send it:

```
pip install pyyaml
python tools/pruefen.py
```

This checks all blueprints and runs on every PR as well. Before a release I test each change on a separate Home Assistant test instance.

## License

Everything here is under the [MIT license](LICENSE). By sending a pull request you agree that your change is published under it.
