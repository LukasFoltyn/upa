USE pocitova_mapa;

// 1. QUERY - How many people shared their feelings on Ostrava - Jih in August 2016?
SELECT COUNT(*) AS people_sharing_feelings_2016_08
FROM feeling
WHERE OBVOD = 'Ostrava - Jih'
 AND DATUM >= '2016-08-01'
 AND DATUM <= '2016-08-31';

// 2. QUERY - Look up all the opinions on Svinov.
SELECT NAZOR AS opinion from feeling
WHERE OBVOD = 'Svinov' ;

// 3. QUERY - How many people between 25-35 shared their feelings on Slezká Ostrava
// create either a secondary index or a materialized view
CREATE MATERIALIZED VIEW clustered_vek_view AS SELECT * FROM feeling
WHERE vek IS NOT NULL 
  PRIMARY KEY (obvod, vek);

SELECT COUNT(*) as people_sharing_feelings_age_25_35 FROM clustered_vek_view
WHERE OBVOD = 'Slezká Ostrava'
  AND Vek = '25 - 35';
