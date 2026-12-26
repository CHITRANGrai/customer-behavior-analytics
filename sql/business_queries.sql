-- Customer behavior business analysis
-- Engine: MySQL 8
-- Schema: customer_behavior.customer
-- Author: CHITRANG

USE customer_behavior;

-- 1. Total revenue by gender
SELECT
    gender,
    SUM(purchase_amount) AS total_revenue
FROM customer
GROUP BY gender
ORDER BY total_revenue DESC;

-- 2. Customers who used a discount and spent at least the overall average
SELECT
    customer_id,
    gender,
    item_purchased,
    category,
    purchase_amount,
    discount_applied
FROM customer
WHERE discount_applied = 'Yes'
  AND purchase_amount >= (SELECT AVG(purchase_amount) FROM customer)
ORDER BY purchase_amount DESC, customer_id;

-- 3. Top 5 products by average review rating
SELECT
    item_purchased,
    ROUND(AVG(review_rating), 2) AS avg_review_rating,
    COUNT(*) AS purchase_count
FROM customer
GROUP BY item_purchased
ORDER BY avg_review_rating DESC, purchase_count DESC
LIMIT 5;

-- 4. Average purchase amount for Standard vs Express shipping
SELECT
    shipping_type,
    ROUND(AVG(purchase_amount), 2) AS avg_purchase_amount,
    COUNT(*) AS purchase_count
FROM customer
WHERE shipping_type IN ('Standard', 'Express')
GROUP BY shipping_type
ORDER BY shipping_type;

-- 5. Subscribers vs non-subscribers
SELECT
    subscription_status,
    COUNT(*) AS customer_count,
    ROUND(AVG(purchase_amount), 2) AS avg_spend,
    SUM(purchase_amount) AS total_revenue
FROM customer
GROUP BY subscription_status
ORDER BY subscription_status;

-- 6. Top 5 products by discount rate
SELECT
    item_purchased,
    COUNT(*) AS purchase_count,
    SUM(CASE WHEN discount_applied = 'Yes' THEN 1 ELSE 0 END) AS discounted_purchases,
    ROUND(
        100 * SUM(CASE WHEN discount_applied = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS discount_rate_pct
FROM customer
GROUP BY item_purchased
ORDER BY discount_rate_pct DESC, purchase_count DESC
LIMIT 5;

-- 7. Customer segments based on previous purchases
WITH segmented AS (
    SELECT
        customer_id,
        previous_purchases,
        CASE
            WHEN previous_purchases = 1 THEN 'New'
            WHEN previous_purchases BETWEEN 2 AND 10 THEN 'Returning'
            WHEN previous_purchases > 10 THEN 'Loyal'
            ELSE 'Other'
        END AS customer_segment
    FROM customer
)
SELECT
    customer_segment,
    COUNT(*) AS customer_count,
    ROUND(AVG(previous_purchases), 2) AS avg_previous_purchases
FROM segmented
GROUP BY customer_segment
ORDER BY
    CASE customer_segment
        WHEN 'New' THEN 1
        WHEN 'Returning' THEN 2
        WHEN 'Loyal' THEN 3
        ELSE 4
    END;

-- 8. Top 3 most purchased products in each category
WITH product_ranks AS (
    SELECT
        category,
        item_purchased,
        COUNT(customer_id) AS purchase_count,
        ROW_NUMBER() OVER (
            PARTITION BY category
            ORDER BY COUNT(customer_id) DESC
        ) AS product_rank
    FROM customer
    GROUP BY category, item_purchased
)
SELECT
    category,
    item_purchased,
    purchase_count,
    product_rank
FROM product_ranks
WHERE product_rank <= 3
ORDER BY category, product_rank;

-- 9. Repeat buyers (previous_purchases > 5) by subscription status
SELECT
    subscription_status,
    COUNT(*) AS repeat_buyer_count,
    ROUND(AVG(purchase_amount), 2) AS avg_purchase_amount,
    SUM(purchase_amount) AS total_revenue
FROM customer
WHERE previous_purchases > 5
GROUP BY subscription_status
ORDER BY subscription_status;

-- 10. Total revenue by age group, highest first
SELECT
    age_group,
    COUNT(*) AS customer_count,
    SUM(purchase_amount) AS total_revenue,
    ROUND(AVG(purchase_amount), 2) AS avg_purchase_amount
FROM customer
GROUP BY age_group
ORDER BY total_revenue DESC;
