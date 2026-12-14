"""Verify published totals and render the support comparison using Python alone."""
import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_counts():
    groups = {}
    with (ROOT / "data/summary.csv").open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            group = groups.setdefault(row["comparison"], {})
            pair = int(row["flagged"]), int(row["accounts"])
            if row["segment"] in group or not 0 <= pair[0] <= pair[1] or not pair[1]:
                raise ValueError(row)
            group[row["segment"]] = pair
    return groups


def verify(groups):
    expected = {"Plan": (114, 400), "Events": (114, 400), "Paid support": (68, 269),
                "Activity and support": (109, 367)}
    expected.update({f"Support {h}h": (109, 367) for h in (8, 12, 16)})
    for name, target in expected.items():
        if tuple(map(sum, zip(*groups[name].values()))) != target:
            raise ValueError(f"Unexpected totals for {name}")
    for band, pair in groups["Support 12h"].items():
        parts = [groups["Activity and support"][f"{label} / {band}"]
                 for label in ("Recorded", "None")]
        if tuple(map(sum, zip(*parts))) != pair:
            raise ValueError(f"Activity split does not reconcile for {band}")


def chart(groups):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 326" role="img">',
           '<title>Share with a cancellation flag by average ticket resolution time</title>',
           '<rect width="900" height="326" rx="14" fill="#f4f7fa"/>',
           '<g font-family="Arial, sans-serif" fill="#142f46">']

    def label(x, y, value, size=17, weight=400):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}">'
                   f'{escape(value)}</text>')

    label(30, 40, "Accounts with a cancellation flag", 26, 700)
    label(30, 69, "Grouped by each account’s average ticket resolution time", 18)
    for i, (name, title) in enumerate([("Support 12h", "All plans"), ("Paid support", "Paid plans")]):
        y = 116 + i * 94
        label(30, y + 18, title, 18, 700)
        for j, (band, caption) in enumerate([("<=12h", "≤ 12 hours"), (">12h", "> 12 hours")]):
            k, n = groups[name][band]
            baseline = y + j * 36
            label(162, baseline, caption)
            for width, color in [(430, "#dce5ec"), (430 * k / n, ["#137870", "#b64a24"][j])]:
                svg.append(f'<rect x="276" y="{baseline-16}" width="{width:.2f}" '
                           f'height="19" rx="3" fill="{color}"/>')
            label(722, baseline, f"{k/n:.1%}", 18, 700)
            label(790, baseline, f"{k}/{n}", 16)
    label(30, 301, "Each bar spans 0–100%. Paid accounts are a subset of the 367 accounts with tickets.", 16)
    return "\n".join(svg + ["</g></svg>", ""])


if __name__ == "__main__":
    groups = read_counts()
    verify(groups)
    for name, rows in groups.items():
        for segment, (k, n) in rows.items():
            print(f"{name:22} {segment:18} {k:3}/{n:<3} {k/n:6.1%}")
    (ROOT / "reports/support.svg").write_text(chart(groups), encoding="utf-8")
