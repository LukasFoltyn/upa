USE pocitova_mapa;

// 1. QUERY - How many people shared their feelings on Ostrava - Jih in August 2016?
SELECT COUNT(*) AS people_sharing_feelings_2016_08
FROM feelings
WHERE OBVOD = 'Ostrava - Jih'
 AND DATUM >= '2016-08-01'
 AND DATUM <= '2016-08-31';

// 2. QUERY - Look up all the opinions on Svinov.
SELECT NAZOR AS opinion from feelings
WHERE OBVOD = 'Svinov';

// 3. QUERY - How many people between 25-35 shared their feelings on Slezká Ostrava (using the secondary index)
SELECT COUNT(*) AS people_sharing_feelings_age_25_35 FROM feelings
WHERE OBVOD = 'Slezská Ostrava'
 AND Vek = '25 - 35';
