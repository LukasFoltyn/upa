import pandas as pd
import matplotlib.pyplot as plt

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
    lower_bound_iqr = q1 - 1.5 * iqr
    upper_bound_iqr = q3 + 1.5 * iqr

    # count the number of values outside the 1.5 * IQR range
    outliers = ((df[NUMERICAL_COLUMNS] < lower_bound_iqr) | (df[NUMERICAL_COLUMNS] > upper_bound_iqr)).sum()
    print("Number of outliers in the numerical columns by 1.5 * IQR:")
    print(outliers)

    # use boxplot to visualize the outliers, plot each numerical column separately
    fig, axes = plt.subplots(3, 2, figsize=(12, 8))
    for i, column in enumerate(NUMERICAL_COLUMNS):
        df[[column]].boxplot(ax=axes[i // 2, i % 2], grid=False)

    # remove the empty plot from the grid
    fig.delaxes(axes[2, 1])

    # set the title
    plt.suptitle("1.5 * IQR outliers")

    plt.tight_layout()
    plt.savefig("boxplot_outliers_1.5IQR.png")
    plt.show(block=False)
    plt.pause(3)
    plt.close()


    """
    See how many values are outside 2 standard deviations from the mean in all numerical columns.
    """

    # compute the mean and standard deviation
    mean = df[NUMERICAL_COLUMNS].mean()
    std = df[NUMERICAL_COLUMNS].std()

    # compute the lower and upper bounds
    lower_bound_2std = mean - 2 * std
    upper_bound_2std = mean + 2 * std

    # count the number of values outside 2 standard deviations from the mean
    outliers = ((df[NUMERICAL_COLUMNS] < lower_bound_2std) | (df[NUMERICAL_COLUMNS] > upper_bound_2std)).sum()
    print("\nNumber of outliers in the numerical columns by 2 standard deviations:")
    print(outliers)
    
    # plot histogram and the bounds in it
    fig, axes = plt.subplots(3, 2, figsize=(12, 8))
    for i, column in enumerate(NUMERICAL_COLUMNS):
        axes[i // 2, i % 2].hist(df[column], bins=20, edgecolor="black", color="skyblue")
        axes[i // 2, i % 2].axvline(lower_bound_2std[i], color='r', linestyle='dashed', linewidth=1)
        axes[i // 2, i % 2].axvline(upper_bound_2std[i], color='r', linestyle='dashed', linewidth=1)
        axes[i // 2, i % 2].set_xlabel(column)
        axes[i // 2, i % 2].set_ylabel("Frequency")
    
    # remove the empty plot from the grid
    fig.delaxes(axes[2, 1])

    # set the title
    plt.suptitle("2 standard deviations outliers")

    plt.tight_layout()
    plt.savefig("histogram_outliers_2std.png")
    plt.show(block=False)
    plt.pause(3)
    plt.close()

    """
    See how many values are outside 3 standard deviations from the mean in all numerical columns.
    """

    # compute the lower and upper bounds
    lower_bound_3std = mean - 3 * std
    upper_bound_3std = mean + 3 * std

    # count the number of values outside 3 standard deviations from the mean
    outliers = ((df[NUMERICAL_COLUMNS] < lower_bound_3std) | (df[NUMERICAL_COLUMNS] > upper_bound_3std)).sum()
    print("\nNumber of outliers in the numerical columns by 3 standard deviations:")
    print(outliers)

    # plot histogram and the bounds in it
    fig, axes = plt.subplots(3, 2, figsize=(12, 8))
    for i, column in enumerate(NUMERICAL_COLUMNS):
        axes[i // 2, i % 2].hist(df[column], bins=20, edgecolor="black", color="skyblue")
        axes[i // 2, i % 2].axvline(lower_bound_3std[i], color='r', linestyle='dashed', linewidth=1)
        axes[i // 2, i % 2].axvline(upper_bound_3std[i], color='r', linestyle='dashed', linewidth=1)
        axes[i // 2, i % 2].set_xlabel(column)
        axes[i // 2, i % 2].set_ylabel("Frequency")
    
    # remove the empty plot from the grid
    fig.delaxes(axes[2, 1])

    # set the title
    plt.suptitle("3 standard deviations outliers")

    plt.tight_layout()
    plt.savefig("histogram_outliers_3std.png")
    plt.show(block=False)
    plt.pause(3)
    plt.close()

    """
    Based on the size of our dataset, we will remove as little outliers as possible, therefore, we will guide the removal by 3 standard deviations from the mean.
    """

    # remove the outliers
    df = df[((df[NUMERICAL_COLUMNS] >= lower_bound_3std) & (df[NUMERICAL_COLUMNS] <= upper_bound_3std)).all(axis=1)]

    # save the data frame without outliers
    df.to_csv("data_cleaned_no_outliers.tsv", sep='\t', index=False)
