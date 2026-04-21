# Write your MySQL query statement below
SELECT m.name
    from employee e
    JOIN employee m ON e.managerId= m.id
    GROUP BY e.managerId,m.name
    HAVING count(e.managerId)>=5
    
