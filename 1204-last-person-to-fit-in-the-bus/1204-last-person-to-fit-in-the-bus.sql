# Write your MySQL query statement below
with line as (
    select turn,
    person_id,
    person_name,
    weight,
    sum(weight) over(order by turn) as 'Total Weight'
    from Queue
)
select person_name
from line
where `Total Weight` <= 1000
order by `Total Weight`desc
limit 1;