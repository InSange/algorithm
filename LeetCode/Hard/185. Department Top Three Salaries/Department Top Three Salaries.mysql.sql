# Write your MySQL query statement below
select Department, Employee, Salary
from (
    select e.name as Employee, e.salary as Salary, d.name as Department, 
    dense_rank() over(partition by d.name order by e.salary desc) as rnk
    from Employee e
    left join Department d
    on e.departmentId = d.id
) as tb
where rnk <= 3;