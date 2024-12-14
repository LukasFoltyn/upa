import pandas as pd

"""
This script preprocesses the data from the 'data.tsv' file and saves the cleaned data to a new file 'cleaned_data.tsv'.
The following steps are performed:
  1. The 'url' column is dropped.
  2. A new column 'manufacturer' is created by extracting the first word (the first word of a the manufacturer name) from the 
  'model' column and the original 'model' column is dropped.
  3. The 'price' column is converted text representation of the price to an integer and the column is renamed to 'price eur'.
  4. The 'first registration' column is converted from a string representation of a date to the number of days from the mean 
     first registration (negative values mean before the mean registration date and positive values after).
  5. The 'location' column is converted to just the country code.
  6. The 'power' column is split into 'power kW' and 'power HP' columns and the original 'power' column is dropped.
  7. The 'mileage' column is converted from a string representation of the mileage to a float.
  8. The 'manufacturer' column is moved to the second position.
  9. The 'price eur' column is moved to the first position. This will be the target column.
"""

COLUMNS = ["url", "model", "price", "fuel type", "gearbox", "power", "mileage", "first registration", "color", "location"]

if __name__ == "__main__":
    df = pd.read_csv("data.tsv", sep='\t', header=0, names=COLUMNS)
    
    # drop url column
    df.drop(columns=["url"], inplace=True)

    # create new column 'manufacturer' by extracting the first word from 'model' column and drop the original 'model' column
    df["manufacturer"] = df["model"].str.split().str[0]
    df.drop(columns=["model"], inplace=True)

    # covert price from e.g. '€ 1,799' to 1799 and rename the column to 'priceeur'
    df["price"] = df["price"].str.replace(r"[^\d]", "", regex=True).astype(int) # remove non-digit characters and convert to integer
    df.rename(columns={"price": "price eur"}, inplace=True)

    # convert first registration date from e.g. '03/2017' to datetime and then to number of days since the first registration available in the dataset
    df["first registration"] = pd.to_datetime(df["first registration"], format="%m/%Y", errors="coerce") # parse the date
    df["first registration"] = (df["first registration"] - df["first registration"].mean()).dt.days      # convert to number of days

    # take just the country code from the location
    df["location"] = df["location"].str.split().str[-1]

    # split the 'power' column into 'power kW' and 'power HP' and drop the original 'power' column
    df["power kW"] = df["power"].str.extract(r"(\d+) kW").astype(int)
    df["power HP"] = df["power"].str.extract(r"\((\d+) hp\)").astype(int)
    df.drop(columns=["power"], inplace=True)

    # convert mileage from e.g. '10 km' to 10
    df["mileage"] = df["mileage"].str.extract(r"([\d,]+)").replace(',', '', regex=True).astype(float)

    # move manufacturer column to first position (it will become the second column)
    df = df[["manufacturer"] + [col for col in df.columns if col != "manufacturer"]]

    # move price eur column to the first position, this will be the target column
    df = df[["price eur"] + [col for col in df.columns if col != "price eur"]]

    # save the cleaned data to a new file
    df.to_csv("data_cleaned.tsv", sep='\t', index=False)
