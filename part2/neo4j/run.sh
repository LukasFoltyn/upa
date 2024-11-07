#!/bin/bash

# download the datasets
curl -s -o mestske_obvody.zip http://mapy.ostrava.cz/opendata/data/opendata/obvody_WGS84_gjson.zip
curl -s -o mestke_casti.zip http://mapy.ostrava.cz/opendata/data/opendata/mestske_casti_WGS84_gjson.zip

# unzip the datasets and obtain the geojson file names
mestske_obvody_geojson=$(unzip -o mestske_obvody.zip | grep inflating | cut -d ' ' -f 4)
mestske_casti_geojson=$(unzip -o mestke_casti.zip | grep inflating | cut -d ' ' -f 4)

# rename one attribute - MEST_CAST to NAZEV
sed -i 's/MEST_CAST/NAZEV/g' $mestske_casti_geojson

# process the geojson files with python scripts
python3 neighbours.py -f $mestske_obvody_geojson -o mestske_obvody.csv
python3 neighbours.py -f $mestske_casti_geojson  -o mestske_casti.csv

# create links between the parent space and subspaces
python3 subspaces.py --parent_space $mestske_obvody_geojson --subspaces $mestske_casti_geojson -o mestske_casti_obvody.csv

# store the data in the neo4j database
cypher-shell -f import.cypher 

# run the queries
cypher-shell -f queries.cypher
