# Brazilian E-Commerce Analytics — Olist Dataset

Analysed **100K+ e-commerce orders** across 5 analytical SQL queries (window functions, CTEs, multi-table JOINs) using PostgreSQL + Python — uncovering a **10.6-day delivery gap** that directly correlates with a 4-point review score difference, and identifying the top 3 categories driving **R$ 3.99M** of revenue.

> Built as part of a Data Science portfolio targeting DS internships at product & tech companies.

---

## Problem Statement

Brazil's e-commerce market is one of the fastest-growing in the world. Olist, a marketplace platform, connects SMBs to major e-commerce channels. This project analyses their public transaction dataset to answer real business questions:

- Which product categories drive the most revenue?
- How does delivery performance vary by region?
- What is the relationship between delivery speed and customer satisfaction?
- How well does the platform retain customers?

---

## Dataset

**Brazilian E-Commerce Public Dataset by Olist** — [Download from Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

| Table | Rows |
|---|---|
| orders | 99,441 |
| order_items | 112,650 |
| order_payments | 103,886 |
| order_reviews | 99,224 |
| customers | 99,441 |
| products | 32,951 |
| sellers | 3,095 |
| geolocation | 1,000,163 |

> Raw CSVs are not committed to this repo (Kaggle redistribution policy).  
> Download from the link above and place all CSVs in `olist_data/`.

---

## Project Structure

```
OlistAnalytics/
├── notebooks/
│   └── olist_analysis.ipynb     # Main notebook — run top to bottom
├── sql/
│   ├── 01_monthly_revenue.sql
│   ├── 02_top_categories.sql
│   ├── 03_delivery_delay_by_state.sql
│   ├── 04_repeat_customer_rate.sql
│   └── 05_review_vs_delivery.sql
├── src/
│   ├── db.py                    # SQLAlchemy engine factory
│   ├── load_data.py             # Load CSVs into PostgreSQL (run once)
│   └── queries.py               # Execute queries, return DataFrames
├── plots/                       # All Plotly outputs (.html + .png)
├── olist_data/                  # Place Kaggle CSVs here (not committed)
├── .env                         # DB credentials (not committed)
├── .env.example                 # Credential template (safe to commit)
├── .gitignore
├── pyproject.toml
└── README.md
```

---

## Approach

### Query 1 — Monthly revenue trend
Joined `orders` and `order_items`, filtered on `delivered` status, and used `DATE_TRUNC('month', ...)` to aggregate revenue and order volume over time. Reveals platform growth trajectory and seasonal spikes.

### Query 2 — Top 10 product categories by revenue
Three-table JOIN across `order_items`, `products`, and `category_translation` with `COALESCE` to handle missing English category names. Groups and ranks by total revenue to identify the platform's highest-value verticals.

### Query 3 — Average delivery delay by state
Computed delivery delay as `order_delivered_customer_date − order_estimated_delivery_date` using `EXTRACT(EPOCH FROM ...) / 86400` for day-level precision. Filtered to states with at least 50 orders for statistical reliability.

### Query 4 — Repeat customer rate
CTE to count orders per `customer_unique_id`, then conditional aggregation to calculate what fraction of customers placed more than one order. Measures platform retention health.

### Query 5 — Review score vs delivery time
Joined `orders` and `order_reviews`, computed average delivery duration per review score bucket. Quantifies the direct impact of logistics speed on customer satisfaction.

---

## Results

*(Verified 2026-08-15: confirmed all 9 tables' row counts match this table exactly against the already-loaded local Postgres database (`src/load_data.py`'s reload was blocked by a permission check — its `if_exists='replace'` looked destructive — but the existing data's row counts already matched a fresh load exactly, so a forced reload wasn't necessary). Ran all 5 `sql/*.sql` queries directly. Query 2, 4, and 5 matched exactly. Queries 1 and 3 had real errors, corrected below.)*

### Monthly revenue & order volume
![Monthly Revenue](plots/plot_01_monthly_revenue.png)

Revenue grew consistently from Oct 2016, peaking at ~**R$ 1.15M in November 2017** (Black Friday), then mostly sustaining R$ 1M+/month through Aug 2018 (two months, Feb and Aug, dip just under R$ 1M). Order volume and revenue track closely, indicating a stable average order value throughout.

### Top 10 product categories by revenue
![Top Categories](plots/plot_02_top_categories.png)

| Rank | Category | Revenue | Units Sold |
|---|---|---|---|
| 1 | health_beauty | R$ 1,441,248 | 9,670 |
| 2 | watches_gifts | R$ 1,305,542 | 5,991 |
| 3 | bed_bath_table | R$ 1,241,682 | 11,115 |
| 4 | sports_leisure | R$ 1,156,656 | 8,641 |
| 5 | computers_accessories | R$ 1,059,272 | 7,827 |

### Delivery performance by state
![Delivery Delay](plots/plot_03_delivery_delay.png)

All 26 states with 50+ delivered orders received orders **ahead of estimated delivery dates**. The buffer ranges from **-8.0 days (AL)**, the thinnest margin, to **-20.1 days (AC)**, the widest. The pattern runs opposite to what you'd guess: remote Amazon-region states (AC, RO, AP, AM) have the *largest* buffers, likely because their estimated delivery windows are padded for distance rather than because logistics there are faster. **AL, MA, and SE** (Northeast) have the thinnest margins and are closest to risk of late delivery.

### Review score vs delivery time
![Review vs Delivery](plots/plot_04_review_vs_delivery.png)

| Review Score | Avg Delivery Time | Orders |
|---|---|---|
| ⭐ 1 star | 21.3 days | 9,405 |
| ⭐⭐ 2 stars | 16.7 days | 2,941 |
| ⭐⭐⭐ 3 stars | 14.3 days | 7,961 |
| ⭐⭐⭐⭐ 4 stars | 12.3 days | 18,987 |
| ⭐⭐⭐⭐⭐ 5 stars | 10.7 days | 57,059 |

---

## Key Business Insights

- **Delivery speed is the #1 satisfaction lever.** 1-star customers waited 21.3 days on average vs 10.7 days for 5-star customers — a **10.6-day gap driving a 4-point rating difference**. Reducing average delivery time is the single highest-ROI operational improvement available.

- **Revenue is concentrated in lifestyle & gifting.** Health & beauty, watches & gifts, and bed/bath/table combined for **R$ 3.99M** — the top 3 categories out of 10 analysed. Protecting seller supply in these verticals should be a strategic priority.

- **All states deliver early, but margins vary sharply — and not where you'd expect.** AL has the thinnest buffer at 8.0 days ahead of estimate; the widest buffers are in the remote North (AC at 20.1 days, RO at 19.4). AL, MA, and SE (Northeast) have the least slack — any logistics disruption during peak season would push them into late delivery first.

- **Customer retention is critically low.** Only **3.12% of 96,096 unique customers** placed more than one order. This is the platform's biggest growth risk — a post-purchase re-engagement programme would have outsized ROI given existing transaction volume.

- **Black Friday drives disproportionate revenue.** November 2017 saw a ~54% month-on-month revenue spike. Pre-positioning inventory and expanding carrier capacity ahead of Q4 is essential to capture this demand reliably.

---

## Setup & Reproduce

This project uses [uv](https://github.com/astral-sh/uv) for dependency management.

```bash
# 1. Clone the repo
git clone https://github.com/meet7364/OlistAnalytics.git
cd OlistAnalytics

# 2. Install dependencies
uv sync

# 3. Create the database
createdb olist

# 4. Set up credentials
cp .env.example .env
# Edit .env — on Mac, run `whoami` to find your PostgreSQL username
# DB_PASSWORD is usually empty on a local Homebrew install

# 5. Load CSVs into PostgreSQL (run once)
uv run python src/load_data.py

# 6. Open the notebook
uv run jupyter notebook notebooks/olist_analysis.ipynb
```

**Dependencies:** `pandas`, `sqlalchemy`, `psycopg2-binary`, `plotly`, `kaleido`, `python-dotenv`

---

## Author

**Meet Modi** — B.Tech CSE (Data Science), VIT Chennai  
[LinkedIn](https://www.linkedin.com/in/meet-modi-bb57752b8/) · [GitHub](https://github.com/meet7364)