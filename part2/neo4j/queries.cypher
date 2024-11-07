// names of districts of neighboring boroughs of "Moravská Ostrava a Přívoz" borough
MATCH (b:Borough { name: "Moravská Ostrava a Přívoz" })-[:NEIGHBOURS_WITH]
    -(nb:Borough)-[:CONTAINS]->(d:District)
RETURN d.name AS District;

// number of districts in each borough - ordered
MATCH (b:Borough)-[:CONTAINS]->(d:District)
RETURN b.name AS Borough, COUNT(d) AS NumberOfDistricts
 ORDER BY NumberOfDistricts DESC;

// common neighbors of two boroughs
MATCH
(b1:Borough { name: "Moravská Ostrava a Přívoz" })-[:NEIGHBOURS_WITH]-(cb:Borough),
(b2:Borough { name: "Slezská Ostrava" })-[:NEIGHBOURS_WITH]-(cb:Borough)
RETURN cb.name AS CommonNeighbour;

// neighboring boroughs in distance 3 (neighbor of a neighbor of a neighbour) 
// from a "Slezská Ostrava" borough
// and choose only the ones with an area larger than 10 km^2
MATCH
(b:Borough { name: "Slezská Ostrava" })-[:NEIGHBOURS_WITH*3]-(nb:Borough)
WHERE nb.area > 10 AND b <> nb
WITH DISTINCT nb, length(shortestPath((b)-[:NEIGHBOURS_WITH*]-(nb))) AS distance
WHERE distance = 3
RETURN nb.name AS Borough, toString(nb.area) + " km²" AS Area;
