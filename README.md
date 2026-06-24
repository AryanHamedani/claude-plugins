# Claude Plugins — by Aryan Hamedani

A [Claude Code](https://docs.claude.com/en/docs/claude-code) plugin marketplace.

## Add the marketplace

```
/plugin marketplace add AryanHamedani/claude-plugins
```

Then install any plugin below with `/plugin install <name>@AryanHamedani`.

## Plugins

| Plugin | Description | Install |
|---|---|---|
| [**senior-gym-trainer**](plugins/senior-gym-trainer) | Evidence-based personal trainer & strength coach — customized workout programs and nutrition/meal plans, program reviews, plateau troubleshooting, supplement & recovery guidance, with PAR-Q+ safety screening and scope-of-practice referrals. Includes a `program-reviewer` subagent. | `/plugin install senior-gym-trainer@AryanHamedani` |

## Repository layout

```
claude-plugins/
├── .claude-plugin/
│   └── marketplace.json          # marketplace manifest (id: AryanHamedani)
└── plugins/
    └── senior-gym-trainer/        # one plugin per directory
        ├── .claude-plugin/plugin.json
        ├── skills/                # auto-activating skills
        ├── agents/                # subagents
        └── README.md
```

To add another plugin, drop it under `plugins/<name>/` (with its own
`.claude-plugin/plugin.json`) and add an entry to `.claude-plugin/marketplace.json`.

## License

MIT
