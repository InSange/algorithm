# Write your MySQL query statement below
with dayTemp as (
    select id, recordDate, temperature,
    LAG(recordDate) over (order by recordDate) as yesterday,
    LAG(temperature) over (order by recordDate) as yesterdayTemp
    from Weather
)
select id from dayTemp where DateDiff(recordDate, yesterday) = 1 and temperature > yesterdayTemp;