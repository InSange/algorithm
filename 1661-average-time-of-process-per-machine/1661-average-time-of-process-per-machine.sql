# Write your MySQL query statement below
with average as (
    select machine_id, process_id, activity_type, timestamp,
    case when activity_type = 'end' then timestamp - lag(timestamp) over(partition by machine_id, process_id order by timestamp) end as gap 
    from Activity
)
select machine_id, round(avg(gap), 3) as processing_time from average group by machine_id;