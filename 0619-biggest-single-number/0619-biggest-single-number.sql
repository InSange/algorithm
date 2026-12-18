# Write your MySQL query statement below
with numCnt as (
    select num
    from MyNumbers
    group by num
    having count(num) < 2
    order by num desc
    limit 1
)
SELECT (SELECT num FROM numCnt) AS num;