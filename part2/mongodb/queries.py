import pymongo
from db_constants import DB_LOCATION, COLLECTION_NAME, DATABASE_NAME

# initialize MongoDB client, load database and collection
client = pymongo.MongoClient(DB_LOCATION)
db = client[DATABASE_NAME]
collection = db[COLLECTION_NAME]

print("\n#------------------------- QUERY EXAMPLE - 1 -------------------------#")
# Query 1: count all territories that have price for each year and where the price increased each year
count = collection.aggregate([
    {
        "$match": {
            # ensure the price exists for each year and is numeric
            "properties.PRICE_2018": { "$exists": True, "$regex": r"^\d+$" },
            "properties.PRICE_2019": { "$exists": True, "$regex": r"^\d+$" },
            "properties.PRICE_2020": { "$exists": True, "$regex": r"^\d+$" }
        }
    },
    {
        "$addFields": {
            # convert the prices to integers
            "price_2018_as_int": { "$toInt": "$properties.PRICE_2018" },
            "price_2019_as_int": { "$toInt": "$properties.PRICE_2019" },
            "price_2020_as_int": { "$toInt": "$properties.PRICE_2020" }
        }
    },
    {
        "$match": {
            # ensure the price increases each year
            "$expr": {
                "$and": [
                    { "$lt": ["$price_2018_as_int", "$price_2019_as_int"] },
                    { "$lt": ["$price_2019_as_int", "$price_2020_as_int"] }
                ]
            }
        }
    },
    {
        # aggregate the count
        "$count": "count"
    }
]).next()["count"]
print(f"Price increased each year in {count} territories.")

print("\n#------------------------- QUERY EXAMPLE - 2 -------------------------#")
# Query 2: find all territories in a 1 km radius from a specific location within the price range 800-900 in 2020
territories = collection.aggregate([
    {
        # $geoNear must be as the first stage in the pipeline
        # only include documents where the location is within the 
        # specified range to a certain location
        "$geoNear": {
            "near": {
                "type": "Point",
                "coordinates": [18.268118, 49.829706]
            },
            "distanceField": "distance",  # field to store the computed distance
            "maxDistance": 1000,          # allowed distance in meters
            "spherical": True
        }
    },
    {
        "$match": {
            # only include documents where the price exists for the year 2020
            "properties.PRICE_2020": { "$exists": True },
            # ensure the price is numeric
            "properties.PRICE_2020": { "$regex": r"^\d+$" }
        }
    },
    {
        # this is basically a projection
        "$addFields": {
            "price_as_int": { "$toInt": "$properties.PRICE_2020" }
        }
    },
    {
        "$match": {
            # only include documents where the price is in the specified range
            "$expr": {
                "$and": [
                    { "$gte": ["$price_as_int", 800] },
                    { "$lte": ["$price_as_int", 900] }
                ]
            }
        }
    }
])

print("Territories in a 1 km radius from the location (49.829706, 18.268118) with price between 800-900 in 2020:")
for territory in territories:
    print(f"  _id: {territory['_id']}, properties: {territory['properties']}")