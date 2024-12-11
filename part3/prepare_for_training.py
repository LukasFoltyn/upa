# TODO: create 2 datasets, standardize/normalize the numerical values, split to train and test sets:
#  1. that has only categorical values (numerical values are quantized)
#  2. that has only numerical values (categorical values are one-hot encoded)

import pandas as pd
from sklearn.preprocessing import OneHotEncoder

def quantize(df: pd.DataFrame):
    return df

# transform each NUMERICAL ATTRIBUTE into a [0, 1] range
def normalize(df: pd.DataFrame):
    df_numerical = df.select_dtypes(include="number")
    
    min_vect = df_numerical.min()
    max_vect = df_numerical.max()
    df[df_numerical.columns] = (df_numerical - min_vect) / (max_vect - min_vect) 

    return df
    
def one_hot_encode(df: pd.DataFrame):
    categorical_cols = df.select_dtypes(include="object").columns

    encoder = OneHotEncoder(sparse_output=False)
    
    cat_encoded = encoder.fit_transform(df[categorical_cols])
    
    encoded_df = pd.DataFrame(cat_encoded, columns=encoder.get_feature_names_out(categorical_cols), index=df.index)
    
    df = df.drop(categorical_cols, axis=1).join(encoded_df)
    
    return df



if __name__ == "__main__":
    df = pd.read_csv("data_cleaned_no_outliers.tsv", sep="\t")

    num_dataset = one_hot_encode(normalize(df.copy()))
    num_dataset.to_csv("numerical_dataset.tsv", sep="\t", index=False)

    # TODO
    # cat_dataset = quantize(df)
    # cat_dataset.to_csv("categorical_dataset.tsv", sep="\t", index=False)
