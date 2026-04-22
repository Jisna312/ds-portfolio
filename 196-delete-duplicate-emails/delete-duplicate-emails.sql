DELETE p1
From Person p1
JOIN person p2 On p1.email = p2.email
WHERE p1.id>p2.id
