#!/bin/bash

# download the dataset
curl -s -O https://mapy.ostrava.cz/opendata/data/opendata/cenova_mapa_20_WGS84_gjson.zip

# unzip the dataset and obtain the geojson file name
geojson_file=$(unzip cenova_mapa_20_WGS84_gjson.zip | grep inflating | cut -d ' ' -f 4)

# process the geojson file with jq to create a json array 
jq --compact-output .features $geojson_file > price_map.json
