#!/bin/bash

python3 preprocess.py > run_output.txt
echo "" >> run_output.txt
python3 outliers_removal.py >> run_output.txt
echo "" >> run_output.txt
python3 missing_value_imputation.py >> run_output.txt
echo "" >> run_output.txt
python3 correlation_analysis.py >> run_output.txt
echo "" >> run_output.txt
python3 value_analysis.py >> run_output.txt
echo "" >> run_output.txt
python3 training_preparation.py >> run_output.txt
echo "" >> run_output.txt
