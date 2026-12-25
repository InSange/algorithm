# Write your MySQL query statement below
select s1.id, coalesce(s2.student, s1.student) as student
from Seat s1
left join Seat s2 
on case when s1.id % 2 = 0 then s2.id = s1.id - 1 else s2.id = s1.id + 1 end;