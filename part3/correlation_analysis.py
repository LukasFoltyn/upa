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
    print("Correlation with the target variable 'price':")
    print(correlations)

    # create scatter plots for the numerical columns
    figure, axes = plt.subplots(2, 2, figsize=(12, 8))
    for i, (column, unit) in enumerate(zip(NUMERICAL_COLUMNS[1:], [" [km]", "", " [kW]", " [HP]"])):
        axes[i // 2, i % 2].scatter(df[column], df["price eur"], alpha=0.5)
        axes[i // 2, i % 2].set_xlabel(column + unit)
        axes[i // 2, i % 2].set_ylabel("price eur")
    plt.tight_layout()
    plt.savefig("scatter_plot_correlations.png")
    plt.show(block=False)
    plt.pause(5)
    plt.close()

    # compute the association of the categorical columns with the target variable 'price'
    associations = pd.Series([correlation_ratio(df[column], df["price eur"]) for column in CATEGORICAL_COLUMNS], index=CATEGORICAL_COLUMNS)
    print("\nAssociation with the target variable 'price':")
    print(associations)

    # drop columns that have smaller correlation/association with the target variable 'price' than 0.15 in absolute value
    columns_to_drop = correlations[abs(correlations) < 0.15].index.tolist() + associations[associations < 0.15].index.tolist()
    print(f"\nColumns to drop: {', '.join(columns_to_drop)}")
    df.drop(columns=columns_to_drop, inplace=True)

    """
    Analyze the correlation/association between the predictor columns and decide which to further remove.
    """

    # TODO: power kW and power HP are highly correlated, so we can remove one of them
    