select activity_date as day, count(distinct user_id) as active_users
from Activity
group by activity_date
having activity_date > date_sub('2019-7-27', INTERVAL 30 DAY) and activity_date <= '2019-07-27';