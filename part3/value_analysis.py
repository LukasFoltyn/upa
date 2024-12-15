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
    fig, axes = plt.subplots(figsize=(12, 8))
    axes = df_numerical.hist(bins=25, grid=False, edgecolor="black", color="skyblue", ax=axes)
    for ax in axes.flatten():
        ax.set_ylabel("Count")
        ax.set_xlabel(None)
    fig.suptitle("Histograms of numerical attributes")
    plt.tight_layout()
    plt.savefig("numerical_attributes_histograms.png")
    plt.show(block=False)
    plt.pause(3)
    plt.close()

    # plot boxplots of the numerical attributes
    n_num = df_numerical.shape[1]
    fig, axes = plt.subplots(n_num // 2, int(math.ceil(n_num / 2)), figsize=(12, 8))
    axes = axes.flatten()

    # remove the empty plots from the grid
    for i in range(n_num, len(axes)):
        fig.delaxes(axes[i])

    # plot the boxplots of each numerical attribute
    for ax, num_attribute in zip(axes, df_numerical.columns):
        ax.violinplot(df[num_attribute], showmeans=True)
        ax.set_title(f"{num_attribute}")
        ax.set_ylabel(None)
        ax.set_xlabel(None)

    fig.suptitle("Violin plot of numerical attributes")
    plt.tight_layout()
    plt.savefig("numerical_attributes_violin.png")
    plt.show(block=False)
    plt.pause(3)
    plt.close()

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
        ax.set_title(f"{cat_attribute}")
        ax.set_ylabel("Count")
        ax.set_xlabel(None)

    fig.suptitle("Counts of categorical attributes")
    plt.tight_layout()
    plt.savefig("categorical_attributes_histograms.png")
    plt.show(block=False)
    plt.pause(3)
    plt.close()
