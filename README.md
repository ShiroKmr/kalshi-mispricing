# Kalshi Mispricing Project

A research project for comparing **model-estimated probabilities** with **Kalshi market prices** and identifying potential mispricing opportunities.

The project combines economic/news information, machine learning probability estimates, and market data. The final goal is to evaluate whether a trade has positive expected value after accounting for fees, liquidity, and risk.

## Current Status

**Phase 1–2: Kalshi Data Collection — Completed**

- Integrated the Kalshi API to retrieve economic prediction markets, focusing on US CPI and unemployment.
- Implemented Pydantic models for market data and economic contracts.
- Built a SQLite database (`kalshi.db`) to store market information and historical price snapshots.

**Phase 3: News Data Collection — Completed**

- Integrated The Guardian API to retrieve economic news articles.
- Implemented pagination, keyword-based relevance filtering, and US-specific filtering.
- Created a separate SQLite database (`news.db`) to store article titles, publication dates, URLs, and original content.
- Implemented SQL-based deduplication using unique article IDs.
- Added manual incremental collection by updating the starting date before each run.

## Next Steps

- **Economic Data:** Integrate BLS data to collect official CPI and unemployment observations.
- **Data Pipeline:** Organize historical market snapshots, news, and economic releases for modeling.
- **LLM Analysis:** Use NVIDIA Nemotron to extract structured economic signals from news articles.
- **Machine Learning:** Train Logistic Regression and XGBoost models to estimate fair event probabilities.
- **Mathematical Analysis:** Evaluate probability consistency across related market contracts.
- **Mispricing Detection:** Compare model estimates, mathematical constraints, and Kalshi prices to identify potential trading opportunities.

## Tools

**Current:** Python, httpx, Pydantic, SQLite, SQL, Kalshi API, The Guardian API.

**Planned:** NVIDIA Nemotron, scikit-learn, XGBoost, pandas.

## Running Snapshot Collection

Install project dependencies:

```bash
uv sync
```

Run the collection script:

```bash
uv run python -m src.saveSnap
```

The script fetches economic markets from Kalshi and relevant economic news from The Guardian, then stores the results in separate SQLite databases.

News collection currently uses a manually configured `fromDate` in `saveSnap.py`. Previously stored articles are skipped automatically based on their unique IDs.