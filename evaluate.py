"""Ask a local Ollama vision model one independent question per image."""

import argparse
import base64
import json
from pathlib import Path
from urllib.request import Request, urlopen


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", type=Path, default=Path("expanded/cases.jsonl"))
    parser.add_argument("--model", default="qwen2.5vl:3b")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--limit", type=int)
    args = parser.parse_args()
    cases = [json.loads(line) for line in args.dataset.read_text().splitlines()]
    responses = json.loads(args.output.read_text()) if args.output.exists() else {}
    for case in cases[:args.limit]:
        if case["id"] in responses:
            continue
        image = (args.dataset.parent / case["image"]).read_bytes()
        payload = {
            "model": args.model,
            "prompt": case["question"],
            "images": [base64.b64encode(image).decode("ascii")],
            "stream": False,
            "options": {"temperature": 0, "num_predict": 24},
        }
        request = Request(
            "http://127.0.0.1:11434/api/generate",
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urlopen(request, timeout=180) as response:
            answer = json.load(response)["response"].strip()
        responses[case["id"]] = answer
        temporary = args.output.with_suffix(".tmp")
        temporary.write_text(json.dumps(responses, indent=2) + "\n")
        temporary.replace(args.output)
        print(f'{case["id"]}: {answer}', flush=True)


if __name__ == "__main__":
    main()
