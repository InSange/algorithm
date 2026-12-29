# Write your MySQL query statement below
with s as (
    select salary, dense_rank() over (order by salary desc) as rnk
    from Employee
)
select max(salary) as SecondHighestSalary
from S
where rnk = 2;