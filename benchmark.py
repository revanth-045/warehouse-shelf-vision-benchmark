import argparse
import json
import random
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
QUESTION = "What color is the bin directly above the blue bin? Answer with one color word."
COLORS = {
    "blue": "#2672cf",
    "red": "#ce4343",
    "green": "#36a05c",
    "yellow": "#e8ad23",
    "purple": "#8654ba",
    "orange": "#ee7c2e",
}


def draw_shelf(layout, path):
    image = Image.new("RGB", (640, 420), "#e7ecf2")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((45, 45, 595, 375), radius=14, fill="#233345")
    for row, bins in enumerate(layout):
        y = 72 + 103 * row
        draw.rectangle((65, y + 72, 575, y + 80), fill="#8392a1")
        for column, color in enumerate(bins):
            x = 86 + 165 * column
            draw.rounded_rectangle((x, y, x + 135, y + 72), radius=9, fill=COLORS[color])
            draw.rounded_rectangle((x + 49, y + 12, x + 86, y + 21), radius=4, fill="#233345")
    image.save(path)


def generate(seed):
    randomizer = random.Random(seed)
    layout = [[randomizer.choice(list(COLORS)[1:]) for _ in range(3)] for _ in range(3)]
    column = randomizer.randrange(3)
    layout[1][column] = "blue"
    alternate = [row.copy() for row in layout]
    alternate[0][column] = randomizer.choice(
        [color for color in COLORS if color not in ("blue", layout[0][column])]
    )
    cases = []
    image_dir = ROOT / "images"
    image_dir.mkdir(exist_ok=True)
    for index, scene in enumerate((layout, alternate), start=1):
        case_id = f"shelf-{index:02}"
        image_path = image_dir / f"{case_id}.png"
        draw_shelf(scene, image_path)
        blue_column = scene[1].index("blue")
        cases.append({
            "id": case_id,
            "pair_id": "above-blue-01",
            "image": str(image_path.relative_to(ROOT)),
            "question": QUESTION,
            "expected": scene[0][blue_column],
            "layout": scene,
        })
    (ROOT / "cases.jsonl").write_text(
        "".join(json.dumps(case) + "\n" for case in cases), encoding="utf-8"
    )


def score(response_path, dataset_path):
    responses = json.loads(response_path.read_text(encoding="utf-8"))
    dataset = dataset_path.read_text(encoding="utf-8")
    results = []
    pairs = {}
    tasks = {}
    for case in map(json.loads, dataset.splitlines()):
        answer = responses.get(case["id"])
        normalized = answer.strip().lower().rstrip(".!?") if isinstance(answer, str) else None
        correct = normalized == case["expected"]
        pairs.setdefault(case["pair_id"], []).append(correct)
        tasks.setdefault(case.get("task", "above"), []).append(correct)
        results.append({
            "id": case["id"],
            "expected": case["expected"],
            "response": answer,
            "correct": correct,
        })
    answered = sum(result["response"] is not None for result in results)
    correct = sum(result["correct"] for result in results)
    print(json.dumps({
        "answered": answered,
        "correct": correct,
        "total": len(results),
        "pairs_both_correct": sum(len(pair) == 2 and all(pair) for pair in pairs.values()),
        "total_pairs": len(pairs),
        "by_task": {task: {"correct": sum(scores), "total": len(scores)}
                    for task, scores in tasks.items()},
        "results": results,
    }, indent=2))


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    generator = commands.add_parser("generate")
    generator.add_argument("--seed", type=int, default=42)
    scorer = commands.add_parser("score")
    scorer.add_argument("responses", type=Path)
    scorer.add_argument("--dataset", type=Path, default=ROOT / "cases.jsonl")
    args = parser.parse_args()
    if args.command == "generate":
        generate(args.seed)
    else:
        score(args.responses, args.dataset)


if __name__ == "__main__":
    main()
