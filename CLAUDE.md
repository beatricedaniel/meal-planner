# meal-planner

Suggests one office lunch-box meal and one light dinner soup from a recipe database, minimising prep time under a €25 total budget. Built with **local open-source models only** (Ollama), as a project to practise the LLM evaluation concepts of *AI Engineering* (Chip Huyen): RAG over the recipe database, tool use for ingredient prices and plan maths.

## Architecture

- `search_recipes(query, filters, k)`: retrieval (metadata filters for hard facts + embeddings for preferences).
- `get_price(ingredient)`: price lookup with fuzzy matching; returns close matches when not found.
- `evaluate_plan(lunch_id, soup_id, portions)`: scaling, total cost (shared ingredients counted once), total time, pass/fail per constraint.
- The agent proposes plans and calls tools; **the LLM never does arithmetic**: all cost/time maths happens in code.
- Three systems are compared on the same requests: brute-force optimiser (code only), RAG + optimiser, full agent.

## Workflow: eval-driven development

For every component:
1. Define the criterion and metric.
2. Label 20–50 eval cases **before** building.
3. Build the simplest baseline first (rules, brute force, smallest model).
4. Build the improved version.
5. Run the evals and save results to `evals/results/<date>_<component>_<model>.json` (model, prompt version, scores).
6. Read 10–20 failures by hand and group them by cause.
7. Commit if good enough; otherwise fix the biggest failure group or add the failing cases to the eval set.

## Conventions

- Python ≥ 3.12, src layout: package `src/meal_planner/`, tests in `tests/`, run `pytest`.
- Models via Ollama: `qwen3:8b`, `qwen3:14b` (agent, judge), `nomic-embed-text` (embeddings). Keep loaded models under ~16 GB in total.
- Prompts live as files in `src/meal_planner/prompts/` so they are versioned.
- Cache every model output on disk, keyed on model + prompt + input.
- Raw downloaded datasets go in `data/raw/` (gitignored); only commit small filtered subsets whose licence allows it.
- This repo is **public**: never commit personal data, private notes or the book's content.

## Git

- Small commits on `main`; put the metric change in the message (e.g. "Parser v2: exact match 72% → 88%"); tag finished milestones (`git tag m3-core`).
- Several Claude sessions may work in this folder at once: **stage only the files you changed** (`git add <paths>`), never `git add -A` or `git commit -a`.
- Commit or push only when asked.
