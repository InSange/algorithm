# Write your MySQL query statement below
with af as (
    select requester_id as id1, accepter_id as id2
    from RequestAccepted
),
rf as (
    select accepter_id as id1, requester_id as id2
    from RequestAccepted
)
select id1 as id, count(*) as num
from (
select * 
from af
union all 
select *
from rf
) uf
group by id1
order by num desc
limit 1;