import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

NUMERICAL_COLUMNS = ["price eur", "mileage", "first registration", "power kW", "power HP"]
CATEGORICAL_COLUMNS = ["manufacturer", "fuel type", "gearbox", "color", "location"]

def correlation_ratio(categories, values):
    categories = np.array(categories)
    values = np.array(values)
    overall_mean = np.mean(values)
    
    unique_categories = np.unique(categories)
    numerator = sum([
        len(values[categories == cat]) * (np.mean(values[categories == cat]) - overall_mean) ** 2
        for cat in unique_categories
    ])
    
    # total variance
    denominator = sum((values - overall_mean) ** 2)
    
    # correlation ratio
    eta_squared = numerator / denominator if denominator != 0 else 0
    return eta_squared

if __name__ == "__main__":
    df = pd.read_csv("data_cleaned_no_outliers.tsv", sep='\t')

    """
    Analyze the correlation/association between the target variable 'price' and the other columns and decide which to remove.
    """

    # compute the correlation of the numerical columns with the target variable 'price'
    correlations = df[NUMERICAL_COLUMNS[1:]].corrwith(df["price eur"]).sort_values(ascending=False)
    print("Correlations of numerical attributes with the target variable 'price':")
    print(correlations)

    # create scatter plots for the numerical columns
    figure, axes = plt.subplots(2, 2, figsize=(12, 8))
    for i, (column, unit) in enumerate(zip(NUMERICAL_COLUMNS[1:], [" [km]", "", " [kW]", " [HP]"])):
        axes[i // 2, i % 2].scatter(df[column], df["price eur"], alpha=0.5)
        axes[i // 2, i % 2].set_xlabel(column + unit)
        axes[i // 2, i % 2].set_ylabel("price eur")
    figure.suptitle("Scatter plots correlation with the target variable 'price eur'")
    plt.tight_layout()
    plt.savefig("scatter_plot_correlations.png")
    plt.show(block=False)
    plt.pause(3)
    plt.close()

    # compute the association of the categorical columns with the target variable 'price'
    associations = pd.Series([correlation_ratio(df[column], df["price eur"]) for column in CATEGORICAL_COLUMNS], index=CATEGORICAL_COLUMNS)
    print("\nAssociations of categorical attributes with the target variable 'price':")
    print(associations)

    thresholds = {
        "Uncorrelated/unassociated (columns to potentially drop)": 0.2,
        "Weakly correlated/associated": 0.5,
        "Moderately correlated/associated": 0.7,
        "Strongly correlated/associated": 1.0,
    }

    print()
    previous = 0
    for threshold, value in thresholds.items():
        print(f"{threshold} columns: {', '.join(correlations[(abs(correlations) > previous) & (abs(correlations) <= value)].index.tolist() + associations[(abs(associations) > previous) & (abs(associations) <= value)].index.tolist())}")
        previous = value

    """
    Analyze the correlation/association between the predictor columns and decide which to further remove.
    """

    # compute the correlation of the numerical columns with each other
    correlations = df[NUMERICAL_COLUMNS[1:]].corr()
    associations = pd.DataFrame([[correlation_ratio(df[column1], df[column2]) for column2 in NUMERICAL_COLUMNS[1:]] for column1 in CATEGORICAL_COLUMNS], index=CATEGORICAL_COLUMNS, columns=NUMERICAL_COLUMNS[1:])
    
    # plot 2 heatmaps for the correlation and association
    fig, axes = plt.subplots(1, 2, figsize=(12, 8))
    for ax, data, title in zip(axes, [correlations, associations], ["Correlations", "Associations"]):
        ax.matshow(data, cmap="coolwarm")
        # add the correlation/association values to the heatmap
        for i in range(len(data)):
            for j in range(len(data.columns)):
                ax.text(j, i, f"{data.iloc[i, j]:.2f}", ha="center", va="center", color="black")
        ax.set_xticks(range(len(data.columns)))
        ax.set_yticks(range(len(data.index)))
        ax.set_xticklabels(data.columns)
        ax.set_yticklabels(data.index)
        ax.set_title(title)
    fig.suptitle("Correlation and association heatmaps")
    plt.tight_layout()
    plt.savefig("correlation_association_heatmaps.png")
    plt.show(block=False)
    plt.pause(3)
    plt.close()
    
    # remove 'power kW' column as it is perfectly correlated with 'power HP'
    df.drop(columns=["power kW"], inplace=True)
    df.to_csv("data_cleaned_no_outliers_no_power_kW.tsv", sep='\t', index=False)