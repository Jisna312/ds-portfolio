SELECT Person.firstName, Person.lastName,Address.city,Address.state
From Person
LEFT JOIN Address on Person.personId = Address.personId;
