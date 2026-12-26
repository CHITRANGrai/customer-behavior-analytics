# Retail Customer Behavior and Shopping Trends

**Author:** CHITRANG  
**Contact:** angrypicnic99@gmail.com  
**Dataset:** 3,900 cleaned purchase records  
**Warehouse:** MySQL 8.0.46, database `customer_behavior`, table `customer`

## Purpose

This project measures who buys, what they buy, and how subscription, discount, shipping, and age patterns show up in revenue. The workflow inspects the raw extract, cleans it in Python, loads it into MySQL, answers ten business questions in SQL, and presents the same metrics on an interactive Power BI dashboard.

## Data preparation

The raw file contains 3,900 rows and 18 columns. `Review Rating` had 37 missing values. Those values were filled with the median rating of the same product category, after which no nulls remained.

Column names were converted to snake_case, and purchase amount was stored as `purchase_amount`. Two fields were added:

- `age_group`, from quartile bins labeled Young Adult, Adult, Middle-Aged, and Senior
- `purchase_frequency_days`, mapping Weekly=7, Fortnightly=14, Bi-Weekly=14, Monthly=30, Quarterly=90, Every 3 Months=90, and Annually=365

`discount_applied` and `promo_code_used` matched on every row, so `promo_code_used` was dropped as a duplicate signal.

## MySQL architecture

Python loads the cleaned CSV into MySQL with SQLAlchemy and PyMySQL. Credentials come from `.env`. The loader creates `customer_behavior` if needed and replaces `customer` on each run, then asserts that 3,900 rows landed in the table.

All business questions run as MySQL 8 SQL against that table. Power BI reads the same table for the dashboard.

## Headline metrics

| Metric | Value |
| --- | --- |
| Customers | 3,900 |
| Total revenue | $233,081 |
| Average purchase amount | $59.76 |
| Average review rating | 3.75 |
| Subscriber share | 27% |
| Non-subscriber share | 73% |

## Findings

**Gender.** Male customers generated $157,890. Female customers generated $75,191. The male share is about 68% of revenue.

**Category.** Clothing leads with $104,264 and 1,737 sales. Accessories follow with $74,200 and 1,240 sales. Footwear produced $36,093 from 599 sales. Outerwear produced $18,524 from 324 sales. Outerwear contains only Jacket and Coat in this extract.

**Age.** Young Adults lead revenue at $62,143, then Middle-Aged at $59,197, Adult at $55,978, and Senior at $55,763. Average order value stays close to $60 in every age group.

**Subscription.** Non-subscribers are 2,847 customers and $170,436 in revenue. Subscribers are 1,053 customers and $62,645. Average spend is $59.87 for non-subscribers and $59.49 for subscribers. Subscription status does not raise basket size in this file.

**Discounts.** 839 customers used a discount and still spent at least the $59.76 average. Those orders average $79.79 and total $66,942. Hats have a 50.00% discount rate, the highest among products.

**Shipping.** Express orders average $60.48. Standard orders average $58.46.

**Loyalty.** 3,116 customers are Loyal (`previous_purchases > 10`), 701 are Returning, and 83 are New. Repeat buyers with more than five previous purchases are mostly non-subscribers: 2,518 versus 958 subscribers.

**Ratings.** Gloves have the highest average rating at 3.86, followed by Sandals at 3.84 and Boots at 3.82.

## Recommendations

1. Protect Clothing and Accessories assortment. Together they produce $178,464, more than three quarters of revenue.
2. Treat discounts as a conversion tool with a floor. High-spend discounted orders already exist; keep markdowns from spreading to full-price buyers who would have paid anyway.
3. Do not judge the subscription program on basket size. Subscriber and non-subscriber averages are nearly equal. Measure retention, purchase frequency, and repeat rate instead.
4. Keep Express as a paid convenience option. Express baskets are slightly larger than Standard, and volume is already close to Standard.
5. Build retention offers around the Loyal base. Nearly 80% of customers already have more than ten previous purchases.
6. Use Young Adult and Middle-Aged revenue leadership in campaign timing, while keeping creative relevant to Adult and Senior buyers whose average spend is only slightly lower.
7. Review Hat, Sneakers, Coat, Sweater, and Pants discount depth. Each of those products is discounted on roughly half of purchases.

## Dashboard

The Power BI page is a 1500 x 820 canvas with a centered header, four slicers, three KPI cards, a subscription donut, category column charts, and age-group bar charts. Slicers cross-filter the page. Connection steps are in `powerbi/dashboard_build_guide.md`.

## Limits

Each row is one purchase record, not a full customer lifetime ledger. Outerwear has only two products. Ratings cluster tightly, so small rank changes should not drive assortment cuts on their own.
