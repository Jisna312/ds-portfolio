CREATE FUNCTION getNthHighestSalary(N INT) RETURNS INT
BEGIN
  RETURN (
    SELECT DISTINCT salary AS  getNthHighestSalary
    FROM
        (SELECT salary,
                DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
        From Employee
                
        )t
    WHERE rnk = n
    

  );
END
