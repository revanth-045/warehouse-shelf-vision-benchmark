# Warehouse Shelf Vision Benchmark

An Innodata Visual Task Factory prototype for testing whether multimodal models
understand spatial relationships in warehouse shelf scenes.

The pipeline generates deterministic synthetic images, asks questions whose
answers come directly from the underlying layouts, evaluates a vision model,
and produces reproducible accuracy reports. Matched image pairs change one
relevant visual detail while keeping the question fixed, which exposes models
that ignore the image change or repeat an earlier answer.

## Benchmark design

- 60 images arranged into 30 matched pairs
- 20 directly-above questions
- 20 directly-below questions
- 20 same-shelf questions
- Independently verified reference answers generated from scene layouts
- Pair-level scoring in addition to ordinary case accuracy

## Saved evaluation

Qwen2.5-VL 3B was evaluated locally through Ollama with one independent image
and question per request.

| Metric | Correct | Total |
|---|---:|---:|
| Individual cases | 45 | 60 |
| Pairs with both answers correct | 18 | 30 |
| Directly above | 17 | 20 |
| Directly below | 14 | 20 |
| Same shelf | 14 | 20 |

The model achieved 75% case accuracy but only 60% complete-pair accuracy. The
pair metric reveals inconsistent visual reasoning that single-image accuracy
can hide.

## Repository contents

- \`benchmark.py\` generates the two-case pilot and scores any response file.
- \`expand.py\` regenerates the full 60-image paired benchmark.
- \`evaluate.py\` sends each image and question independently to Ollama.
- \`report.py\` exports Markdown and CSV reports from scored JSON.
- \`expanded/cases.jsonl\` stores generated cases and reference answers.
- \`qwen-responses.json\` contains the saved model responses.
- \`qwen-results.*\` contains scored results and a readable report.
- \`demo.html\` replays the saved results without a server.
- \`architecture.svg\` explains the end-to-end pipeline.

## Reproduce the benchmark

Python 3.10 or later is recommended.

\`\`\`sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python expand.py
.venv/bin/python benchmark.py score qwen-responses.json \
  --dataset expanded/cases.jsonl > reproduced-results.json
\`\`\`

The scorer normalizes capitalization and final punctuation. Missing responses
count as incorrect.

## Run a local model evaluation

Start Ollama, install a compatible vision model, and run:

\`\`\`sh
python3 evaluate.py \
  --model qwen2.5vl:3b \
  --output new-responses.json

python3 benchmark.py score new-responses.json \
  --dataset expanded/cases.jsonl > new-results.json

python3 report.py new-results.json --model qwen2.5vl:3b
\`\`\`

The evaluator sends only the current image and question to the model. The
reference answer remains local.

## Demo

Open \`demo.html\` in a browser. It shows the overall metrics, task-level
performance, matched pairs, and representative errors.

## Limitations

The current benchmark uses clean synthetic images and a fixed three-by-three
grid. Results do not establish performance on real warehouse photographs,
occlusions, changing lighting, or irregular shelf layouts.

## Hackathon track

Innodata AI Hackathon 2026, Track 2: Visual Task Factory.
