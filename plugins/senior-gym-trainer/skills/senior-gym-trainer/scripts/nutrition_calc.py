#!/usr/bin/env python3
"""
nutrition_calc.py — Evidence-based energy & macronutrient calculator for the
senior-gym-trainer skill.

Computes BMR (Mifflin-St Jeor), TDEE (activity factor), a goal-adjusted calorie
target, and a macronutrient split (protein / fat / carbohydrate), plus per-meal
protein guidance. This is deterministic math the coach should NOT do by hand —
run it and report the numbers.

References for the constants (see references/nutrition.md):
  - BMR:        Mifflin-St Jeor (1990)
  - Protein:    Morton et al. 2018 (1.6 g/kg breakpoint, CI to 2.2); ISSN 2017
                (1.4-2.0 g/kg; up to 2.3-3.1 g/kg FFM in a deficit for lean lifters)
  - Surplus:    ~10-20% over maintenance / ~200-500 kcal for muscle gain
  - Deficit:    ~500 kcal/day (~0.5-1%/week)
  - Fat:        20-35% of calories, floor ~0.5 g/kg
  - Carbs:      fill the remaining calories

Everything here is a STARTING ESTIMATE (Mifflin-St Jeor is ~±10%). Tune against
real-world trend weight over 2-3 weeks.

Usage examples:
  python nutrition_calc.py --sex male --age 30 --height 180 --weight 80 \
      --activity moderate --goal gain
  python nutrition_calc.py --sex female --age 42 --height 165 --weight 70 \
      --activity light --goal cut --meals 4 --json
  python nutrition_calc.py --sex male --age 25 --height-in 70 --weight-lb 200 \
      --activity active --goal maintain
"""

import argparse
import json

ACTIVITY_FACTORS = {
    "sedentary": 1.2,    # little/no exercise, desk job
    "light": 1.375,      # light exercise 1-3 days/week
    "moderate": 1.55,    # moderate exercise 3-5 days/week
    "active": 1.725,     # hard exercise 6-7 days/week
    "very_active": 1.9,  # hard daily exercise + physical job / 2x/day
}

# Default goal settings. Calorie delta is applied to TDEE.
#   protein_g_per_kg: default protein target (overridable with --protein-g-per-kg)
GOALS = {
    "maintain": {"kcal_delta": 0,    "protein_g_per_kg": 1.8,
                 "note": "Eat at maintenance; weight should hold steady."},
    "gain":     {"kcal_delta": 300,  "protein_g_per_kg": 1.8,
                 "note": "Lean-gain surplus (~+250-350 kcal). Bigger surpluses mostly add fat."},
    "cut":      {"kcal_delta": -500, "protein_g_per_kg": 2.2,
                 "note": "Moderate deficit (~-500 kcal, ~0.5-1%/wk). High protein protects lean mass."},
}


def mifflin_st_jeor(sex, age, height_cm, weight_kg):
    """Resting metabolic rate (kcal/day)."""
    base = 10 * weight_kg + 6.25 * height_cm - 5 * age
    return base + 5 if sex == "male" else base - 161


def compute(sex, age, height_cm, weight_kg, activity, goal,
            meals=4, protein_g_per_kg=None, fat_pct=25, bodyfat_pct=None):
    bmr = mifflin_st_jeor(sex, age, height_cm, weight_kg)
    factor = ACTIVITY_FACTORS[activity]
    tdee = bmr * factor

    g = GOALS[goal]
    target_kcal = round(tdee + g["kcal_delta"])

    # Protein. If body-fat % is given, lean clients in a deficit benefit from
    # FFM-based dosing; otherwise dose on bodyweight.
    ppk = protein_g_per_kg if protein_g_per_kg is not None else g["protein_g_per_kg"]
    if bodyfat_pct is not None:
        ffm = weight_kg * (1 - bodyfat_pct / 100.0)
        # In a deficit, lean-mass retention scales with FFM (ISSN 2.3-3.1 g/kg FFM).
        protein_basis = ffm if goal == "cut" else weight_kg
        protein_basis_label = "fat-free mass" if goal == "cut" else "bodyweight"
    else:
        ffm = None
        protein_basis = weight_kg
        protein_basis_label = "bodyweight"

    protein_g = round(ppk * protein_basis)
    protein_kcal = protein_g * 4

    # Fat: % of total calories, with a 0.5 g/kg floor for hormones/vitamins.
    fat_g = round(target_kcal * (fat_pct / 100.0) / 9)
    fat_floor_g = round(0.5 * weight_kg)
    if fat_g < fat_floor_g:
        fat_g = fat_floor_g
    fat_kcal = fat_g * 9

    # Carbs fill the remainder.
    carb_kcal = round(target_kcal - protein_kcal - fat_kcal)
    carb_g = round(carb_kcal / 4)
    carb_warning = None
    if carb_g < 0:
        carb_g = 0
        carb_warning = ("Protein + fat already meet/exceed the calorie target. "
                        "Lower fat % or protein g/kg, or raise calories.")

    per_meal_protein = round(protein_g / meals) if meals else protein_g

    return {
        "inputs": {
            "sex": sex, "age": age, "height_cm": round(height_cm, 1),
            "weight_kg": round(weight_kg, 1), "activity": activity,
            "activity_factor": factor, "goal": goal, "meals": meals,
            "protein_g_per_kg": ppk, "protein_basis": protein_basis_label,
            "fat_pct_target": fat_pct,
            "bodyfat_pct": bodyfat_pct,
        },
        "bmr_kcal": round(bmr),
        "tdee_kcal": round(tdee),
        "target_kcal": round(target_kcal),
        "kcal_delta": g["kcal_delta"],
        "ffm_kg": round(ffm, 1) if ffm is not None else None,
        "macros": {
            "protein_g": protein_g,
            "fat_g": fat_g,
            "carb_g": carb_g,
            "protein_kcal": protein_kcal,
            "fat_kcal": fat_kcal,
            "carb_kcal": carb_kcal,
        },
        "per_meal": {
            "meals": meals,
            "protein_g_per_meal": per_meal_protein,
            "leucine_note": "Aim ~0.25 g/kg or 20-40 g protein per meal (700-3000 mg leucine).",
        },
        "goal_note": g["note"],
        "carb_warning": carb_warning,
        "disclaimer": ("Mifflin-St Jeor is a ~+/-10% estimate. Treat as a starting point; "
                       "recalc after a 2-3 week trend-weight stall or ~5 kg change."),
    }


def to_cm(args):
    if args.height is not None:
        return args.height
    if args.height_in is not None:
        return args.height_in * 2.54
    raise SystemExit("error: provide --height (cm) or --height-in (inches)")


def to_kg(args):
    if args.weight is not None:
        return args.weight
    if args.weight_lb is not None:
        return args.weight_lb * 0.45359237
    raise SystemExit("error: provide --weight (kg) or --weight-lb (pounds)")


def format_human(r):
    i = r["inputs"]
    lines = []
    lines.append("=" * 58)
    lines.append("  ENERGY & MACRO TARGETS")
    lines.append("=" * 58)
    lines.append(f"  Profile : {i['sex']}, {i['age']} y, {i['height_cm']} cm, "
                 f"{i['weight_kg']} kg")
    lines.append(f"  Activity: {i['activity']} (x{i['activity_factor']})    "
                 f"Goal: {i['goal']}")
    if r["ffm_kg"]:
        lines.append(f"  Fat-free mass: {r['ffm_kg']} kg "
                     f"(bodyfat {i['bodyfat_pct']}%)")
    lines.append("-" * 58)
    lines.append(f"  BMR (Mifflin-St Jeor) : {r['bmr_kcal']:>6} kcal/day")
    lines.append(f"  TDEE (maintenance)    : {r['tdee_kcal']:>6} kcal/day")
    sign = "+" if r["kcal_delta"] >= 0 else ""
    lines.append(f"  Goal adjustment       : {sign}{r['kcal_delta']:>5} kcal")
    lines.append(f"  >> TARGET INTAKE      : {r['target_kcal']:>6} kcal/day")
    lines.append("-" * 58)
    m = r["macros"]
    lines.append(f"  Protein : {m['protein_g']:>4} g  ({m['protein_kcal']:>4} kcal)  "
                 f"@ {i['protein_g_per_kg']} g/kg {i['protein_basis']}")
    lines.append(f"  Fat     : {m['fat_g']:>4} g  ({m['fat_kcal']:>4} kcal)  "
                 f"~{i['fat_pct_target']}% of kcal")
    lines.append(f"  Carbs   : {m['carb_g']:>4} g  ({m['carb_kcal']:>4} kcal)  (fills remainder)")
    lines.append("-" * 58)
    pm = r["per_meal"]
    lines.append(f"  Across {pm['meals']} meals: ~{pm['protein_g_per_meal']} g protein/meal")
    lines.append(f"  {pm['leucine_note']}")
    lines.append("-" * 58)
    lines.append(f"  {r['goal_note']}")
    if r["carb_warning"]:
        lines.append(f"  !! {r['carb_warning']}")
    lines.append(f"  Note: {r['disclaimer']}")
    lines.append("=" * 58)
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(
        description="Compute BMR, TDEE, calorie target, and macros (evidence-based defaults).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__)
    p.add_argument("--sex", required=True, choices=["male", "female"])
    p.add_argument("--age", required=True, type=int)
    p.add_argument("--height", type=float, help="height in cm")
    p.add_argument("--height-in", type=float, help="height in inches")
    p.add_argument("--weight", type=float, help="weight in kg")
    p.add_argument("--weight-lb", type=float, help="weight in pounds")
    p.add_argument("--activity", required=True, choices=list(ACTIVITY_FACTORS))
    p.add_argument("--goal", required=True, choices=list(GOALS),
                   help="maintain | gain (lean bulk) | cut (fat loss)")
    p.add_argument("--meals", type=int, default=4, help="meals per day (default 4)")
    p.add_argument("--protein-g-per-kg", type=float, default=None,
                   help="override protein target (g per kg); default set by goal")
    p.add_argument("--fat-pct", type=float, default=25,
                   help="fat as %% of total calories (default 25)")
    p.add_argument("--bodyfat", type=float, default=None,
                   help="body-fat %%; enables FFM-based protein in a cut")
    p.add_argument("--json", action="store_true", help="emit JSON instead of a table")
    args = p.parse_args()

    height_cm = to_cm(args)
    weight_kg = to_kg(args)

    result = compute(
        sex=args.sex, age=args.age, height_cm=height_cm, weight_kg=weight_kg,
        activity=args.activity, goal=args.goal, meals=args.meals,
        protein_g_per_kg=args.protein_g_per_kg, fat_pct=args.fat_pct,
        bodyfat_pct=args.bodyfat,
    )

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(format_human(result))


if __name__ == "__main__":
    main()
