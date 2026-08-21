def analyze_football_match(team_a, team_b, score_a, score_b, stats_a, stats_b):
    """
    פונקציה לניתוח תוצאת משחק כדורגל.
    team_a, team_b: שמות הקבוצות (מחרוזות)
    score_a, score_b: מספר שערים של כל קבוצה (int)
    stats_a, stats_b: מילון עם נתונים סטטיסטיים -- דוג' {"possession": 55, "shots": 10, "shots_on_target": 7}
    """
    analysis = {}
    # ניתוח תוצאה
    if score_a > score_b:
        winner = team_a
        result = f"{team_a} ניצחה את {team_b} {score_a}:{score_b}"
    elif score_a < score_b:
        winner = team_b
        result = f"{team_b} ניצחה את {team_a} {score_b}:{score_a}"
    else:
        winner = None
        result = f"המשחק בין {team_a} ל-{team_b} הסתיים בתיקו {score_a}:{score_b}"
    analysis["result"] = result

    # ניתוח שליטה (החזקה בכדור)
    if stats_a["possession"] > stats_b["possession"]:
        possession_analysis = f"{team_a} שלטה יותר בכדור ({stats_a['possession']}%)"
    elif stats_a["possession"] < stats_b["possession"]:
        possession_analysis = f"{team_b} שלטה יותר בכדור ({stats_b['possession']}%)"
    else:
        possession_analysis = "החזקה שווה בכדור"
    analysis["possession"] = possession_analysis

    # ניתוח איומים למסגרת
    if stats_a["shots_on_target"] > stats_b["shots_on_target"]:
        shots_analysis = f"{team_a} איימה יותר למסגרת ({stats_a['shots_on_target']} איומים)"
    elif stats_a["shots_on_target"] < stats_b["shots_on_target"]:
        shots_analysis = f"{team_b} איימה יותר למסגרת ({stats_b['shots_on_target']} איומים)"
    else:
        shots_analysis = "מספר איומים למסגרת היה שווה"
    analysis["shots_on_target"] = shots_analysis

    # ניתוח כללי
    summary = result + ". " + possession_analysis + ". " + shots_analysis + "."
    analysis["summary"] = summary
    return analysis

# דוגמת שימוש:
if __name__ == "__main__":
    team_a = "מכבי תל אביב"
    team_b = "הפועל חיפה"
    score_a = 2
    score_b = 1
    stats_a = {"possession": 60, "shots": 12, "shots_on_target": 8}
    stats_b = {"possession": 40, "shots": 7, "shots_on_target": 3}
    analysis = analyze_football_match(team_a, team_b, score_a, score_b, stats_a, stats_b)
    for k, v in analysis.items():
        print(f"{k}: {v}")