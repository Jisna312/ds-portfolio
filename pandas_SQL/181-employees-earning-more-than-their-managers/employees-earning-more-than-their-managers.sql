# Write your MySQL query statement below
SELECT l1.name AS Employee
From Employee l1
    LEFT JOIN Employee l2 ON l1.managerId =l2.id
WHERE l1.salary>l2.salary;
