# Write your MySQL query statement below
with A as (
    select visited_on, sum(amount) as amount
    from Customer
    group by visited_on
    order by visited_on asc
)
select visited_on, 
sum(amount) over(order by visited_on RANGE BETWEEN INTERVAL 6 DAY PRECEDING AND CURRENT ROW) as amount,
round(avg(amount) OVER(order by visited_on RANGE BETWEEN INTERVAL 6 DAY PRECEDING AND CURRENT ROW), 2) as average_amount
from A
limit 10000 offset 6;