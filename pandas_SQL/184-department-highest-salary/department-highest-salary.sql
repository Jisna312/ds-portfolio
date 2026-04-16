SELECT d.name AS Department,e.name AS Employee, e.Salary
From Employee e
JOIN Department d ON e.departmentId = d.id
WHERE (e.departmentId,e.salary) IN (
    SELECT departmentId,Max(salary)
    From Employee
    GROUP BY departmentId


);
