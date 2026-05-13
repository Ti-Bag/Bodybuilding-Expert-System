import collections
import collections.abc

# Fix compatibility for Python 3.10+
if not hasattr(collections, 'Mapping'):
    collections.Mapping        = collections.abc.Mapping
    collections.MutableMapping = collections.abc.MutableMapping
    collections.Sequence       = collections.abc.Sequence
    collections.Iterable       = collections.abc.Iterable

from experta import *
from facts import UserProfile, Goal


class BodybuildingExpert(KnowledgeEngine):
    """Expert System for Bodybuilding Program Recommendations.

    Fat-% thresholds differ by gender:
      Males  : low < 15%  | moderate 15-20% | high > 20%
      Females: low < 22%  | moderate 22-30% | high > 30%
    """

    # ── 1. Bootstrap ──────────────────────────────────────────────────────
    @Rule(NOT(Goal(action=W())))
    def start_engine(self):
        print("\n" + "="*50)
        print("   Bodybuilding Expert System")
        print("="*50)
        self.declare(Goal(action="recommend_program"))

    # ── 2. Collect all inputs then declare one complete UserProfile ────────
    @Rule(Goal(action="recommend_program"),
          NOT(UserProfile()))
    def ask_inputs(self):
        # Fat %
        try:
            fat = float(input("\nEnter your body fat percentage (e.g., 18.5): "))
            if not (3 <= fat <= 60):
                print("Value seems out of range (3-60). Please restart.")
                return
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
            return

        # Experience
        exp = input("Enter your experience level (beginner / advanced): ").strip().lower()
        if exp not in ("beginner", "advanced"):
            print("Please type 'beginner' or 'advanced'.")
            return

        # Gender
        gender = input("Enter your gender (male / female): ").strip().lower()
        if gender not in ("male", "female"):
            print("Please type 'male' or 'female'.")
            return

        self.declare(UserProfile(fat_percent=fat, experience=exp, gender=gender))

    # ── 3. Inference rules ────────────────────────────────────────────────
    # MALE rules

    @Rule(Goal(action="recommend_program"),
          UserProfile(fat_percent=P(lambda x: x < 15),
                      experience="beginner", gender="male"))
    def male_beginner_bulk(self):
        _show("LEAN BULK  (Male / Beginner / Fat < 15%)", [
            ("Diet",   "300-500 kcal surplus · 2g protein/kg bodyweight"),
            ("Split",  "Full Body 3x/week (Mon / Wed / Fri)"),
            ("Focus",  "Master compound lifts: Squat, Bench, Deadlift, OHP"),
            ("Cardio", "2x light cardio 20 min on rest days"),
            ("Sleep",  "8 hrs — critical for beginner muscle gain"),
        ])

    @Rule(Goal(action="recommend_program"),
          UserProfile(fat_percent=P(lambda x: x < 15),
                      experience="advanced", gender="male"))
    def male_advanced_bulk(self):
        _show("AGGRESSIVE BULK  (Male / Advanced / Fat < 15%)", [
            ("Diet",   "500-700 kcal surplus · 2.2g protein/kg"),
            ("Split",  "PPL 6x/week (Push-Pull-Legs x2)"),
            ("Focus",  "Progressive overload with periodization (linear -> block)"),
            ("Cardio", "1x LISS per week to preserve recovery"),
            ("Extras", "Track weekly PRs · Creatine 5g/day"),
        ])

    @Rule(Goal(action="recommend_program"),
          UserProfile(fat_percent=P(lambda x: 15 <= x <= 20),
                      experience="beginner", gender="male"))
    def male_beginner_recomp(self):
        _show("BODY RECOMPOSITION  (Male / Beginner / Fat 15-20%)", [
            ("Diet",   "Maintenance calories · 2g protein/kg · cycle carbs around workouts"),
            ("Split",  "Upper-Lower 4x/week"),
            ("Focus",  "Simultaneous fat loss + muscle gain (novice advantage)"),
            ("Cardio", "2-3x cardio 30 min (LISS or HIIT alternating)"),
            ("Note",   "Recomp is slower — track monthly, not weekly"),
        ])

    @Rule(Goal(action="recommend_program"),
          UserProfile(fat_percent=P(lambda x: 15 <= x <= 20),
                      experience="advanced", gender="male"))
    def male_advanced_recomp(self):
        _show("MINI-CUT THEN LEAN BULK  (Male / Advanced / Fat 15-20%)", [
            ("Diet",   "4-week mini-cut at -300 kcal → lean bulk at +300 kcal"),
            ("Split",  "PPL 5-6x/week · maintain intensity to preserve muscle"),
            ("Focus",  "Deload every 6th week · track measurements not just weight"),
            ("Cardio", "3x LISS during cut · reduce to 1x during bulk"),
            ("Note",   "Advanced lifters need deliberate phases — recomp yields diminish"),
        ])

    @Rule(Goal(action="recommend_program"),
          UserProfile(fat_percent=P(lambda x: x > 20),
                      experience="beginner", gender="male"))
    def male_beginner_cut(self):
        _show("CUTTING  (Male / Beginner / Fat > 20%)", [
            ("Diet",   "400-500 kcal deficit · 2.2g protein/kg to protect muscle"),
            ("Split",  "Full Body 3x/week — preserve muscle while losing fat"),
            ("Focus",  "Aim for 0.5-1% bodyweight loss per week"),
            ("Cardio", "3-4x (HIIT 20 min + LISS 30 min)"),
            ("Note",   "Beginners still gain muscle during a cut — track strength"),
        ])

    @Rule(Goal(action="recommend_program"),
          UserProfile(fat_percent=P(lambda x: x > 20),
                      experience="advanced", gender="male"))
    def male_advanced_cut(self):
        _show("AGGRESSIVE CUT  (Male / Advanced / Fat > 20%)", [
            ("Diet",   "500-600 kcal deficit · 2.5g protein/kg · refeed every 5-7 days"),
            ("Split",  "PPL or Upper-Lower — keep heavy compounds to retain mass"),
            ("Focus",  "Prioritize sleep & recovery; cortisol spikes kill muscle"),
            ("Cardio", "4-5x: HIIT 2x + LISS 3x per week"),
            ("Extras", "Track biweekly with calipers or DEXA"),
        ])

    # FEMALE rules

    @Rule(Goal(action="recommend_program"),
          UserProfile(fat_percent=P(lambda x: x < 22),
                      experience="beginner", gender="female"))
    def female_beginner_bulk(self):
        _show("LEAN BULK  (Female / Beginner / Fat < 22%)", [
            ("Diet",   "200-300 kcal surplus · 1.8g protein/kg"),
            ("Split",  "Full Body 3x/week — focus on glutes, shoulders, back"),
            ("Focus",  "Compound lifts: Hip Thrust, RDL, Goblet Squat, DB Press"),
            ("Cardio", "2x light cardio 20 min — don't overdo it on a bulk"),
            ("Note",   "Females build muscle slower — commit to 4-6 month bulk minimum"),
        ])

    @Rule(Goal(action="recommend_program"),
          UserProfile(fat_percent=P(lambda x: x < 22),
                      experience="advanced", gender="female"))
    def female_advanced_bulk(self):
        _show("STRUCTURED BULK  (Female / Advanced / Fat < 22%)", [
            ("Diet",   "300-400 kcal surplus · 1.8-2g protein/kg · prioritize carbs on lift days"),
            ("Split",  "PPL 5x/week or Glute-focused 4-day split"),
            ("Focus",  "Progressive overload on hip hinge + push patterns · track PRs monthly"),
            ("Cardio", "1-2x LISS 20-30 min only"),
            ("Extras", "Cycle nutrition with menstrual phase for peak performance"),
        ])

    @Rule(Goal(action="recommend_program"),
          UserProfile(fat_percent=P(lambda x: 22 <= x <= 30),
                      experience="beginner", gender="female"))
    def female_beginner_recomp(self):
        _show("BODY RECOMPOSITION  (Female / Beginner / Fat 22-30%)", [
            ("Diet",   "Maintenance calories · 1.8g protein/kg · avoid yo-yo dieting"),
            ("Split",  "Full Body 3x/week or Upper-Lower 4x/week"),
            ("Focus",  "Consistency over intensity — build the habit first"),
            ("Cardio", "2-3x cardio 30 min (walking counts!)"),
            ("Note",   "Recomp is ideal for beginner females — body responds well"),
        ])

    @Rule(Goal(action="recommend_program"),
          UserProfile(fat_percent=P(lambda x: 22 <= x <= 30),
                      experience="advanced", gender="female"))
    def female_advanced_recomp(self):
        _show("MINI-CUT THEN LEAN BULK  (Female / Advanced / Fat 22-30%)", [
            ("Diet",   "8-week cut at -250 kcal deficit → maintain → lean bulk"),
            ("Split",  "4-5 day PPL or body-part split, maintaining strength"),
            ("Focus",  "Do not drop calories too low — hormonal disruption risk"),
            ("Cardio", "3x LISS 30 min · avoid excessive HIIT during cut"),
            ("Note",   "Track every 2 weeks; advanced females need careful phase management"),
        ])

    @Rule(Goal(action="recommend_program"),
          UserProfile(fat_percent=P(lambda x: x > 30),
                      experience="beginner", gender="female"))
    def female_beginner_cut(self):
        _show("CUTTING  (Female / Beginner / Fat > 30%)", [
            ("Diet",   "300-400 kcal deficit · 1.8g protein/kg · no crash diets"),
            ("Split",  "Full Body 3x/week — protect lean mass"),
            ("Focus",  "Build movement patterns first; fat loss will follow"),
            ("Cardio", "3-4x low impact (brisk walk, cycling, swimming)"),
            ("Note",   "Aim for 0.5% bodyweight/week loss — sustainable and hormone-safe"),
        ])

    @Rule(Goal(action="recommend_program"),
          UserProfile(fat_percent=P(lambda x: x > 30),
                      experience="advanced", gender="female"))
    def female_advanced_cut(self):
        _show("AGGRESSIVE CUT  (Female / Advanced / Fat > 30%)", [
            ("Diet",   "400-500 kcal deficit · 2g protein/kg · refeed 1x/week"),
            ("Split",  "Upper-Lower or PPL 5x/week — keep intensity high"),
            ("Focus",  "Monitor energy, mood, and cycle regularity — do not over-restrict"),
            ("Cardio", "4x: HIIT 2x (20 min) + LISS 2x (30 min)"),
            ("Extras", "Track waist + hip measurements; scale weight fluctuates more in females"),
        ])


# ─── Display helpers ───────────────────────────────────────────────────────────

def _show(title: str, items: list):
    print("\n" + "-"*50)
    print(f"  RECOMMENDATION: {title}")
    print("-"*50)
    for key, val in items:
        print(f"  {key:<10} -> {val}")
    print()


# ─── Entry point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    engine = BodybuildingExpert()
    engine.reset()
    engine.run()
    print("="*50)
    print("  Session complete. Good luck with your training!")
    print("="*50 + "\n")