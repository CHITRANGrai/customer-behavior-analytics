# Pipeline Checklist

**Author:** CHITRANG  
**Contact:** angrypicnic99@gmail.com

Use this checklist to reproduce the customer behavior project from the raw extract through the dashboard and presentation.

## 1. Inspect and clean

```powershell
python scripts/clean_data.py
python scripts/verify_cleaned_data.py
```

Confirm:

- Raw and cleaned files both contain 3,900 rows
- Missing review ratings are filled
- Column names are snake_case
- `purchase_amount`, `age_group`, and `purchase_frequency_days` are present
- `promo_code_used` is absent
- No null values remain

## 2. Load MySQL

Copy `.env.example` to `.env`, set the local password, then run:

```powershell
python scripts/load_to_mysql.py
```

Confirm `customer_behavior.customer` contains 3,900 rows.

## 3. Run the business queries

```powershell
python scripts/run_business_queries.py
```

The script executes the ten queries in `sql/business_queries.sql` and checks the verified headline results in `docs/sql_results_summary.md`.

## 4. Open the dashboard

Open `powerbi/customer_behavior_dashboard.pbip` or `powerbi/customer_behavior_dashboard.pbix` in Power BI Desktop. Connection steps are in `powerbi/dashboard_build_guide.md`.

Confirm the unfiltered cards show 3,900 customers, $59.76 average purchase amount, and 3.75 average review rating. Then use the slicers to confirm the other visuals update.

## 5. Read the report

The written findings are in `docs/project_report.md`.

## 6. Build the Gamma deck

Paste `docs/gamma_import_prompt.txt` into Gamma while signed in as CHITRANG (`angrypicnic99@gmail.com`), then export PPTX or PDF.
