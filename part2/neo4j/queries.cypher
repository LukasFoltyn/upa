// All districts (only their names) of neighbouring boroughs - for the "Moravská Ostrava a Přívoz" borough
MATCH (b:Borough { name: 'Moravská Ostrava a Přívoz' })-[:NEIGHBOURS_WITH]-(nb:Borough)-[:CONTAINS]->(d:District)
RETURN d.name AS District;

// Number of districts in each borough - ordered
MATCH (b:Borough)-[:CONTAINS]->(d:District)
RETURN b.name AS Borough, COUNT(d) AS NumberOfDistricts
 ORDER BY NumberOfDistricts DESC;

// Find common neighbours of two boroughs
MATCH
(b1:Borough { name: 'Moravská Ostrava a Přívoz' })-[:NEIGHBOURS_WITH]-(cb:Borough),
(b2:Borough { name: 'Slezská Ostrava' })-[:NEIGHBOURS_WITH]-(cb:Borough)
RETURN cb.name AS CommonNeighbour;

// Find neighbouring boroughs in distance 3 (neighbour of a neighbour of a neighbour) from a "Slezská Ostrava" borough
// and choose only the ones with area > 10 km^2
MATCH
(b:Borough { name: 'Slezská Ostrava' })-[:NEIGHBOURS_WITH*3]-(nb:Borough)
WHERE nb.area > 10 AND b <> nb
WITH DISTINCT nb, length(shortestPath((b)-[:NEIGHBOURS_WITH*]-(nb))) AS distance
WHERE distance = 3
RETURN nb.name AS Borough, toString(nb.area) + " km²" AS Area;
