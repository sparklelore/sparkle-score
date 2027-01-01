# Sparkle Score

<p align="center"><img src="figures/fig1.svg" alt="How the Sparkle Score is computed for one product on one day" width="680"></p>

An open method for one number, 0 to 100: how much of the attention from Google and AI answers (ChatGPT, Gemini, Claude, Google's AI Overview and AI Mode) goes to a product, scored the same way for every competitor.

- **Whitepaper:** [WHITEPAPER.md](WHITEPAPER.md), also at [sparklelore.com/sparkle-score](https://sparklelore.com/sparkle-score)
- **Reference implementation:** [sparkle_score.py](sparkle_score.py), Python standard library only
- **Version 1.1** (December 2026): adds category markets (§6.1) and a weekly form (§9.1), used by the Sparkle Index
- **Live data:** [the Sparkle Index](https://sparklelore.com/sparkle-index), updated weekly, scored with this method

## How it works

For each buyer question in a market, every place it is answered counts:

- **Questions more people ask count more:** `1 + log2(1 + monthly searches)`, and no question carries more than twice the average share.
- **Places more people use count more:** Google 0.70, AI Overview 0.12, ChatGPT 0.10, Gemini 0.04, Claude 0.02, AI Mode 0.02.
- **The top spot counts more than the tenth:** Google by published click-through rates, AI answers by `exp(-0.16 (place - 1))`.

The score is what a product gets divided by what the top spot everywhere would get, averaged over seven days. A question that names a product doesn't count for that product; visits and ad spend never count.

## Try it

```
python sparkle_score.py examples/worked_example.json
```

```
Lantern Notes: 21  (Google 17, AI 48)
   44 points left on “lecture notes app”
   35 points left on “best note taking app for students”
Inkwell: 62  (Google 58, AI 88)
   38 points left on “lecture notes app”
```

This is the whitepaper's worked example (§12). Run the checks with `python -m pytest tests`.

## The Sparkle Index

The [Sparkle Index](https://sparklelore.com/sparkle-index) applies this method to a whole market each week: every AI visibility company on the AI marketing map (754) is scored on the same buyer questions, asked on Google, AI Overview, AI Mode, ChatGPT, Gemini and Claude.

- **Data:** each week's questions, answers and scores, in [`index/`](index/) and at [sparklelore.com/sparkle-index.json](https://sparklelore.com/sparkle-index.json), under CC BY 4.0.
- **Check it yourself:** `python reproduce_index.py index/visibility/2026-12-30.json` recomputes every score from the published answers.

## Get your own score

The free check at [sparklelore.com](https://sparklelore.com/#brief) gives any website a quick Sparkle Score in about a minute. [Sparklelore](https://sparklelore.com) checks 10 to 20 questions every day and turns the biggest gaps into tasks.

## License

- Code (`sparkle_score.py`, `reproduce_index.py`, `tests/`, `examples/`): [MIT](LICENSE)
- Sparkle Index data (`index/`): [CC BY 4.0](LICENSE-CC-BY-4.0.md)
- Whitepaper (`WHITEPAPER.md`): [CC BY 4.0](LICENSE-CC-BY-4.0.md). Reuse it, credit Sparklelore.
