import pandas as pd
from sklearn.preprocessing import LabelEncoder


# transform NUMERICAL ATTRIBUTES into CATEGORICAL ATTRIBUTES
def quantize(df: pd.DataFrame, cat_dict: dict):
    for col, (bins, labels) in cat_dict.items():
        df[col] = pd.cut(df[col], bins=bins, labels=labels)

    return df


# transform each NUMERICAL ATTRIBUTE into a [0, 1] range
def normalize(df: pd.DataFrame):
    df_numerical = df.select_dtypes(include="number")

    min_vect = df_numerical.min()
    max_vect = df_numerical.max()
    df[df_numerical.columns] = (df_numerical - min_vect) / (max_vect - min_vect)

    return df

# transform each CATEGORICAL ATTRIBUTE into a numerical representation [0, cat_n - 1]
def label_encode(df: pd.DataFrame):
    cat_cols = df.select_dtypes(include="object").columns

    encoders = {col: LabelEncoder().fit(df[col]) for col in cat_cols}

    for col, encoder in encoders.items():
        df[col] = encoder.transform(df[col])

    return df, encoders


if __name__ == "__main__":
    df = pd.read_csv("data_cleaned_no_outliers_no_power_kW.tsv", sep="\t")

    num_dataset, encoders = label_encode(normalize(df.copy()))
    num_dataset.to_csv("numerical_dataset.tsv", sep="\t", index=False)

    # column name : (bins thresholds, labels)
    to_cat_dict = {
        "price eur": (
            [0, 4000, 12000, 20000, float("inf")],
            ["cheap", "moderate", "expensive", "luxury"],
        ),
        "mileage": (
            [0, 50000, 150000, 200000, float("inf")],
            ["A", "B", "C", "D"],
        ),
        "first registration": (
            [float("-inf"), 0, 3500, float("inf")],
            ["old", "recent", "sota"],
        ),
        "power HP": (
            [0, 75, 150, float("inf")],
            ["low", "medium", "high"],
        ),
    }

    cat_dataset = quantize(df, to_cat_dict)
    cat_dataset.to_csv("categorical_dataset.tsv", sep="\t", index=False)


    
        
