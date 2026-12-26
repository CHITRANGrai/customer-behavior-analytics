# Gamma Slide Outline

**CHITRANG**  
angrypicnic99@gmail.com  
**Deck title:** Customer Shopping Behavior Analysis

I use the figures below exactly as they came out of my MySQL queries and dashboard.

## Slide 1 — Title

- Title: Customer Shopping Behavior Analysis
- Subtitle: Uncovering insights from 3,900 purchases to guide strategic business decisions
- Presenter: CHITRANG
- Contact: angrypicnic99@gmail.com

## Slide 2 — Project overview

- 3,900 cleaned purchase records
- Pipeline: Python cleaning, MySQL warehouse, SQL analysis, Power BI dashboard
- Headline metrics: $233,081 revenue, $59.76 average purchase, 3.75 average rating
- Decision focus: category mix, subscription value, discount quality, and loyalty

## Slide 3 — Data cleaning and feature engineering

- 37 missing review ratings imputed with the category median
- Column names standardized to snake_case; purchase amount stored as `purchase_amount`
- `age_group` created with quartile bins: Young Adult, Adult, Middle-Aged, Senior
- `purchase_frequency_days` mapped from Weekly through Annually
- `promo_code_used` dropped because it matched `discount_applied` on every row
- Output: `data/customer_behavior_cleaned.csv` with 3,900 rows and zero nulls

## Slide 4 — MySQL architecture

- Database: `customer_behavior`
- Table: `customer`
- Load path: cleaned CSV -> SQLAlchemy/PyMySQL -> MySQL 8
- Credentials stored in `.env`, not in code
- Load check: 3,900 rows
- Dashboard and SQL read the same table

## Slide 5 — Top SQL insights

- Male revenue $157,890 vs female revenue $75,191
- Clothing $104,264 and Accessories $74,200 lead category revenue
- Young Adults lead age-group revenue at $62,143
- Express average order $60.48 vs Standard $58.46
- Gloves lead average rating at 3.86
- 839 discounted orders still met or beat the $59.76 average and totaled $66,942

## Slide 6 — Dashboard walkthrough

- Canvas: 1500 x 820
- KPI cards: 3,900 customers, $59.76 average purchase, 3.75 average rating
- Donut: 27% subscribed, 73% not subscribed
- Column charts: revenue and sales by category
- Bar charts: revenue and sales by age group

## Slide 7 — Slicer and segment takeaways

- Slicers: Subscription Status, Gender, Category, Shipping Type
- Non-subscribers: 2,847 customers, $170,436 revenue, $59.87 average spend
- Subscribers: 1,053 customers, $62,645 revenue, $59.49 average spend
- Loyal customers: 3,116; Returning: 701; New: 83
- Repeat buyers with more than five previous purchases: 2,518 non-subscribers and 958 subscribers

## Slide 8 — Recommendations

- Defend Clothing and Accessories availability
- Keep discounts, but protect full-price demand
- Judge subscriptions on retention and frequency, not basket size
- Keep Express as a convenience tier
- Aim retention offers at the Loyal majority
- Review discount depth on Hat, Sneakers, Coat, Sweater, and Pants

## Slide 9 — Next steps

- Track subscription conversion against repeat-purchase rate
- Add a monthly refresh from MySQL into Power BI
- Test a high-value discount rule for orders already above the average basket
- Expand Outerwear analysis if more products are added later
- Rebuild the Gamma deck from `docs/gamma_import_prompt.txt`
