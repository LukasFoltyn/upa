#!/bin/bash

curl -s -O https://opendata.ostrava.cz/wp-content/uploads/2021/05/export-statistiky-2020.csv
iconv -f ISO-8859-2 -t UTF-8 export-statistiky-2020.csv > export-statistiky-2020.tmp && mv export-statistiky-2020.tmp export-statistiky-2020.csv

# process the csv file to line protocol format used for InfluxDB import
python3 line_protocol.py -f export-statistiky-2020.csv -o counts.txt
