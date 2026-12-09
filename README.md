# meal-planner

Suggests two recipes from a recipe database: one office lunch-box meal and one light dinner soup, 5 portions each, with the shortest total prep time and a total cost of at most €25.

It runs on local open-source models only, and the project exists to practise the evaluation concepts from *AI Engineering* (Chip Huyen):

- **RAG:** retrieval over the recipe database.
- **Tool use:** ingredient price lookup plus a plan calculator.

## Layout

```
src/meal_planner/   Python package
  tools.py          search_recipes, get_price, evaluate_plan
  agent.py          agent loop (search → propose → evaluate → swap)
data/               recipes.json, prices.csv
evals/              eval sets and results
tests/              unit tests
```

## Setup

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

Models run locally with [Ollama](https://ollama.com):

```bash
brew install ollama && brew services start ollama
ollama pull qwen3:8b qwen3:14b nomic-embed-text
```
