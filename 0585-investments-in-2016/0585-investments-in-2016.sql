# Write your MySQL query statement below
with tiv as (
    select tiv_2015
    from Insurance
    group by tiv_2015
    having count(tiv_2015) > 1
),
loc as (
    select lat, lon
    from Insurance
    group by lat, lon
    having count(*) = 1
)
select Round(sum(tiv_2016), 2) as tiv_2016
from Insurance
where tiv_2015 in (select * from tiv) and (lat, lon) in (select * from loc);