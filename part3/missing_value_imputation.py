import sys
import pandas as pd
from sklearn.linear_model import LinearRegression

if __name__ == "__main__":
    df = pd.read_csv("data_cleaned_no_outliers.tsv", sep='\t')
    
    """
    First, analyze the number of missing values per sample and per column.
    """

    # count how many samples have 1, 2, 3, ... missing values
    missing_values = df.isnull().sum(axis=1).value_counts().sort_index()
    
    # create a df from the series
    missing_values_df = pd.DataFrame(missing_values, columns=["number of missing values", "count"])
    # set the index as the 'number of missing values' column and drop the index
    missing_values_df["number of missing values"] = missing_values_df.index
    missing_values_df.reset_index(drop=True, inplace=True)
    print("Number of missing values per sample:")
    print(missing_values_df)

    # count missing values per column
    missing_values = df.isnull().sum().sort_values(ascending=False)
    print("\nNumber of missing values per column:")
    print(missing_values)

    # get the total number of missing values
    total_missing_values = (missing_values_df["count"] * missing_values_df["number of missing values"]).sum()
    print(f"\nTotal number of missing values: {total_missing_values}")

    """
    After removing the outliers, there are no more missing values. We at least describe and prepare the code for missing value imputation.
    There might be missing values e.g. in the following 3 columns (in fact there are if we do not remove the outliers): 
      - 'first registration'
      - 'mileage'
      - 'color'
      - 'gearbox'
    Imputation of color does not make much sense, so the missing values will be set to 'unknown'. First registration and mileage will be
    imputed first using the median values and then using a simple linear regression model based on some other columns.
    """

    # impute color, set all missing values to 'unknown'
    df["color"] = df["color"].fillna("unknown")

    # impute gearbox, set all missing values to mode
    df["gearbox"] = df["gearbox"].fillna(df["gearbox"].mode()[0])

    # copy the data frame for median imputation
    df_median = df.copy()
    # impute first registration and mileage using median values
    df_median["first registration"] = df_median["first registration"].fillna(df_median["first registration"].median())
    df_median["mileage"] = df_median["mileage"].fillna(df_median["mileage"].median())

    # save the data frame with median imputation
    # FIXME: uncomment the following line if there are actually missing values in the data
    #df_median.to_csv("data_cleaned_no_outliers_imputed_median.tsv", sep='\t', index=False)

    # copy the data frame for linear regression imputation
    df_regression = df.copy()

    # it makes the most sense to impute the missing values in 'mileage' based on the 'first registration' column and vice versa
    # if a sample has both missing values, it will be dropped
    df_regression.dropna(subset=["mileage", "first registration"], how='all', inplace=True)
    
    # create data frame without missing values in 'mileage' nor in 'first registration'
    df_non_missing = df_regression.dropna(subset=["mileage", "first registration"]).copy()

    # create and fit a linear regression model for mileage
    model_mileage = LinearRegression()
    model_mileage.fit(df_non_missing[["first registration"]].dropna(), df_non_missing["mileage"].dropna())

    # create and fit a linear regression model for first registration
    model_first_registration = LinearRegression()
    model_first_registration.fit(df_non_missing[["mileage"]].dropna(), df_non_missing["first registration"].dropna())

    try:
        # impute missing values in 'mileage' based on 'first registration'
        df_regression.loc[df_regression["mileage"].isnull(), "mileage"] = model_mileage.predict(df_regression.loc[df_regression["mileage"].isnull(), ["first registration"]])
    except ValueError:
        print("There are no more samples with missing values in 'mileage'.", file=sys.stderr)

    try:
        # impute missing values in 'first registration' based on 'mileage'
        df_regression.loc[df_regression["first registration"].isnull(), "first registration"] = model_first_registration.predict(df_regression.loc[df_regression["first registration"].isnull(), ["mileage"]])
    except ValueError:
        print("There are no more samples with missing values in 'first registration'.", file=sys.stderr)

    # save the data frame with linear regression imputation
    # FIXME: uncomment the following line if there are actually missing values in the data
    #df_regression.to_csv("data_cleaned_no_outliers_imputed_regression.tsv", sep='\t', index=False)


