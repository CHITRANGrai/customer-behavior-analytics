# Customer Shopping Behavior Analysis

**CHITRANG**  
angrypicnic99@gmail.com

I built this project because a raw retail extract does not tell a business where revenue actually comes from. The file had 3,900 purchase records, 18 columns, and 37 missing review ratings. Discount and promo flags repeated the same information. Age and purchase frequency were stored in a form that was hard to compare. Without cleaning, a warehouse table, and a dashboard, I could not answer the questions that matter: which categories and age groups drive revenue, whether subscribers spend more, how discounts and shipping relate to order value, and which customers are already loyal.

The problem I solved is turning that messy extract into a decision-ready analysis. After the work, the business can see that Clothing and Accessories produce most of the $233,081 revenue, that subscription status does not raise the average basket, that male customers account for $157,890 of revenue, and that 3,116 of the 3,900 customers are already loyal. Those findings are specific enough to guide assortment, discount, subscription, and retention decisions.

I solved it in four steps. First, I cleaned the data in Python: I filled missing review ratings with the median rating of the same category, standardized the column names, created `age_group` and `purchase_frequency_days`, and dropped the redundant promo-code field. Second, I loaded the cleaned table into MySQL as `customer_behavior.customer`. Third, I wrote and ran ten SQL queries for revenue, discounts, ratings, shipping, subscription, loyalty, and age. Fourth, I built an interactive Power BI dashboard from the same MySQL table, with KPI cards, category and age-group charts, and slicers for subscription, gender, category, and shipping type. The result is one pipeline from raw CSV to verified numbers and a dashboard I can filter and explain.

## Dataset

I used the Customer Shopping Trends dataset: [https://www.kaggle.com/datasets/iamsouravbanerjee/customer-shopping-trends-dataset](https://www.kaggle.com/datasets/iamsouravbanerjee/customer-shopping-trends-dataset)

The raw copy in this repository is [`data/customer_shopping_behavior.csv`](data/customer_shopping_behavior.csv).

![Customer Behavior Dashboard](docs/images/dashboard.png)

![Power BI Customer Behavior Dashboard](docs/images/dashboard_powerbi.png)

## What the data shows

| Metric | Value |
| --- | ---: |
| Customers | 3,900 |
| Total revenue | $233,081 |
| Average purchase amount | $59.76 |
| Average review rating | 3.75 |
| Subscribers | 1,053 (27%) |
| Non-subscribers | 2,847 (73%) |

Clothing and Accessories carry most of the revenue. Subscription status does not raise the average basket. Male customers account for $157,890 of revenue, and female customers account for $75,191.

## Dashboard

The Power BI page is a 1500 x 820 canvas. The left side holds the slicers for Subscription Status, Gender, Category, and Shipping Type. The KPI cards show customer count, average purchase amount, and average review rating. The rest of the page shows subscription mix, category revenue and sales, and age-group revenue and sales. Every slicer cross-filters the page.

Open `powerbi/customer_behavior_dashboard.pbix` in Power BI Desktop to use the slicers. My connection notes are in `powerbi/dashboard_build_guide.md`.

![Power BI dashboard window](docs/images/dashboard_powerbi.png)

![Dashboard layout](docs/images/dashboard.png)

## Visualizations

### Subscription mix

![Subscription status donut](docs/images/subscription_donut.png)

73% of customers are not subscribed. The subscribed group is 27% of the file.

### Category performance

![Revenue by category](docs/images/revenue_by_category.png)

![Sales by category](docs/images/sales_by_category.png)

| Category | Revenue | Sales |
| --- | ---: | ---: |
| Clothing | $104,264 | 1,737 |
| Accessories | $74,200 | 1,240 |
| Footwear | $36,093 | 599 |
| Outerwear | $18,524 | 324 |

### Age group performance

![Revenue by age group](docs/images/revenue_by_age_group.png)

![Sales by age group](docs/images/sales_by_age_group.png)

Young Adults lead revenue at $62,143. Middle-Aged customers follow at $59,197, then Adults at $55,978 and Seniors at $55,763.

### Gender, shipping, loyalty, and discounts

![Revenue by gender](docs/images/revenue_by_gender.png)

![Average purchase amount by shipping type](docs/images/shipping_average.png)

![Customers by segment](docs/images/customer_segments.png)

![Top products by discount rate](docs/images/discount_rates.png)

Express orders average $60.48 and Standard orders average $58.46. Loyal customers, with more than 10 previous purchases, are 3,116 of the 3,900 records. Hats have the highest discount rate at 50.00%.

## Python and SQL windows

I clean the extract in Python, then answer the business questions in MySQL.

![Python cleaning script](docs/images/python_window.png)

![Python analysis notebook](docs/images/python_notebook.png)

![SQL business queries](docs/images/sql_window.png)

## How I prepared the data

The raw file is `data/customer_shopping_behavior.csv`, taken from the [Customer Shopping Trends dataset](https://www.kaggle.com/datasets/iamsouravbanerjee/customer-shopping-trends-dataset). I filled 37 missing review ratings with the median rating of the same category, renamed the columns to snake_case, and stored purchase amount as `purchase_amount`.

I added:

- `age_group` from quartile bins: Young Adult, Adult, Middle-Aged, Senior
- `purchase_frequency_days` from Weekly=7 through Annually=365

`discount_applied` and `promo_code_used` matched on every row, so I dropped `promo_code_used`. The cleaned file is `data/customer_behavior_cleaned.csv`.

## How I loaded MySQL and ran the analysis

I load the cleaned file into `customer_behavior.customer` with `scripts/load_to_mysql.py`. The database login stays in `.env`, which is not committed.

The ten business questions are in `sql/business_queries.sql`. My query results are in `docs/sql_results_summary.md`, and the written report is in [`docs/project_report.md`](docs/project_report.md).

![SQL window with queries 1 and 2](docs/images/sql_window_queries_1.png)

![SQL window with queries 3 and 4](docs/images/sql_window_queries_2.png)

![SQL window with queries 4 and 5](docs/images/sql_window_query_5.png)

![SQL window with queries 6 and 7](docs/images/sql_window_queries_3.png)

![SQL window with queries 8 and 9](docs/images/sql_window_queries_4.png)

![SQL window with query 10](docs/images/sql_window_queries_5.png)

## Run the project

```powershell
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set the local MySQL password:

```
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DATABASE=customer_behavior
MYSQL_USER=root
MYSQL_PASSWORD=
```

```powershell
python scripts/clean_data.py
python scripts/verify_cleaned_data.py
python scripts/load_to_mysql.py
python scripts/run_business_queries.py
```

Then open `powerbi/customer_behavior_dashboard.pbip` or `powerbi/customer_behavior_dashboard.pbix`.

The step-by-step checklist is in `docs/pipeline_checklist.md`.

## Project report

The written report is [`docs/project_report.md`](docs/project_report.md). It covers the problem, what I solved, how I solved it, the MySQL findings, and the recommendations.

## Presentation

The 18-slide deck is on Gamma: [Customer Shopping Behavior Analysis](https://gamma.app/docs/Customer-Shopping-Behavior-Analysis-p9psjvolo5milih)

The deck explains the problem, the cleaned dataset, the MySQL load, category and product findings, gender, age, shipping, ratings, subscription, loyalty, discounts, the Power BI dashboard, six recommendations, and next steps. Anyone with the link can view it.

1. Title and KPIs: 3,900 purchases, $233,081 revenue, $59.76 average purchase, 3.75 average rating
2. Problem statement
3. Dataset at a glance
4. Cleaning the data
5. Loading into MySQL
6. Category revenue
7. Top products by purchases
8. Revenue by gender
9. Age groups
10. Shipping
11. Top ratings
12. Subscription and basket size
13. Loyalty segments
14. Discounts and order value
15. Power BI dashboard
16. Six recommendations from the data
17. Next steps and limits
18. Thank you

![Presentation revenue by category](docs/images/presentation/category_revenue.png)

![Presentation revenue by gender](docs/images/presentation/gender_revenue.png)

![Presentation loyalty segments](docs/images/presentation/loyalty_segments.png)

The outline and import prompt are in `docs/gamma_slides_outline.md` and `docs/gamma_import_prompt.txt`.

## Repository

GitHub: https://github.com/CHITRANGrai/customer-behavior-analytics

Project report: [`docs/project_report.md`](docs/project_report.md)

Presentation: [Customer Shopping Behavior Analysis](https://gamma.app/docs/Customer-Shopping-Behavior-Analysis-p9psjvolo5milih)
