# Gamma Slide Outline

**CHITRANG**  
angrypicnic99@gmail.com  
**Deck title:** Customer Shopping Behavior Analysis  
**Live deck:** https://gamma.app/docs/Customer-Shopping-Behavior-Analysis-p9psjvolo5milih

I use the figures below exactly as they came out of my MySQL queries and dashboard.

## Slide 1 — Title

- Title: Customer Shopping Behavior Analysis
- Presenter: CHITRANG
- 3,900 purchases, $233,081 revenue, $59.76 average purchase, 3.75 average rating
- MySQL `customer_behavior` · Power BI

## Slide 2 — Problem statement

- A raw extract does not show where revenue comes from
- Which categories and age groups drive revenue?
- Do subscribers spend more?
- How do discounts and shipping relate to order value?
- Which customers are already loyal?
- The dataset covers 3,900 purchases across 18 columns

## Slide 3 — Dataset at a glance

- 3,900 rows
- 18 columns
- 37 missing review ratings
- `promo_code_used` matched `discount_applied` on every row

## Slide 4 — Cleaning the data

- Category-median imputation for the 37 missing ratings
- Column names converted to snake_case
- `purchase_amount` standardized
- `age_group` quartiles: Young Adult, Adult, Middle-Aged, Senior
- `purchase_frequency_days` calculated; `promo_code_used` dropped
- 3,900 rows, zero nulls

## Slide 5 — Loading into MySQL

- Database: `customer_behavior`
- Table: `customer`
- Rows loaded: 3,900
- Ten SQL queries power the analysis
- The Power BI dashboard reads the same table

## Slide 6 — Category findings

- Clothing: $104,264 and 1,737 sales
- Accessories: $74,200 and 1,240 sales
- Footwear: $36,093 and 599 sales
- Outerwear: $18,524 and 324 sales
- Clothing and Accessories together: $178,464

## Slide 7 — Top products by purchases

- Clothing: Blouse 171, Pants 171, Shirt 169
- Accessories: Jewelry 171, Sunglasses 161, Belt 161
- Footwear: Sandals 160, Shoes 150, Sneakers 145
- Outerwear: Jacket 163, Coat 161
- Outerwear has only Jacket and Coat

## Slide 8 — Revenue by gender

- Male: $157,890, about 68%
- Female: $75,191, about 32%
- Male revenue is higher

## Slide 9 — Age groups

- Young Adult: 1,028 customers, $62,143 revenue, $60.45 average
- Middle-Aged: 986 customers, $59,197 revenue, $60.04 average
- Adult: 942 customers, $55,978 revenue, $59.42 average
- Senior: 944 customers, $55,763 revenue, $59.07 average
- Gap from Young Adult to Senior: $6,380
- Category mix matters more than age mix

## Slide 10 — Shipping

- Express: $60.48 average from 646 orders
- Standard: $58.46 average from 654 orders
- Difference: $2.02

## Slide 11 — Top ratings

- Gloves 3.86 from 140 purchases
- Sandals 3.84 from 160 purchases
- Boots 3.82 from 144 purchases
- Hat 3.80 from 154 purchases
- Skirt 3.78 from 158 purchases
- Rating spread is narrow

## Slide 12 — Subscription

- Subscribers: 1,053 (27%), $59.49 average, $62,645 revenue
- Non-subscribers: 2,847 (73%), $59.87 average, $170,436 revenue
- Subscription does not raise basket size

## Slide 13 — Loyalty segments

- New: 83, `previous_purchases = 1`
- Returning: 701, `previous_purchases` 2 to 10
- Loyal: 3,116, `previous_purchases > 10`
- Loyal customers are 79.9% of the file
- Repeat buyers with `previous_purchases > 5`: 2,518 non-subscribers averaging $59.76 ($150,465 revenue); 958 subscribers averaging $59.42 ($56,924 revenue)

## Slide 14 — Discounts and order value

- Highest discount rates: Hat 50.00%, Sneakers 49.66%, Coat 49.07%, Sweater 48.17%, Pants 47.37%
- 1,677 purchases used a discount
- 2,223 did not
- 839 discounted purchases at or above the $59.76 average: $79.79 average, $66,942 total

## Slide 15 — Power BI dashboard

- Canvas 1500 x 820
- KPI cards, subscription donut, category and age-group charts
- Slicers: Subscription Status, Gender, Category, Shipping Type

## Slide 16 — Six recommendations

1. Protect Clothing and Accessories: $104,264 and $74,200 in revenue
2. Review discount depth on Hat, Sneakers, Coat, Sweater, and Pants. Hat is highest at 50.00%
3. Judge subscriptions on retention, not basket size: $59.49 vs $59.87 average
4. Keep Express as a convenience tier: $60.48 vs $58.46 for Standard
5. Focus retention on the Loyal majority: 3,116 Loyal customers
6. Keep campaigns relevant to all four age groups

## Slide 17 — Next steps and limits

- Monthly MySQL refresh into Power BI
- Subscription conversion tracking
- High-value discount test
- Limits: each row is one purchase; Outerwear has only Jacket and Coat; ratings cluster tightly

## Slide 18 — Thank you

- CHITRANG
- Data Analyst
- angrypicnic99@gmail.com
