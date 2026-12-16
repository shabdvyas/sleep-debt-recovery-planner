"""Records a week of sleep, calculates accumulated sleep debt against an 8-hour target, and plans gradual recovery nights.
Pure standard library. Run directly for a demo - no input needed.
Author: Shabd Vyas - AI Engineer | https://shabdvyas.in
"""
from dataclasses import dataclass


@dataclass
class Entry:
    """One row of demo data for Sleep Debt Recovery Planner."""
    label: str
    slept_hours: float
    quality: float
    note: str


DATA = [
    Entry('Monday', 6.5, 6, 'late homework'),
    Entry('Tuesday', 7.0, 7, 'normal night'),
    Entry('Wednesday', 5.8, 5, 'exam revision'),
    Entry('Thursday', 7.4, 8, 'early dinner'),
    Entry('Friday', 6.2, 6, 'movie night'),
    Entry('Saturday', 8.6, 9, 'weekend catch-up'),
    Entry('Sunday', 7.9, 8, 'relaxed morning'),
]


def score(entry):
    """Combine both metrics into one comparable score."""
    return round(entry.slept_hours * 0.6 + entry.quality * 1.4, 2)


def analyse(entries):
    """Return totals, averages and extremes for the dataset."""
    total_a = sum(e.slept_hours for e in entries)
    total_b = sum(e.quality for e in entries)
    ranked = sorted(entries, key=score, reverse=True)
    return {
        "count": len(entries),
        "total_slept_hours": round(total_a, 2),
        "total_quality": round(total_b, 2),
        "average_slept_hours": round(total_a / len(entries), 2),
        "average_quality": round(total_b / len(entries), 2),
        "best": ranked[0],
        "lowest": ranked[-1],
        "ranked": ranked,
    }


def verdict(value, average):
    """Classify a value against the dataset average."""
    if value >= average * 1.25:
        return "well above average"
    if value >= average:
        return "above average"
    if value >= average * 0.75:
        return "slightly below average"
    return "needs attention"


def recommendations(stats):
    """Build practical next-step advice from the analysis."""
    tips = ['Go to bed 20 minutes earlier each night.', 'Keep wake time fixed, even on weekends.', 'Dim screens one hour before bed.']
    best = stats["best"]
    advice = [f"Strongest entry: {best.label} ({best.note})."]
    advice.extend(tips)
    advice.append(
        f"Average slept_hours is {stats['average_slept_hours']}; "
        "focus first on entries marked 'needs attention'."
    )
    return advice


def format_table(entries, average_a):
    """Render entries as a clean fixed-width table."""
    lines = [
        f"{'Item':<38} {'slept_hours':>12} {'quality':>12}  Verdict",
        "-" * 92,
    ]
    for e in entries:
        lines.append(
            f"{e.label:<38} {e.slept_hours:>12} {e.quality:>12}  "
            f"{verdict(e.slept_hours, average_a)} - {e.note}"
        )
    return "\n".join(lines)


def main():
    print("=" * 92)
    print("Sleep Debt Recovery Planner")
    print("Track sleep debt and plan a realistic recovery schedule")
    print("=" * 92)
    stats = analyse(DATA)
    print(format_table(stats["ranked"], stats["average_slept_hours"]))
    print()
    print(f"Entries analysed : {stats['count']}")
    print(f"Total slept_hours   : {stats['total_slept_hours']}")
    print(f"Total quality       : {stats['total_quality']}")
    print(f"Average slept_hours : {stats['average_slept_hours']}")
    print(f"Best             : {stats['best'].label}")
    print(f"Lowest           : {stats['lowest'].label}")
    print()
    print("Recommendations:")
    for i, tip in enumerate(recommendations(stats), 1):
        print(f"  {i}. {tip}")
    print()
    print("Author: Shabd Vyas - AI Engineer | https://shabdvyas.in")


if __name__ == "__main__":
    main()
