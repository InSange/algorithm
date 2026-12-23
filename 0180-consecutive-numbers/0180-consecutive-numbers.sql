# Write your MySQL query statement below
select num as ConsecutiveNums
from (
    select num, LAG(num, 1) over(order by id) as prev, LEAD(num, 1) over(order by id) as next
    from Logs   
) as con
where prev = num and next = num
group by num;