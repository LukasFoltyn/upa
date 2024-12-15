# UPA - Data Preparation and Descriptive Characteristics

**Authors**: David Mihola (xmihol00), Lukáš Foltyn (xfolty17)

This file contains the documentation for the 3rd project in the Data Storage and Preparation course 2024/2025.

## Directory Structure
The `run.sh` script implements our data preparation pipeline. Multiple python scripts are called from there generating various plots and a `run_output.txt` textual analysis. The initial data is stored in `data.tsv` (copied from the 1st project). Each python script that modifies the data creates a new file as follows:
* `preprocessing.py` -> `data_cleaned.tsv`,
* `outliers_removal.py` -> `data_cleaned_no_outlier.tsv`,
* `missing_value_imputation.py` does not produce any new files, because there are no missing values in the data,
* `value_analysis.py` does not produce any new files, it only generate plots,
* `correlation_analysis.py` -> `data_cleaned_no_outliers_no_power_kW.tsv`,
* `training_preparation.py` -> `numerical_dataset.tsv`, `categorical_dataset.tsv`.

All the outputs including produced plots are included in the submitted archive. To replicate the results, simply run the `run.sh` script (all plots will be shown for 3 seconds).

## Preprocessing
The data we are looking into in this homework comes from car dealership website [AutoScout24](https://www.autoscout24.com/).

The data we obtain by websracping have the following attributes:
```
attribute name        |   data type  | example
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

Before some kind of initial data analysis, we use the `preprocess.py` script to prepocess the data in such way so it makes the analysis easier. We applied the following adjustments:
1. The 'url' column is dropped.
2. A new column 'manufacturer' is created by extracting the first word (the first word of a the manufacturer name) from the 
   'model' column and the original 'model' column is dropped.
3. The 'price' column is converted text representation of the price to an integer and the column is renamed to 'price eur'.
4. The 'first registration' column is converted from a string representation of a date to the number of days from the mean 
   first registration (negative values before the mean registration date and positive values after).
5. The 'location' column is converted to just the country code.
6. The 'power' column is split into 'power kW' and 'power HP' columns and the original 'power' column is dropped.
7. The 'mileage' column is converted from a string representation of the mileage to a float.
8. The 'manufacturer' column is moved to the second position.
9. The 'price eur' column is moved to the first position. This will be the target column.

The final structure of the data for analysis is as follows:
```
attribute name        |   data type  | example
---------------------------------------------------------------------
price eur             |    int       | 6500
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
The `outliers.py` first analyzes outliers by different metrics (IQR, 2 standard deviations, 3 standard deviations). The following plots depict how many values would be removed by each metric:
* 1.5 IQR metric - data points below the lower whisker and above the upper whisker would be removed:  
  ![1.5 IQR](boxplot_outliers_1.5IQR.png)
* 2 standard deviations metric - data points outside the red dashed lines would be removed:  
  ![2 standard deviations](histogram_outliers_2std.png)
* 3 standard deviations metric - data points outside the red dashed lines would be removed:
  ![3 standard deviations](histogram_outliers_3std.png)

We have decided to remove outliers based on the 3 standard deviations metric. We have opted for this metric because our dataset is not large enough to remove unnecessary many data points, and, more importantly, the values in the tails do not seem to be accidental, i.e., they come from their respective distributions but are just more rare.

## Missing Value Imputation
Our data do not have any missing values after the outliers removal step. However, we have developed the `missing_value_imputation.py` script that would impute missing values using several techniques:
* imputing missing categorical values with an 'unknown' category, see 'color' imputation,
* imputing missing categorical with the most frequent value (mode), see 'gearbox' imputation,
* imputing missing numerical values with the median, see 'mileage' or 'first registration' imputation.
* imputing missing numerical values using a linear regression model fitted on other highly correlated attributes, e.g., see the imputation of 'mileage' based on the 'first registration' attribute.

## Value Analysis
To leverage the capabilities of the [pandas](https://pandas.pydata.org/) library, we can split the dataset into categorical and numerical attributes subsets on which we can apply `describe` function that provides us with the main descriptive characteristics for each attribute. We get following summary:
```
------- Value analysis of the numerical columns -------

          price eur       mileage  first registration    power kW    power HP
count    141.000000     141.00000          141.000000  141.000000  141.000000
mean    7823.482270  157348.29078          -35.943262   94.950355  129.141844
std     6006.625793   74167.18555         1984.485647   31.647236   43.024508
min      699.000000       1.00000        -4966.000000   40.000000   54.000000
25%     3500.000000  108916.00000        -1252.000000   74.000000  101.000000
50%     6200.000000  163077.00000         -125.000000   92.000000  125.000000
75%    10910.000000  206257.00000         1305.000000  110.000000  150.000000
max    35999.000000  369400.00000         4380.000000  220.000000  299.000000

------- Value analysis of the categorical columns -------

       manufacturer fuel type gearbox  color location
count           141       141     141    141      141
unique           31         5       3     10        5
top      Volkswagen  Gasoline  Manual  Black       DE
freq             19        69      90     40       43
```

To get even more detailed look into the distributions of the given attributes and their values, we used histogram plots for both numerical and categorical attributes.
For numerical attributes we also added a violin plot, where the shape of the underlying distribution may be even clearer to see. The results can be seen in the figures below.

![numerical_hist](numerical_attributes_histograms.png)

![numerical_violin](numerical_attributes_violin.png)

Starting with the positively skewed price distribution we can see that most of the cars are selling at lower prices which should not be surprising as we are dealing with a usual car dealership. Both, the mileage and the first registration attributes seem to be following a normal distribution. Comparing the 'power Kw' and 'power HP' attributes, their distributions are identical in shape, which should be the case as these attributes describe the same thing (more about this in the correlation analysis).


![categorical](categorical_attributes_histograms.png)

Here we can see that the dataset is skewed toward a few dominant categories within each attribute. Alternative fuel types, less common colors, and gearbox options like semi-automatic may have limited representation, which could impact the trained model if these attributes are important. However, in the correlation part of this document, we come to the conclusion that these attributes will not be as important in the price prediction as others. We can be also fairly certain, even though we are not experts, that the dataset represents the reality quite well, e.g., when a new sample comes for "prediction", it will likely be a car made by Volkswagen, BMV or Ford and not be made by Honda or EVO.

## Correlation Analysis
First, we have computed the correlations and associations with our target variable 'price eur'. These are the results:
```
Correlations of numerical attributes with the target variable 'price':
first registration    0.780712
power HP              0.547851
power kW              0.547347
mileage              -0.476929
```
Correlations shown graphically using scatter plots:
![scatter correlation](scatter_plot_correlations.png)

It is evident from the scatter plots, that all numerical attributes should be great indicators of the price, especially the 'first registration' attribute, which has the highest correlation with the 'price eur' column (we can imagine lines with slope values from the table above that would fit the scattered data). 

```
Associations of categorical attributes with the target variable 'price':
manufacturer    0.512607
fuel type       0.375981
gearbox         0.236548
color           0.108976
location        0.126775
```

The association values show that the 'manufacturer' attribute is the best indicator of the price among the categorical attributes. Maybe a bit surprisingly, the 'fuel type' attribute is also a reasonable indicator of the price. We, not experts in this field, would not expect as strong (although it is still quite weak) association between the 'fuel type' and the 'price eur' columns. 

Based on these results, we can divide the columns as follows (using these bin ranges: [0.0, 0.2, 0.5, 0.7, 1.0]):
* Uncorrelated/unassociated (columns to potentially drop) columns: 'color', 'location'
* Weakly correlated/associated columns: 'mileage', 'fuel type', 'gearbox'
* Moderately correlated/associated columns: 'power HP', 'power kW', 'manufacturer'
* Strongly correlated/associated columns: 'first registration'

In many machine learning tasks removing the uncorrelated/unassociated columns can improve performance of a selected model. However, in our case, we will keep all columns for the sake of the analysis and further processing.

Second, we have computed the correlation and association matrices between the predictors:
![correlation matrix](correlation_association_heatmaps.png)

We can clearly see that the 'power HP' and 'power kW' columns are perfectly correlated because they hold the same information only in different units. Therefore, we removed the 'power kW' column from the data as it is the less popular unit in the car industry. Unsurprising is also moderate correlation between the 'first registration' and 'mileage' columns, and between 'manufacturer' and 'power HP' columns. What might be unexpected is a weak correlation between 'manufacturer' and 'mileage'/'first registration' columns. Although, correlation does not imply causation, we can speculate that some manufacturers produce cars that are more durable.

## Training Preparation
- **Discretization of Continues Attributes**  
  To discretize the continuous attributes we used binning. Based on some knowledge about cars and the distributions of given attributes we hand picked the bin intervals and gave them some meaningful names. One of the examples can be the price which starts at 700 and goes up to 35000 euros. The mean is around 7500 euros. Therefore, we have chosen these four categories:
  ```
  "price eur": (
            [0, 4000, 12000, 20000, float("inf")],
            ["cheap", "moderate", "expensive", "luxury"],
        ),
  ```
  where ``cheap`` represents bin $[0, 4000]$ and so on..

- **Continuousization of Discrete Attributes and Normalization**  
  All the categorical attributes were encoded with [LabelEncoder](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.LabelEncoder.html), which assigns to each unique label a number from range $[0, numCategories - 1]$. Ideally before feeding this data to our classifier, we would convert these indices to one-hot encoded vectors, which is a better representation, especially when the attributes are not ordinal (all of our categorical attributes). Following code shows example of such conversion for one categorical attribute.
  ```
  import numpy as np

  # example of converting index label encoding to one-hot encoding
  cat_indices = [1, 0, 3, 0, 2]
  n_cat = np.max(cat_indices) + 1
  one_hot = np.eye(n_cat)[cat_indices]
  
  # output:
  # [[0. 1. 0. 0.]
  #  [1. 0. 0. 0.]
  #  [0. 0. 0. 1.]
  #  [1. 0. 0. 0.]
  #  [0. 0. 1. 0.]]
  ```

  To normalize numerical attributes into the range $[0, 1]$, we use a standard equation:
  $$x_n = {x_n - \min(x_1, x_2, \dots, x_N) \over \max(x_1, x_2, \dots, x_N) - \min(x_1, x_2, \dots, x_N)}$$

It is also important to note, that all the normalization parameters (in our case $\min, \max$) obtained on the training data should be kept for later scaling of newly incoming data used for prediction. 
