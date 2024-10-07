#!/bin/bash

# # download the datasets
curl -s -o mestske_obvody.zip http://mapy.ostrava.cz/opendata/data/opendata/obvody_WGS84_gjson.zip
curl -s -o mestke_casti.zip http://mapy.ostrava.cz/opendata/data/opendata/mestske_casti_WGS84_gjson.zip

# unzip the datasets and obtaine the geojson file names
mestske_obvody_geojson=$(unzip mestske_obvody.zip | grep inflating | cut -d ' ' -f 4)
mestske_casti_geojson=$(unzip mestke_casti.zip | grep inflating | cut -d ' ' -f 4)

# raname one attribure - MEST_CAST to NAZEV
gsed -i 's/MEST_CAST/NAZEV/g' $mestske_casti_geojson

# process the geojson files with python scripts
python3 neighbours.py -f $mestske_obvody_geojson -o mestske_obvody.csv
python3 neighbours.py -f $mestske_casti_geojson  -o mestske_casti.csv

python3 subspaces.py --parent_space $mestske_obvody_geojson --subspaces $mestske_casti_geojson -o mestske_casti_obvody.csv
