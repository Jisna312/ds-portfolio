SELECT email
From Person
GROUP BY email
Having count(email)>1;
