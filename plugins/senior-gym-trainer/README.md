# Senior Gym Trainer — Claude Code Plugin

An evidence-based personal trainer and strength coach for Claude Code. It designs customized,
scientifically-grounded **workout programs** and **nutrition/meal plans**, reviews existing routines,
troubleshoots plateaus, and advises on supplements and recovery — while screening for safety
(PAR-Q+) and staying strictly within a trainer's scope of practice (it refers out for medical and
clinical-nutrition needs).

The programming and nutrition guidance is grounded in current (2023–2026) position stands and
meta-analyses (ISSN, ACSM, WHO, Currier 2023, Morton 2018, Refalo/Robinson 2023–2024, Pelland 2026,
Schumann/Lundberg 2022). Full citations live in the skill's `references/evidence-base.md`.

## What's inside

| Component | Name | What it does |
|---|---|---|
| **Skill** | `senior-gym-trainer` | The coach. Adaptive intake → safety screen → designs training and/or nutrition plans (modular) → renders in chat **and** saves a plan file → adjusts from real data. Bundles an exercise library, nutrition calculator, and plan templates. |
| **Agent** | `program-reviewer` | Audits an *existing* routine against the evidence base (frequency, volume, RIR, progression, balance, recovery) and returns prioritized fixes. |

```
.
├── .claude-plugin/
│   ├── plugin.json          # plugin manifest
│   └── marketplace.json     # marketplace entry (installable)
├── agents/
│   └── program-reviewer.md  # routine-audit subagent
├── skills/
│   └── senior-gym-trainer/  # the skill
│       ├── SKILL.md
│       ├── references/       # screening-safety, training, nutrition, supplements, exercises, assessment, evidence-base
│       ├── scripts/          # nutrition_calc.py (Mifflin-St Jeor → TDEE → macros)
│       ├── assets/           # workout & nutrition plan templates
│       └── evals/            # test cases
└── README.md
```

## Install

**From the marketplace:**

```
/plugin marketplace add AryanHamedani/claude-plugins
/plugin install senior-gym-trainer@AryanHamedani
```

**Local development (no install):**

```
claude --plugin-dir /path/to/claude-plugins/plugins/senior-gym-trainer
```

Once enabled, the `senior-gym-trainer` skill auto-activates on relevant requests, and the
`program-reviewer` agent is available for routine audits.

## What it triggers on

Building a program or split (hypertrophy / strength / fat loss / general health, beginner→advanced);
"how much protein / how many calories should I eat"; meal plans and macros; supplement questions
("is creatine worth it"); reviewing a routine; plateaus, deloads, progression; or "act as my coach."
It also handles casual phrasing ("I want bigger arms", "help me get stronger", "I'm a beginner at
the gym"). It deliberately does **not** handle medical diagnosis, injury treatment, or clinical
nutrition — those are referred out.

## Safety & scope

This plugin provides general fitness coaching and healthy-eating guidance. It is not medical advice.
It screens for red-flag symptoms (e.g. chest pain, unexplained breathlessness, dizziness) and
recommends medical clearance where appropriate, and it refers medical-nutrition-therapy requests
(e.g. diabetes/insulin meal plans) to a physician or registered dietitian.

## Development

The skill was built and tested with the `skill-creator` workflow. Eval cases live in
`skills/senior-gym-trainer/evals/evals.json`; iteration results are under
`senior-gym-trainer-workspace/`. Across two eval iterations the skill scored 100% on its assertions
vs. an 83–90% no-skill baseline, with its measurable edge in scope-of-practice discipline, modular
delivery, and saved artifacts.

## License

MIT
