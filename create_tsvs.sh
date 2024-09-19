#!/bin/bash

num_urls=150
python3 urls.py | head -n $num_urls > urls.txt
python3 cars.py $(cat urls.txt) > data.tsv
