import sys
import pymongo
import json
from file_names import BASE_FILE_NAME, UPDATES_FILE_NAMES
from db_constants import DB_LOCATION, COLLECTION_NAME, DATABASE_NAME
import re

def load_geojson(filename):
    """Load GeoJSON data from a file."""
    with open(filename, 'r') as file:
        return json.load(file)

# initialize MongoDB client
client = pymongo.MongoClient(DB_LOCATION)

# load database and collection, drop the collection if it is already present (for testing purposes)
db = client[DATABASE_NAME]
try:
    collection = db[COLLECTION_NAME]
    collection.drop()
except:
    pass
collection = db[COLLECTION_NAME]

# create a geospatial index on the 'geometry.coordinates' field
collection.create_index([("geometry", pymongo.GEOSPHERE)])

# load and insert the base file features
base_geojson = load_geojson(BASE_FILE_NAME)
for feature in base_geojson:
    try:
        # Insert the feature into the database
        collection.insert_one(feature)
    except Exception as e:
        print(f"Error inserting feature: {e}", file=sys.stderr)

# process each update file
for update_file in UPDATES_FILE_NAMES:
    new_geojson = load_geojson(update_file)
    year = "20" + re.search(r'\d+', update_file).group()
    
    for feature in new_geojson:
        # Define the query to check if a feature with the same coordinates exists
        query = {
            "geometry": {
                "$geoIntersects": {
                    "$geometry": feature["geometry"]
                }
            }
        }

        # try to find an existing feature
        try:
            existing_feature = collection.find_one(query)
        except Exception as e:
            print(f"Error finding feature: {e}", file=sys.stderr)
            continue

        if existing_feature:
            # modify the existing feature, add new price
            update = {"$set": {f"properties.PRICE_{year}": feature["properties"][f"PRICE_{year}"]}}
            collection.update_one({"_id": existing_feature["_id"]}, update)
        else:
            # insert the new feature
            collection.insert_one(feature)
