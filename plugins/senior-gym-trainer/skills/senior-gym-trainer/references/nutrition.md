# Nutrition Reference

General healthy-eating guidance for training goals — **in scope** for a trainer. Medical nutrition
therapy and clinical-condition meal plans are not (see `screening-and-safety.md`). Every number is a
**starting estimate tuned to the person's real response**, not a precise requirement.

## Contents
1. [The process](#1-the-process)
2. [Calories (energy)](#2-calories-energy)
3. [Protein](#3-protein)
4. [Fat](#4-fat)
5. [Carbohydrate](#5-carbohydrate)
6. [Meal distribution & timing](#6-meal-distribution--timing)
7. [Reading the trend (adjustment rules)](#7-reading-the-trend-adjustment-rules)
8. [Diet breaks & refeeds](#8-diet-breaks--refeeds)
9. [Practical: building the meal plan](#9-practical-building-the-meal-plan)

---

## 1. The process

1. **Estimate maintenance calories (TDEE)** — run `scripts/nutrition_calc.py`. It computes BMR
   (Mifflin-St Jeor) × an activity factor, applies the goal adjustment, and returns calories +
   macros + per-meal protein. Don't hand-compute.
2. **Set protein first**, fat second, carbs fill the rest (the script does this).
3. **Translate macros into food** the client likes and will actually eat (§9).
4. **Track trend weight ~weekly** and adjust against reality (§7) — the estimate is just a start.

---

## 2. Calories (energy)

BMR via **Mifflin-St Jeor** (the most accurate common prediction equation; ~±10% for most people),
then an **activity factor** (1.2 sedentary → 1.9 very active). Note: the activity multipliers and the
±10% figure are widely-used conventions, *not* part of the original equation — treat TDEE as a
ballpark to refine, not a measured truth.

| Goal | Calorie target | Expected rate |
|---|---|---|
| **Maintain** | TDEE | weight steady |
| **Muscle gain** | +~10–20% (~+200–500 kcal); a lean surplus (~+250–350) is plenty | beginners 0.25–0.5%/wk, intermediate ~0.25%/wk, advanced slower |
| **Fat loss** | ~−500 kcal (deficit ~0.5–1%/wk) | leaner clients hold the slower end (~0.5%/wk) to protect muscle |

A bigger surplus does **not** build muscle faster — past a modest surplus the extra mostly goes to
fat. The surplus is *permissive*; training + protein drive the muscle. **Recalculate** after a ~5 kg
weight change or a 2–3 week stall.

---

## 3. Protein

The macronutrient with the strongest evidence. Working range **1.6–2.2 g/kg bodyweight/day** (the
1.6 g/kg "breakpoint" has a wide confidence interval up to ~2.2, so bias higher when in doubt).

- **Muscle gain / maintenance:** ~1.6–2.0 g/kg.
- **Fat loss (deficit):** higher protects lean mass — ~2.0–2.4 g/kg bodyweight. For **lean** clients,
  the evidence supports up to **2.3–3.1 g/kg of fat-free mass** (use the script's `--bodyfat` option
  to dose on FFM in a cut).
- Protein has the highest thermic effect and satiety — it's the lever that makes a cut tolerable.

---

## 4. Fat

**20–35% of total calories**, with a floor of **≥20% of energy** to support hormones and fat-soluble
vitamin absorption (≈0.5 g/kg is a useful secondary floor). Below ~20% for long stretches isn't
worth it. Within the range it's preference — some people feel and adhere better higher-fat, others
higher-carb.

---

## 5. Carbohydrate

Fill the remaining calories after protein and fat. Carbs fuel training — weight them **higher for
high-volume, strength, or endurance work**, lower if the person prefers and performs fine on less.
Glycogen stores (~300–500 g in muscle, ~80–100 g in liver) are performance-critical, so don't
crater carbs around hard training. There's no "essential" carbohydrate intake the way there is for
protein and fat, but training quality usually suffers when carbs go very low in an active person.

---

## 6. Meal distribution & timing

**Total daily intake dominates outcomes** — the "anabolic window" is wide (training elevates muscle
protein synthesis for ≥24 h), so daily totals and rough distribution matter far more than precise
peri-workout timing.

- Spread protein across **3–5 meals**, roughly every 3–4 h. A practical per-meal *minimum* is
  ~0.25 g/kg or **20–40 g** (≈700–3000 mg leucine) to maximally stimulate synthesis at that meal.
  (Larger single doses are still used efficiently over a longer window — the per-meal figure is a
  floor for "did this meal trigger growth," not a ceiling on useful protein.)
- Optional pre-sleep protein (e.g. 30–40 g casein / Greek yogurt / cottage cheese) is a fine way to
  hit the daily total.
- Eat carbs around training if it helps performance and you have the calories — useful, not magic.

---

## 7. Reading the trend (adjustment rules)

Weigh trend, not noise: same conditions (morning, post-bathroom), use a **weekly average**, expect
daily swings from water/food/sodium.

- **Off-target for >2–3 weeks** (gaining when cutting, not gaining when bulking, or moving too
  fast) → adjust calories by **~100–200 kcal/day** in the needed direction, then watch another 2 weeks.
- **Losing too fast on a cut** (>~1%/wk, strength dropping, hungry/flat) → add ~100–200 kcal,
  protect muscle and adherence.
- **Gaining too fast on a bulk** (>~0.5%/wk for non-beginners, waist climbing) → trim ~100–200 kcal;
  you're adding more fat than muscle.
- **Performance, sleep, and mood** are part of the readout — if a deficit is tanking training and
  recovery, it's too aggressive regardless of the scale.

Make the **smallest effective change** and give it time. Chasing the scale daily creates whiplash.

---

## 8. Diet breaks & refeeds

A **diet break** (eating at maintenance for 1–2 weeks during a longer fat-loss phase) mainly helps
**adherence** and partially blunts the metabolic/RMR drop and the hormonal/psychological grind of
dieting. It is **not** a fat-loss accelerator — in lean, resistance-trained people it doesn't beat
continuous dieting for body composition; its value is sustainability and recovery, strongest in
people with more fat to lose. A reasonable heuristic is a break every ~8–12 weeks of dieting, or
when adherence/energy is fraying — treat it as a tool, not a rule.

---

## 9. Practical: building the meal plan

Numbers only matter if the person eats them. Translate macros into real food and respect their life:

- **Anchor each meal on a protein source** (chicken, fish, lean beef, eggs, dairy, tofu/tempeh,
  legumes, protein powder), then add carbs (rice, potatoes, oats, fruit, bread) and fats (oil, nuts,
  avocado, dairy), plus vegetables/fruit for micronutrients and fiber.
- **Honor preferences, restrictions, allergies, budget, and cooking skill** — a vegetarian, halal,
  kosher, or dairy-free client gets sources that fit; a busy client gets simple, repeatable meals.
- Offer a **flexible template** (target per meal + example foods) rather than a rigid gram-by-gram
  menu, unless they want the exact menu. Repeatable "meal slots" beat a 30-item plan no one follows.
- **Hydration:** general guidance ~2–3 L/day from fluids, more with heat/sweat; thirst + pale-yellow
  urine is a decent everyday gauge.
- **Fiber & micronutrients:** plenty of vegetables, fruit, whole grains, legumes; ~14 g fiber per
  1000 kcal is a sensible target.
- Keep it **honest about scope**: this is general healthy-eating guidance. Anything that needs to
  *treat* a condition, or any sign of disordered eating, goes to a physician/registered dietitian.
