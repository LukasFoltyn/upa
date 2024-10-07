import geopandas as gpd
import argparse

def subspaces(geojson_parent_space, geojson_subspaces, out_csv):
  # read the GeoJSON files
  parent_space = gpd.read_file(geojson_parent_space)
  subspaces = gpd.read_file(geojson_subspaces)

  # rename the columns
  parent_space.rename(columns={'NAZEV': 'parent'}, inplace=True)
  subspaces.rename(columns={'NAZEV': 'subspace'}, inplace=True)

  # use different coordinates for buffering
  projected_crs = "EPSG:3857" 
  parent_space = parent_space.to_crs(projected_crs)
  subspaces = subspaces.to_crs(projected_crs)

  # buffer the parent space (allow a precision mistake in coordinates - 100 meters)
  parent_space['geometry'] = parent_space['geometry'].buffer(100) 

  # change the coordinate system back to WGS84
  parent_space = parent_space.to_crs("EPSG:4326")
  subspaces = subspaces.to_crs("EPSG:4326")

  # spatial join
  gdf = gpd.sjoin(parent_space, subspaces, how="left", predicate="contains")

  # take only necessary columns
  gdf = gdf[['parent','subspace']]

  # save the result to a CSV file
  gdf.to_csv(out_csv, index=False)

if __name__ == '__main__':
  parser = argparse.ArgumentParser('Each polygon in "subspaces" GeoJSON file is assigned to a parent space from a \
                                    "parent-space" GeoJSON file. Result is saved to a CSV file.')
  parser.add_argument("--parent_space", type=str, required=True, help="GeoJSON file containing parent space - WGS84 coordinate system") 
  parser.add_argument("--subspaces", type=str, required=True, help="GeoJSON file containing subspaces - WGS84 coordinate system") 
  parser.add_argument("-o", "--out_file", type=str, required=True, help="Name of the output CSV file") 
  args = parser.parse_args()

  subspaces(args.parent_space,args.subspaces, args.out_file)
