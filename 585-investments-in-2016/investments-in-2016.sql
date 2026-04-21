SELECT round(sum(tiv_2016),2) AS tiv_2016
From insurance i
WHERE i.tiv_2015 IN(
    SELECT tiv_2015
    From insurance
    GROUP BY tiv_2015
    HAVING COUNT(*)>1
) 
AND (i.lat,i.lon) IN(
SELECT lat,lon
From insurance
GROUP BY lat,lon
HAVING COUNT(*)=1
);

