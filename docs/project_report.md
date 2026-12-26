# Retail Customer Behavior and Shopping Trends

**CHITRANG**  
angrypicnic99@gmail.com

## Problem

A raw retail extract does not show where revenue comes from or which customer groups deserve attention. The source file had 3,900 purchase records and 18 columns. `Review Rating` had 37 missing values. `discount_applied` and `promo_code_used` repeated the same flag on every row. Age and purchase frequency were stored in a form that was hard to compare across groups.

Without a cleaned table, a MySQL warehouse, and a dashboard, I could not answer the questions that matter for this business:

- Which categories and age groups drive revenue?
- Do subscribers spend more than non-subscribers?
- How do discounts and shipping relate to order value?
- Which customers are already loyal, and where should retention offers go?

## What I solved

I turned the extract into a decision-ready analysis. After cleaning, loading, querying, and building the dashboard, the results are:

- 3,900 customers and $233,081 in revenue
- Average purchase amount $59.76 and average review rating 3.75
- Clothing and Accessories produce most of the revenue
- Subscription status does not raise the average basket
- Male customers account for $157,890 of revenue
- 3,116 of the 3,900 customers are already loyal

Those findings are specific enough to guide assortment, discount, subscription, and retention decisions.

## How I solved it

1. I cleaned the data in Python. I filled missing review ratings with the median rating of the same category, standardized the column names, created `age_group` and `purchase_frequency_days`, and dropped the redundant promo-code field.
2. I loaded the cleaned table into MySQL as `customer_behavior.customer`.
3. I wrote and ran ten SQL queries for revenue, discounts, ratings, shipping, subscription, loyalty, and age.
4. I built an interactive Power BI dashboard from the same MySQL table, with KPI cards, category and age-group charts, and slicers for subscription, gender, category, and shipping type.

![Customer Behavior Dashboard](images/dashboard.png)

![Power BI dashboard](images/dashboard_powerbi.png)

## Data preparation

The raw file is `data/customer_shopping_behavior.csv`. It has 3,900 rows and 18 columns. I filled the 37 missing review ratings with the median rating of the same product category, and no nulls remained.

I converted the column names to snake_case and stored purchase amount as `purchase_amount`. I added:

- `age_group`, from quartile bins labeled Young Adult, Adult, Middle-Aged, and Senior
- `purchase_frequency_days`, mapping Weekly=7, Fortnightly=14, Bi-Weekly=14, Monthly=30, Quarterly=90, Every 3 Months=90, and Annually=365

`discount_applied` and `promo_code_used` matched on every row, so I dropped `promo_code_used`. The cleaned file is `data/customer_behavior_cleaned.csv`, with 3,900 rows and zero nulls.

## MySQL

I load the cleaned CSV into MySQL with SQLAlchemy and PyMySQL. The login comes from `.env`. The loader creates `customer_behavior` if needed, replaces `customer`, and checks that 3,900 rows landed in the table.

All ten business questions run as MySQL SQL against that table. The dashboard reads the same table. The queries are in `sql/business_queries.sql`, and the recorded results are in `docs/sql_results_summary.md`.

## Headline metrics

| Metric | Value |
| --- | ---: |
| Customers | 3,900 |
| Total revenue | $233,081 |
| Average purchase amount | $59.76 |
| Average review rating | 3.75 |
| Subscriber share | 27% |
| Non-subscriber share | 73% |

## Findings

**Gender.** Male customers generated $157,890. Female customers generated $75,191. Male customers account for about 68% of revenue.

![Revenue by gender](images/revenue_by_gender.png)

**Category.** Clothing leads with $104,264 and 1,737 sales. Accessories follow with $74,200 and 1,240 sales. Footwear produced $36,093 from 599 sales. Outerwear produced $18,524 from 324 sales. Outerwear contains only Jacket and Coat in this extract.

![Revenue by category](images/revenue_by_category.png)

![Sales by category](images/sales_by_category.png)

**Age.** Young Adults lead revenue at $62,143, then Middle-Aged at $59,197, Adult at $55,978, and Senior at $55,763. Average order value stays close to $60 in every age group.

![Revenue by age group](images/revenue_by_age_group.png)

![Sales by age group](images/sales_by_age_group.png)

**Subscription.** Non-subscribers are 2,847 customers and $170,436 in revenue. Subscribers are 1,053 customers and $62,645. Average spend is $59.87 for non-subscribers and $59.49 for subscribers. Subscription status does not raise basket size in this file.

![Subscription mix](images/subscription_donut.png)

**Discounts.** 839 customers used a discount and still spent at least the $59.76 average. Those orders average $79.79 and total $66,942. Hats have a 50.00% discount rate, the highest among products.

![Discount rates](images/discount_rates.png)

**Shipping.** Express orders average $60.48. Standard orders average $58.46.

![Shipping averages](images/shipping_average.png)

**Loyalty.** 3,116 customers are Loyal (`previous_purchases > 10`), 701 are Returning, and 83 are New. Repeat buyers with more than five previous purchases are mostly non-subscribers: 2,518 versus 958 subscribers.

![Customer segments](images/customer_segments.png)

**Ratings.** Gloves have the highest average rating at 3.86, followed by Sandals at 3.84 and Boots at 3.82.

## Recommendations

1. Protect Clothing and Accessories assortment. Together they produce $178,464, more than three quarters of revenue.
2. Treat discounts as a conversion tool with a floor. High-spend discounted orders already exist; keep markdowns from spreading to full-price buyers who would have paid anyway.
3. Do not judge the subscription program on basket size. Subscriber and non-subscriber averages are nearly equal. Measure retention, purchase frequency, and repeat rate instead.
4. Keep Express as a paid convenience option. Express baskets are slightly larger than Standard, and volume is already close to Standard.
5. Build retention offers around the Loyal base. Nearly 80% of customers already have more than ten previous purchases.
6. Use Young Adult and Middle-Aged revenue leadership in campaign timing, while keeping creative relevant to Adult and Senior buyers whose average spend is only slightly lower.
7. Review Hat, Sneakers, Coat, Sweater, and Pants discount depth. Each of those products is discounted on roughly half of purchases.

## Limits

Each row is one purchase record, not a full customer lifetime ledger. Outerwear has only two products. Ratings cluster tightly, so small rank changes should not drive assortment cuts on their own.

## Presentation

The 18-slide deck is on Gamma: [Customer Shopping Behavior Analysis](https://gamma.app/docs/Customer-Shopping-Behavior-Analysis-p9psjvolo5milih)
