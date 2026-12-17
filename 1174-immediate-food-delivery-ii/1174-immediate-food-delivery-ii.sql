# Write your MySQL query statement below
with A as (
    select customer_id, lag(customer_id) over (partition by customer_id order by order_date) as beforeTime, order_date, customer_pref_delivery_date as pref from Delivery
)
select round(avg(case when order_date = pref then 1 else 0 end) * 100, 2) as immediate_percentage from A where beforeTime is null;