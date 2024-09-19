#!/bin/bash

python urls.py > url_test.txt

head -n 10 "url_test.txt" | while read -r line; do
  python cars.py "$line"
done
