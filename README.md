# Customer Behavior Analytics

**Author:** CHITRANG  
**Contact:** angrypicnic99@gmail.com

End-to-end retail analysis of 3,900 shopping records. Python cleans the extract, MySQL stores the analysis table, SQL answers the business questions, and Power BI presents the interactive dashboard.

## Verified headline metrics

| Metric | Value |
| --- | --- |
| Customers | 3,900 |
| Total revenue | $233,081 |
| Average purchase amount | $59.76 |
| Average review rating | 3.75 |
| Subscriber share | 27% |

## Project layout

```
data/                     Raw and cleaned CSV files
notebooks/                Exploratory analysis and cleaning notebook
scripts/                  Cleaning, verification, MySQL load, and Power BI project builder
sql/                      MySQL business queries
docs/                     SQL results, pipeline checklist, project report, Gamma outline
powerbi/                  PBIP project, theme, build guide, and PBIX
```

## Setup

1. Create a virtual environment if you want one, then install dependencies:

```powershell
python -m pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and set the local MySQL password.

```
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DATABASE=customer_behavior
MYSQL_USER=root
MYSQL_PASSWORD=
```

3. Clean the raw extract and confirm the cleaned file:

```powershell
python scripts/clean_data.py
python scripts/verify_cleaned_data.py
```

4. Load MySQL:

```powershell
python scripts/load_to_mysql.py
```

5. Run the SQL in `sql/business_queries.sql`, or execute and check all ten queries:

```powershell
python scripts/run_business_queries.py
```

Verified outputs are in `docs/sql_results_summary.md`. The full reproduction order is in `docs/pipeline_checklist.md`.

6. Open `powerbi/customer_behavior_dashboard.pbip` in Power BI Desktop. Connection steps are in `powerbi/dashboard_build_guide.md`.

Repository: https://github.com/CHITRANGrai/customer-behavior-analytics

## Cleaning rules

- Missing `Review Rating` values are filled with the median rating of the same category.
- Column names are converted to snake_case, and purchase amount is stored as `purchase_amount`.
- `age_group` uses quartile bins: Young Adult, Adult, Middle-Aged, Senior.
- `purchase_frequency_days` maps Weekly=7, Fortnightly=14, Bi-Weekly=14, Monthly=30, Quarterly=90, Every 3 Months=90, Annually=365.
- `promo_code_used` is dropped when it matches `discount_applied` on every row.

## Dashboard

The Power BI page uses a 1500 x 820 canvas, a centered `Customer Behavior Dashboard` header, four slicers, three KPI cards, a subscription donut, category column charts, and age-group bar charts. Slicers cross-filter the page.

## Gamma presentation

1. Open Gamma and sign in as CHITRANG (`angrypicnic99@gmail.com`).
2. Create a new presentation from a prompt.
3. Paste the full contents of `docs/gamma_import_prompt.txt`.
4. Keep the verified figures unchanged.
5. Export the deck as PPTX or PDF.
6. Store the exported file with this project under CHITRANG.

The slide-by-slide outline is in `docs/gamma_slides_outline.md`.

## Report

The written findings and recommendations are in `docs/project_report.md`.
