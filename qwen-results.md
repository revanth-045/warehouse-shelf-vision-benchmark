# Warehouse Shelf Vision Benchmark Results

Model evaluated: **qwen2.5vl:3b**

Responses received: **60/60**.

| Metric | Correct | Total |
|---|---:|---:|
| Cases | 45 | 60 |
| Pairs with both answers correct | 18 | 30 |
| Above | 17 | 20 |
| Below | 14 | 20 |
| Same Shelf | 14 | 20 |

Each inference received one image and one question. Answers were derived from the generated shelf layout. Scoring ignores capitalization and terminal punctuation.

## Example errors

- [`pair-04-a`](expanded/images/pair-04-a.png) expected **yellow**. The model answered "Orange".
- [`pair-04-b`](expanded/images/pair-04-b.png) expected **green**. The model answered "Orange".
- [`pair-06-a`](expanded/images/pair-06-a.png) expected **no**. The model answered "Yes.".
- [`pair-07-b`](expanded/images/pair-07-b.png) expected **green**. The model answered "Orange".
- [`pair-09-b`](expanded/images/pair-09-b.png) expected **no**. The model answered "Yes.".

## Limitations

The images are clean, synthetic, and use a fixed grid. The results cover this dataset and do not establish performance on real warehouse photos, occlusions, or other lighting conditions.
