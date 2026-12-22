# Write your MySQL query statement below
SELECT e1.employee_id, e1.name, count(e2.employee_id) as reports_count, round(avg(e2.age), 0) as average_age
FROM Employees e1 
LEFT JOIN Employees e2 ON e1.employee_id = e2.reports_to
group by e1.employee_id having reports_count > 0
order by e1.employee_id;