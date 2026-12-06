# Innodata Visual Task Factory submission

## Project description

Warehouse Shelf Vision Benchmark tests whether a vision model can use spatial relationships to identify the correct bin in a synthetic warehouse scene. A seeded Python pipeline draws shelves and derives the reference answers from the underlying layouts. The benchmark uses 60 images in 30 matched pairs. Each pair asks the same question while changing the correct answer through a targeted visual edit.

Qwen2.5-VL 3B received each image and its question independently via Ollama. It answered 45 of 60 cases correctly and got both answers right in 18 of 30 pairs. Accuracy was 17 of 20 on above, 14 of 20 on below, and 14 of 20 on same-shelf questions. In one pair, the expected answer changed from yellow to green, while the model answered orange both times. These results cover one model and clean synthetic shelf scenes.

## 60-second walkthrough

- **0–12 seconds.** Introduce the task. “We test whether a model can locate the right bin when the shelf changes.”
- **12–26 seconds.** Show that Python draws images from known layouts. Explain that the model receives the image and question while the scorer uses the saved answer key.
- **26–42 seconds.** Open `demo.html`. Show pair 01, where both answers are right, then pair 04, where the model answers orange twice.
- **42–60 seconds.** Show the metrics. “The model got 75% of images right, but answered both images correctly in only 60% of pairs. That gap is why we measure both.”

The HTML is a standalone replay of saved benchmark results. Use it in a screen recording if the portal asks for a video.
