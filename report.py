"""Produce a shareable report from scored benchmark results."""

import argparse
import csv
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("results", type=Path)
    parser.add_argument("--model", required=True)
    args = parser.parse_args()
    report = json.loads(args.results.read_text())
    stem = args.results.with_suffix("")
    with stem.with_suffix(".csv").open("w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=("id", "expected", "response", "correct"))
        writer.writeheader()
        writer.writerows(report["results"])
    complete = report["answered"] == report["total"]
    lines = [
        "# Warehouse Shelf Vision Benchmark Results",
        "",
        f"Model evaluated: **{args.model}**",
        "",
        f"Responses received: **{report['answered']}/{report['total']}**.",
        "",
        "| Metric | Correct | Total |",
        "|---|---:|---:|",
        f"| Cases | {report['correct']} | {report['total']} |",
        f"| Pairs with both answers correct | {report['pairs_both_correct']} | {report['total_pairs']} |",
    ]
    for task, stats in report["by_task"].items():
        lines.append(f"| {task.replace('_', ' ').title()} | {stats['correct']} | {stats['total']} |")
    lines.extend(["", "Each inference received one image and one question. Answers were derived from the generated shelf layout. Scoring ignores capitalization and terminal punctuation."])
    if not complete:
        lines.extend(["", "This run is partial. Unanswered cases are counted as incorrect in the table."])
    failures = [
        row for row in report["results"] if row["response"] is not None and not row["correct"]
    ]
    if failures:
        lines.extend(["", "## Example errors", ""])
        for row in failures[:5]:
            lines.append(f"- [`{row['id']}`](expanded/images/{row['id']}.png) expected **{row['expected']}**. The model answered {json.dumps(row['response'])}.")
    lines.extend(["", "## Limitations", "", "The images are clean, synthetic, and use a fixed grid. The results cover this dataset and do not establish performance on real warehouse photos, occlusions, or other lighting conditions."])
    stem.with_suffix(".md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
