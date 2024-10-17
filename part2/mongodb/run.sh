#!/bin/bash

# convert the code above with a for loop
for i in {18..20}
do
    dataset="cenova_mapa_${i}_WGS84_gjson.zip"
    # download the dataset
    curl -s -O https://mapy.ostrava.cz/opendata/data/opendata/$dataset

    # unzip the dataset and obtain the geojson file name
    geojson_file=$(unzip -o $dataset | grep inflating | cut -d ' ' -f 4)

    price_map="price_map_${i}.json"

    # create the price map json file
    jq --compact-output .features $geojson_file > $price_map

    # replace "LABEL" with "PRICE_<year>" in the json files using sed
    sed -i "s/\"LABEL\"/\"PRICE_20${i}\"/g" $price_map
done

# create a python file to store the file names
echo "BASE_FILE_NAME='price_map_18.json'" > file_names.py
echo "UPDATES_FILE_NAMES=['price_map_19.json', 'price_map_20.json']" >> file_names.py
