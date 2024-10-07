import geopandas as gpd
import argparse


def neighbours(geojson_file, out_csv):
  gdf = gpd.read_file(geojson_file)

  # spatial join - 'touches' checks if polygons share a boundary
  gdf = gpd.sjoin(gdf, gdf, how="left", predicate="touches")

  # take only necessary columns
  gdf = gdf[['NAZEV_left', 'NAZEV_right']]

  # rename the columns
  gdf.columns = ['first_district', 'second_district']

  # remove duplicates
  gdf['sorted'] = gdf.apply(lambda row: sorted([row['first_district'], row['second_district']]), axis=1)
  gdf = gdf.drop_duplicates(subset='sorted')

  # remove the sorted column
  gdf = gdf.drop(columns=['sorted'])

  gdf.to_csv(out_csv, index=False)

if __name__ == '__main__':
  parser = argparse.ArgumentParser("Find the neighbouring polygons in a GeoJSON file and save them to a CSV file.")
  parser.add_argument("-f", "--file", type=str, required=True, help="GeoJSON file to process - WGS84 coordinate system") 
  parser.add_argument("-o", "--out_file", type=str, required=True, help="Name of the output CSV file") 
  args = parser.parse_args()

  neighbours(args.file, args.out_file)
