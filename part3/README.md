# UPA - Data Preparation and Descriptive Characteristics

**Authors**: David Mihola (xmihol00), Lukáš Foltyn (xfolty17)

This file contains the documentation for the 3rd project in the Data Storage and Preparation course 2024/2025.

## Directory Structure
The `run.sh` script implements our data preparation pipeline. Multiple python scripts are called from there generating various plots and a `run_output.txt` textual analysis. The initial data is stored in `data.tsv` (copied from the 1st project). Each python script that modifies the data creates a new file as follows:
* `preprocessing.py` -> `data_cleaned.tsv`,
* `outliers.py` -> `data_cleaned_no_outlier.tsv`,
* `missing_value_imputation.py` does not produce any new files, because there are no missing values in the data,
* `correlation_analysis.py`, `value_analysis.py` also do not produce any new files, they only generate plots.
* `prepare_for_training.py` -> `numerical_dataset.tsv`, `categorical_dataset.tsv`.

All the outputs including produced plots are included in the submitted archive. To replicate the results, simply run the `run.sh` script (all plots will be shown for 5 seconds).

## Preprocessing
The data we are looking into in this homework comes from car dealership website [AutoScout24](https://www.autoscout24.com/).

The data we obtain by websracping have the following attributes:
```
attribute name        |   data type  | example |
---------------------------------------------------------------------
url                   |    string    | ...autoscout24.com/offers/bmw...									
model                 |    string    | BMW 116 i i Sport M-Paket...
price                 |    string    | € 6,500
fuel type             |    string    | Gasoline
gearbox               |    string    | Manual
power                 |    string    | 100 kW (136 hp)
mileage               |    string    | 159,373 km
first registration    |    string    | 12/2014
color                 |    string    | White
location              |    string    | Höhenstraße 10 , 70736 Fellbach, DE
```

Before some kind of initial data analysis, we use the `preprocess.py` script to prepocess the data in such way so it makes the analysis easier. We applied following adjustments:
1. The 'url' column is dropped.
2. A new column 'manufacturer' is created by extracting the first word (the first word of a the manufacturer name) from the 
'model' column and the original 'model' column is dropped.
3. The 'price' column is converted text representation of the price to an integer and the column is renamed to 'price eur'.
4. The 'first registration' column is converted from a string representation of a date to the number of days since the first 
registration available in the dataset.
5. The 'location' column is converted to just the country code.
6. The 'power' column is split into 'power kW' and 'power HP' columns and the original 'power' column is dropped.
7. The 'mileage' column is converted from a string representation of the mileage to a float.
8. The 'manufacturer' column is moved to the second position.
9. The 'price eur' column is moved to the first position. This will be the target column.

The final structure of the data for analysis is as follows:

```
attribute name        |   data type  | example |
---------------------------------------------------------------------
price                 |    int       | 6500
manufacturer          |    string    | BMW
fuel type             |    string    | Gasoline
gearbox               |    string    | Manual
power kW              |    int       | 100
power HP              |    int       | 136
mileage               |    float     | 159373.0
first registration    |    int       | 6183
color                 |    string    | White
location              |    string    | DE
```

## Outliers Removal
The `outliers.py` first analyzes outliers by different metrics (IQR, 2 standard deviations, 3 standard deviations) and then removes them from according to the 3 standard deviations metric. We have opted for this metric because our dataset is not large enough to remove unnecessary many data points.

## Missing Value Imputation
Our data do not have any missing values after removing the outliers. However, we have developed the `missing_value_imputation.py` script that would impute missing values using several techniques:
* imputing missing categorical values with an 'unknown' category, see 'color' imputation,
* imputing missing categorical with the most frequent value (mode), see 'gearbox' imputation,
* imputing missing numerical values with the median, see 'mileage' or 'first registration' imputation.
* imputing missing numerical values using a linear regression model fitted on other highly correlated attributes, e.g., see the imputation of 'mileage' based on the 'first registration' attribute.

## Correlation Analysis
TODO

## Value Analysis
TODO

## Prepare for Training
TODO

## Exploratory Data Analysis

- Exploration of Dataset Attributes

- Outlier Analysis
  
- Missing Values Analysis
 
- Correlation Analysis

## Data Preparation

- Redundant Attributes Removal

- Outliers Removal

- Missing Values Imputation

- Discretization of Continues Attributes

- Continuousization of Discrete Attributes and Normalization
