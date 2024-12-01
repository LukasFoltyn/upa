import pandas as pd

NUMERICAL_COLUMNS = ["price eur", "mileage", "first registration", "power kW", "power HP"]

if __name__ == "__main__":
    df = pd.read_csv("data_cleaned.tsv", sep='\t')

    """
    See how many values are outside the 1.5 * IQR range in all numerical columns.
    """

    # compute the 1st and 3rd quartile
    q1 = df[NUMERICAL_COLUMNS].quantile(0.25)
    q3 = df[NUMERICAL_COLUMNS].quantile(0.75)

    # compute the IQR
    iqr = q3 - q1

    # compute the lower and upper bounds
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    # count the number of values outside the 1.5 * IQR range
    outliers = ((df[NUMERICAL_COLUMNS] < lower_bound) | (df[NUMERICAL_COLUMNS] > upper_bound)).sum()
    print("Number of outliers in the numerical columns by 1.5 * IRQ:")
    print(outliers)

    """
    See how many values are outside 2 standard deviations from the mean in all numerical columns.
    """

    # compute the mean and standard deviation
    mean = df[NUMERICAL_COLUMNS].mean()
    std = df[NUMERICAL_COLUMNS].std()

    # compute the lower and upper bounds
    lower_bound = mean - 2 * std
    upper_bound = mean + 2 * std

    # count the number of values outside 2 standard deviations from the mean
    outliers = ((df[NUMERICAL_COLUMNS] < lower_bound) | (df[NUMERICAL_COLUMNS] > upper_bound)).sum()
    print("\nNumber of outliers in the numerical columns by 2 standard deviations:")
    print(outliers)


    """
    See how many values are outside 3 standard deviations from the mean in all numerical columns.
    """

    # compute the lower and upper bounds
    lower_bound = mean - 3 * std
    upper_bound = mean + 3 * std

    # count the number of values outside 3 standard deviations from the mean
    outliers = ((df[NUMERICAL_COLUMNS] < lower_bound) | (df[NUMERICAL_COLUMNS] > upper_bound)).sum()
    print("\nNumber of outliers in the numerical columns by 3 standard deviations:")
    print(outliers)

    """
    Based on the size of our dataset, we will remove as little outliers as possible, therefore, we will guide the removal by 3 standard deviations from the mean.
    """

    # remove the outliers
    df = df[((df[NUMERICAL_COLUMNS] >= lower_bound) & (df[NUMERICAL_COLUMNS] <= upper_bound)).all(axis=1)]

    # save the data frame without outliers
    df.to_csv("data_cleaned_no_outliers.tsv", sep='\t', index=False)
