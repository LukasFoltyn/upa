#!/bin/bash

python3 preprocess.py
python3 outliers.py
python3 missing_value_imputation.py
python3 value_analysis.py
python3 correlation_analysis.py
python3 prepare_for_training.py
python3 train.py
