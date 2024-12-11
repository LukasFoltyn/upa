# TODO: do some analysis of the values, min, max, mean, median, etc. for each column, plot various graphs

import pandas as pd
import matplotlib.pyplot as plt
import math

if __name__ == "__main__":
    df = pd.read_csv("data_cleaned_no_outliers.tsv", sep="\t")

    df_numerical = df.select_dtypes(include="number")
    df_categorical = df.select_dtypes(include="object")

    print(
        "--------------------- Value analysis of the numerical columns ---------------------\n"
    )
    print(df_numerical.describe())

    print(
        "\n--------------------- Value analysis of the categorical columns ---------------------\n"
    )
    print(df_categorical.describe())

    # plot histograms of the NUMERICAL ATTRIBUTES to see their distributions
    df_numerical.hist(bins=15, figsize=(12, 8), grid=False, edgecolor="black")

    # plot distributions of the CATEGORICAL ATTRIBUTES
    n_cat = df_categorical.shape[1]
    fig, axes = plt.subplots(n_cat // 2, int(math.ceil(n_cat / 2)), figsize=(12, 8))

    axes = axes.flatten()

    # remove the empty plots from the grid
    for i in range(n_cat, len(axes)):
        fig.delaxes(axes[i])

    # plot the distribution of each categorical attribute
    for ax, cat_attribute in zip(axes, df_categorical.columns):
        df[cat_attribute].value_counts().plot(ax=ax, kind="bar", color="skyblue", edgecolor="black")
        ax.set_title(f"Distribution of {cat_attribute}")
        ax.set_xlabel(cat_attribute)
        ax.set_ylabel("Frequency")

    plt.tight_layout()
    plt.show()
