import pandas as pd
import argparse

HEADER = 1

def line_protocol(input_csv, output_txt):
  df = pd.read_csv(input_csv, sep=';', skiprows=HEADER, names=["measurement", "date", "location", "count"])

  # set the "measurement" name as required by the line protocol
  df["measurement"] = "vehicle_count"

  # escape spaces in location
  df["location"] = df["location"].str.replace(" ", "\\ ")

  # convert timestamp into the unix format
  df["timestamp"] = pd.to_datetime(df["date"], format="%d.%m.%Y").astype(int) // 10**9

  # create the InfluxDB line protocol format
  df['line_protocol'] = df.apply(lambda row: f"{row['measurement']},location={row['location']} n={row['count']} {row['timestamp']}", axis=1)

  # write the line protocol to file
  with open(output_txt, 'w') as f:
    f.write('\n'.join(df['line_protocol']))


if __name__ == "__main__":
  parser = argparse.ArgumentParser("Converts a CSV file (export-statistiky-2020.csv) to InfluxDB line protocol format.")
  parser.add_argument("-f", "--file", type=str, required=True, help="Input CSV file") 
  parser.add_argument("-o", "--out_file", type=str, required=True, help="Output TXT file") 
  args = parser.parse_args()

  line_protocol(args.file, args.out_file)
