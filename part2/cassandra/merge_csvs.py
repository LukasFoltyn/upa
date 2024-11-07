import pandas as pd
import numpy as np
import argparse
import uuid

def merge(csvs, out_csv):
  dfs = []

  # loop through the list of files and read them into DataFrames
  for csv in csvs:
    df = pd.read_csv(csv, sep=";")
    dfs.append(df)

  # concatenate the DataFrames into a single one
  merged_df = pd.concat(dfs, ignore_index=True)

  # drop columns 'X_JTSK', 'Y_JTSK', 'X_WGS' since they're not needed
  merged_df = merged_df.drop(['X_JTSK', 'Y_JTSK', 'X_WGS'], axis=1)

  # drop rows with missing values in the columns 'DATUM' and 'OBVOD' since they'll be used as partition and clustering keys
  merged_df = merged_df.dropna(subset=['DATUM', 'OBVOD'])
  merged_df = merged_df[merged_df['OBVOD'].str.strip() != '']

  # convert the 'DATUM' column to datetime
  merged_df['DATUM'] = pd.to_datetime(merged_df['DATUM'], format='%d.%m.%Y')

  # convert it to desired format
  merged_df['DATUM'] = merged_df['DATUM'].dt.strftime('%Y-%m-%d')

  # add a new column 'ID' with unique values
  merged_df['ID'] = [uuid.uuid4() for _ in range(len(merged_df))]

  # replace ' ' strings with NaN, otherwise it is treated as a valid value
  merged_df.replace(' ', np.nan, inplace=True)

  # save the merged DataFrame to a CSV file
  merged_df.to_csv(out_csv, index=False)


if __name__ == '__main__':
  parser = argparse.ArgumentParser("Merges multiple csv files into a single one.")
  parser.add_argument("-i", "--input_files", type=str, required=True, help="List of csv files to merge", nargs="+") 
  parser.add_argument("-o", "--out_file", type=str, required=True, help="Name of the output CSV file") 
  args = parser.parse_args()

  merge(args.input_files, args.out_file)
    
    
