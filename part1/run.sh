#!/bin/bash

python3 urls.py > url_test.txt
python3 cars.py $(head -n 10 "url_test.txt")
