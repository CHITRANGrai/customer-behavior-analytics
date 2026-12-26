# Power BI Dashboard Build Guide

**Author:** CHITRANG  
**Contact:** angrypicnic99@gmail.com

This guide connects the Customer Behavior Dashboard to the MySQL table created by `scripts/load_to_mysql.py`.

## Prerequisites

1. MySQL Server is running on `localhost:3306`.
2. `.env` contains the local MySQL credentials.
3. The cleaned table is loaded:

```powershell
python scripts/clean_data.py
python scripts/load_to_mysql.py
```

Confirm the load:

```sql
USE customer_behavior;
SELECT COUNT(*) FROM customer;
```

The query should return `3900`. Then run `python scripts/run_business_queries.py` to confirm the ten business queries still match `docs/sql_results_summary.md`.

## Open the project

1. Open Power BI Desktop.
2. Choose **File > Open report > Browse**.
3. Open `powerbi/customer_behavior_dashboard.pbip`.

## Connect to MySQL

1. If Power BI asks for credentials, choose **Database**.
2. Enter the MySQL user and password from `.env`.
3. Set the credential level to the `customer_behavior` database on `localhost`.
4. Select **Connect**.
5. If a privacy prompt appears, keep the default organizational setting for this local source and continue.
6. Refresh the model with **Home > Refresh**.

The semantic model reads `customer_behavior.customer` through the MySQL connector. If that connector is unavailable, the same query falls back to `data/customer_behavior_cleaned.csv` so the dashboard can still open.

### Manual Get Data path

1. **Home > Get data > MySQL database**.
2. Server: `localhost`
3. Database: `customer_behavior`
4. Select the `customer` table.
5. Load the table and rename it to `customer` if Power BI uses a different label.
6. Confirm these measures exist:

```DAX
Number of Customers = COUNTROWS('customer')
Average Purchase Amount = AVERAGE('customer'[purchase_amount])
Average Review Rating = AVERAGE('customer'[review_rating])
Total Revenue = SUM('customer'[purchase_amount])
Total Sales = COUNTROWS('customer')
```

## Canvas and layout

- Page size: **1500 x 820**
- Header: `Customer Behavior Dashboard`
- Left slicers: Subscription Status, Gender, Category, Shipping Type
- KPI cards: Number of Customers, Average Purchase Amount, Average Review Rating
- Charts: subscription donut, category revenue and sales, age-group revenue and sales

Slicers cross-filter every KPI and chart on the page.

## Save the PBIX

1. Confirm the cards show 3,900 customers, $59.76 average purchase amount, and 3.75 average review rating.
2. Click a slicer value and confirm the other visuals update.
3. Choose **File > Save as**.
4. Save `powerbi/customer_behavior_dashboard.pbix`.
