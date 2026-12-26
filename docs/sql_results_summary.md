# SQL Results Summary

**Author:** CHITRANG  
**Contact:** angrypicnic99@gmail.com  
**Engine:** MySQL 8.0.46  
**Database:** `customer_behavior`  
**Table:** `customer`  
**Rows loaded:** 3,900

All figures below were produced by running `sql/business_queries.sql` against the loaded MySQL table. `scripts/run_business_queries.py` re-executes those ten queries and checks the headline counts, revenue totals, ratings, shipping averages, segments, and repeat-buyer totals.

## Snapshot

| Metric | Value |
| --- | --- |
| Customers / purchases | 3,900 |
| Total revenue | $233,081 |
| Average purchase amount | $59.76 |
| Average review rating | 3.75 |
| Subscribers | 1,053 (27%) |
| Non-subscribers | 2,847 (73%) |

## 1. Total revenue by gender

| Gender | Total revenue |
| --- | ---: |
| Male | $157,890 |
| Female | $75,191 |

Male customers account for $157,890 of revenue, about 68% of the $233,081 total. Female customers account for $75,191.

## 2. Discounted purchases at or above the average order value

839 customers used a discount and still spent at least the overall average purchase amount of $59.76. Those orders average $79.79 and contribute $66,942 in revenue.

Discounting is common: 1,677 purchases used a discount and 2,223 did not. High-value discounted orders are a distinct group from routine markdowns.

## 3. Top 5 products by average review rating

| Product | Average rating | Purchases |
| --- | ---: | ---: |
| Gloves | 3.86 | 140 |
| Sandals | 3.84 | 160 |
| Boots | 3.82 | 144 |
| Hat | 3.80 | 154 |
| Skirt | 3.78 | 158 |

The rating spread among leading products is narrow. Gloves lead at 3.86, only 0.08 points above Skirt.

## 4. Standard vs Express shipping

| Shipping type | Average purchase amount | Purchases |
| --- | ---: | ---: |
| Express | $60.48 | 646 |
| Standard | $58.46 | 654 |

Express orders average $2.02 more than Standard orders. Volume is nearly even.

## 5. Subscribers vs non-subscribers

| Subscription status | Customers | Average spend | Total revenue |
| --- | ---: | ---: | ---: |
| No | 2,847 | $59.87 | $170,436 |
| Yes | 1,053 | $59.49 | $62,645 |

Average spend is almost identical. Non-subscribers generate more revenue because they make up 73% of the customer base.

## 6. Top 5 products by discount rate

| Product | Purchases | Discounted purchases | Discount rate |
| --- | ---: | ---: | ---: |
| Hat | 154 | 77 | 50.00% |
| Sneakers | 145 | 72 | 49.66% |
| Coat | 161 | 79 | 49.07% |
| Sweater | 164 | 79 | 48.17% |
| Pants | 171 | 81 | 47.37% |

Hats are discounted on half of all purchases. The next four products sit between 47% and 50%.

## 7. Customer segments

| Segment | Rule | Customers | Average previous purchases |
| --- | --- | ---: | ---: |
| New | `previous_purchases = 1` | 83 | 1.00 |
| Returning | `previous_purchases` between 2 and 10 | 701 | 5.81 |
| Loyal | `previous_purchases > 10` | 3,116 | 30.40 |

Loyal customers are 79.9% of the file. Acquisition volume is small relative to the existing repeat base.

## 8. Top products by category

| Category | Rank | Product | Purchases |
| --- | ---: | --- | ---: |
| Accessories | 1 | Jewelry | 171 |
| Accessories | 2 | Sunglasses | 161 |
| Accessories | 3 | Belt | 161 |
| Clothing | 1 | Blouse | 171 |
| Clothing | 2 | Pants | 171 |
| Clothing | 3 | Shirt | 169 |
| Footwear | 1 | Sandals | 160 |
| Footwear | 2 | Shoes | 150 |
| Footwear | 3 | Sneakers | 145 |
| Outerwear | 1 | Jacket | 163 |
| Outerwear | 2 | Coat | 161 |

Outerwear contains only two products in this extract, so the category returns two ranked items rather than three.

Category totals:

| Category | Revenue | Sales |
| --- | ---: | ---: |
| Clothing | $104,264 | 1,737 |
| Accessories | $74,200 | 1,240 |
| Footwear | $36,093 | 599 |
| Outerwear | $18,524 | 324 |

## 9. Repeat buyers by subscription status

Repeat buyers are customers with `previous_purchases > 5`.

| Subscription status | Repeat buyers | Average purchase amount | Total revenue |
| --- | ---: | ---: | ---: |
| No | 2,518 | $59.76 | $150,465 |
| Yes | 958 | $59.42 | $56,924 |

Most repeat buyers are not subscribers. Subscription status does not lift average order value in this extract.

## 10. Total revenue by age group

| Age group | Customers | Total revenue | Average purchase amount |
| --- | ---: | ---: | ---: |
| Young Adult | 1,028 | $62,143 | $60.45 |
| Middle-Aged | 986 | $59,197 | $60.04 |
| Adult | 942 | $55,978 | $59.42 |
| Senior | 944 | $55,763 | $59.07 |

Young Adults lead revenue at $62,143. The gap from Young Adult to Senior is $6,380, so age mix matters less than category mix.

## Query notes

- Queries use MySQL syntax only: `LIMIT`, `ROW_NUMBER()`, CTEs, and `CASE`.
- Average ratings and shipping averages are rounded with `ROUND(..., 2)`.
- The high-value discount query uses a scalar subquery for the overall average purchase amount.
