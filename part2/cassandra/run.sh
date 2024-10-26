#!/bin/bash

  # output file names
  pocitova_mapa_zip_2016="pocitova_mapa_2016.zip"
  pocitova_mapa_zip_2017="pocitova_mapa_2017.zip"

  # download the datasets
  curl -s -o $pocitova_mapa_zip_2016 https://mapy.ostrava.cz/opendata/data/opendata/pocitova_mapa_2016_WGS84_csv.zip
  curl -s -o $pocitova_mapa_zip_2017 https://mapy.ostrava.cz/opendata/data/opendata/pocitova_mapa_horka_2017_WGS84_csv.zip
  
  # unzip the datasets and obtain the csv file names
  pocitova_mapa_csvs_2016=$(unzip -o $pocitova_mapa_zip_2016 | grep inflating | cut -d ' ' -f 4 | tr '\n' ' ')
  pocitova_mapa_csvs_2017=$(unzip -o $pocitova_mapa_zip_2017 | grep inflating | cut -d ' ' -f 4 | tr '\n' ' ')

  for file in $pocitova_mapa_csvs_2016 $pocitova_mapa_csvs_2017; do
    # convert the file to UTF-8 encoding
    iconv -f ISO-8859-1 -t UTF-8 "$file" > "utf8_$file.tmp" && mv "utf8_$file.tmp" "$file"
  done

  python3 merge_csvs.py --input_files $pocitova_mapa_csvs_2016 $pocitova_mapa_csvs_2017 --out_file "pocitova_mapa.csv"

  # cassandra needs to be installed and running!
  cqlsh -f import.cql
  cqlsh -f queries.cql
