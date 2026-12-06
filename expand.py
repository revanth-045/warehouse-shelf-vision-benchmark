"""Generate 30 matched pairs from three spatial reasoning tasks."""

import json
import random
from pathlib import Path

from benchmark import draw_shelf


def generate():
    rng = random.Random(42)
    root = Path(__file__).resolve().parent / "expanded"
    images = root / "images"
    images.mkdir(parents=True, exist_ok=True)
    cases = []
    background = ["red", "green", "orange", "yellow"]
    for index in range(30):
        layout = [[rng.choice(background) for _ in range(3)] for _ in range(3)]
        row, column = 1, rng.randrange(3)
        layout[row][column] = "blue"
        other_column = rng.choice([value for value in range(3) if value != column])
        variant = [line.copy() for line in layout]
        task = index % 3
        if task < 2:
            offset, relation = [(-1, "above"), (1, "below")][task]
            target_row = row + offset
            original = layout[target_row][column]
            variant[target_row][column] = rng.choice([c for c in background if c != original])
            question = f"What color is the bin directly {relation} the blue bin? Answer with one color word."
            expected = [scene[target_row][column] for scene in (layout, variant)]
        else:
            alternate_row = rng.choice([0, 2])
            layout[row][other_column] = "purple"
            variant[alternate_row][other_column] = "purple"
            if index % 2 == 1:
                layout, variant = variant, layout
            question = "Are the blue and purple bins on the same shelf? Answer yes or no."
            expected = [
                "yes" if "purple" in next(line for line in scene if "blue" in line) else "no"
                for scene in (layout, variant)
            ]
        pair_id = f"pair-{index + 1:02}"
        for suffix, scene, answer in zip(("a", "b"), (layout, variant), expected):
            case_id = f"{pair_id}-{suffix}"
            image_path = images / f"{case_id}.png"
            draw_shelf(scene, image_path)
            cases.append({
                "id": case_id,
                "pair_id": pair_id,
                "task": ("above", "below", "same_shelf")[task],
                "image": str(image_path.relative_to(root)),
                "question": question,
                "expected": answer,
                "layout": scene,
            })
    (root / "cases.jsonl").write_text(
        "".join(json.dumps(case) + "\n" for case in cases), encoding="utf-8"
    )


if __name__ == "__main__":
    generate()
