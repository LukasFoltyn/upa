#!/bin/bash

python3 urls.py > urls.txt
python3 cars.py $(cat urls.txt) > data.tsv

zip xfolty17_xmihol00_part1.zip urls.txt data.tsv build.sh run.sh urls.py cars.py README
