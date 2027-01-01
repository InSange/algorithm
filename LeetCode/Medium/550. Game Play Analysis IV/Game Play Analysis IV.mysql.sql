# Write your MySQL query statement below
with t as (
    select player_id, device_id, event_date, MIN(event_date) over(partition by player_id ) as before_date
    from Activity
)
select round(count(distinct case when datediff(event_date, before_date) = 1 then player_id end)/count(distinct player_id), 2) as fraction
from t;