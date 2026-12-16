# Write your MySQL query statement below
with Recipt as (
    select p.product_id, price, units, price*units as Val
    from Prices p left join UnitsSold u on p.product_id = u.product_id AND u.purchase_date BETWEEN p.start_date AND p.end_date
)
select product_id, coalesce(round(sum(Val)/sum(units), 2), 0) as average_price from Recipt group by product_id;