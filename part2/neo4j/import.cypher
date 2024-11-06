// clean up after the previous experiment
MATCH (b:Borough)
DETACH DELETE b;
MATCH (d:District)
DETACH DELETE d;

// boroughs and their relationships
LOAD CSV
WITH HEADERS FROM 
    "https://drive.google.com/uc?export=download&id=1TCMU7xa92jgDakIMPn6w3pZnSi_DyCWT" 
    AS row // store 'mestske_obvody.csv' from Google Drive
MERGE (fst:Borough { name: row.fst_district })
  ON CREATE SET fst.area = toFloat(row.fst_area_km2)
MERGE (snd:Borough { name: row.snd_district })
  ON CREATE SET snd.area = toFloat(row.snd_area_km2)
CREATE (fst)-[:NEIGHBOURS_WITH]->(snd);

// city districts and their relationships
LOAD CSV
WITH HEADERS FROM 
    "https://drive.google.com/uc?export=download&id=1MpmUZ_uIMASYlatii9s1E06UcIUtaKiu" 
    AS row // store 'mestske_casti.csv' from Google Drive
MERGE (fst:District { name: row.fst_district })
 ON CREATE SET fst.area = toFloat(row.fst_area_km2)
MERGE (snd:District { name: row.snd_district })
  ON CREATE SET snd.area = toFloat(row.snd_area_km2)
CREATE (fst)-[:NEIGHBOURS_WITH]->(snd);

// relationships between boroughs and city districts
LOAD CSV
WITH HEADERS FROM 
    "https://drive.google.com/uc?export=download&id=1IoilPS7olDgc9hdOh4QMZ2xIHLL6ui1C" 
    AS row // store 'mestske_casti_obvody.csv' from Google Drive
MATCH (fst:Borough { name: row.parent })
MATCH (snd:District { name: row.subspace })
CREATE (fst)-[:CONTAINS]->(snd);