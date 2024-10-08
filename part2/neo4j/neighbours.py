import geopandas as gpd
import argparse


def neighbours(geojson_file, out_csv):
  gdf = gpd.read_file(geojson_file)

  projected_crs = "EPSG:6933"
  gdf = gdf.to_crs(projected_crs)

  # km^2
  gdf["area"] = gdf.geometry.area / 1e6

  # spatial join - "touches" checks if polygons share a boundary
  gdf = gpd.sjoin(gdf, gdf, how="left", predicate="touches")

  # take only necessary columns
  gdf = gdf[["NAZEV_left", "area_left", "NAZEV_right", "area_right"]]

  # rename the columns
  gdf.columns = ["fst_district", "fst_area_km2", "snd_district", "snd_area_km2"]

  # remove duplicates
  gdf["sorted"] = gdf.apply(lambda row: sorted([row["fst_district"], row["snd_district"]]), axis=1)
  gdf = gdf.drop_duplicates(subset="sorted")

  # remove the sorted column
  gdf = gdf.drop(columns=["sorted"])

  gdf.to_csv(out_csv, index=False)

if __name__ == "__main__":
  parser = argparse.ArgumentParser("Find the neighbouring polygons in a GeoJSON file and save them to a CSV file.")
  parser.add_argument("-f", "--file", type=str, required=True, help="GeoJSON file to process - WGS84 coordinate system") 
  parser.add_argument("-o", "--out_file", type=str, required=True, help="Name of the output CSV file") 
  args = parser.parse_args()

  neighbours(args.file, args.out_file)
